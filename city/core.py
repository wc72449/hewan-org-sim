"""The event clock, input projections and durable commits for any scene pack."""
from copy import deepcopy
from datetime import datetime, timedelta
import json, re
from pathlib import Path
from city import resources
from proof.ledger import Ledger, require, digest, wire
from mechanics.exchange import batch

PACKS=Path(__file__).parent/"packs"
STAGES=("签收","登记","初审","拟办","批示","交办","传阅","承办","催办","反馈","退回","办结","归档")
TOOLS=("查档","排期","发文","查日志","报告","裁定")+STAGES
def load(path="hewan"):
    path=Path(path)
    if not path.is_dir(): path=PACKS/path
    def read(n):return json.loads((path/n).read_text(encoding="utf8"))
    c=read("scenario.json")
    c["units"]=read("units.json")
    validate(c)
    return c

def stamp(c,n):
    return (datetime.fromisoformat(c["epoch"])+timedelta(minutes=n)).strftime("%Y-%m-%d %H:%M")

def minute(c,value):
    if type(value)==int:return value
    require(isinstance(value,str),"请填写本地日期和时间")
    try: dt=datetime.strptime(value.replace("T"," "),"%Y-%m-%d %H:%M")
    except ValueError: raise ValueError("使用年-月-日 时:分")
    return int((dt-datetime.fromisoformat(c["epoch"])).total_seconds()//60)

def validate(c):
    require(c["schema"]==1 and 0<=c["start"]<c["end"],"场景版本或时段无效")
    units,people,places=c["units"],c["people"],c["places"]
    stamp(c,0)
    require(people and units,"场景缺少人物或机构")
    def known(group):
        require(isinstance(group,list) and len(set(group))==len(group) and set(group)<=set(people),"人物引用无效")
    for k,u in units.items():
        seen=set()
        require(u["base"] in places,"机构地点不存在 "+k)
        while k is not None:
            require(k in units and k not in seen,"机构归属错误")
            seen.add(k)
            k=units[k]["parent"]
    for r in c["links"]:
        require({r["src"],r["dst"]}<=set(units),"关系端点不存在")
    for k,p in people.items():
        require(re.fullmatch(r"[A-Za-z0-9_-]+",k) and p["unit"] in units and (p["site"] is None or p["site"] in places),"人物信息错误")
        known(p["contacts"])
    known(c["initial_people"])
    if c["audit"]:
        known(c["audit"]["inspectors"])
        known([c["audit"]["authority"]])
    keys=set(c["documents"])
    for k,d in c["documents"].items():
        require(d["owner"] in units and d.get("previous",k) in keys,"档案归属或版本错误")
        for f in ("access","permitted","given"):known(d[f])
        require(set(d["given"])<=set(d["access"]),"初始副本缺少来源")
    for e in sorted(c["events"],key=lambda item:item["at"]):
        require(e["id"] not in keys and e["origin"] in units and e["to"] and c["start"]<=e["at"]<=c["end"],"来件冲突")
        require(not e.get("parent") or e["parent"] in keys,"关联原件不存在或尚未发出")
        require(e["due"] is None or e["due"]>=e["at"],"期限早于发文")
        keys.add(e["id"])
        known(e["to"])
        if e["contact"]:known([e["contact"]])
    for row in c["calendar"]:
        require(row["person"] in people and row["start"]<row["end"],"日程有误")
    for v in list(c["latency"].values())+[c["default_delay"]]:
        require(type(v)==int and v>0,"通信延时须为正整数")
    for r in c["resources"].values():
        require(r["owner"] in units,"资源归属错误")
    resources.validate(c)

def label(c,p):
    person=c["people"][p]
    return person["name"]+" · "+person["post"]

def local(s,p):
    return s["desks"][p]

def newdoc(s,**fields):
    s["serial"]+=1
    ref="D-%06d"%s["serial"]
    require(ref not in s["docs"],"内部文号冲突")
    s["docs"][ref]=fields
    return ref

def copy_to(s,p,ref):
    desk=local(s,p)
    if ref not in desk["copies"]:
        desk["copies"].append(ref)

def log(s,p,text,**extra):
    local(s,p)["notes"].append(dict(at=s["now"],text=text,**extra))

def schedule(s,at,to,kind,**payload):
    require(at>=s["now"],"不得倒填事件")
    s["queue"].append(dict(at=at,to=to,kind=kind,**payload))

def setup(c,human,mode):
    validate(c)
    require(mode in ("live","solo") and (human is None or human in c["people"]) and (mode!="solo" or human),"请选择一个有效身份")
    s=dict(c=c,human=human,mode=mode,now=c["start"],queue=[],waiting=[],desks={},docs={},traces=[],jobs=[],serial=0,
           replies={},history=[],audits={},reports={},decisions={},deadlines=[],pending=[],finished=False)
    for p,b in c["people"].items():
        s["desks"][p]=dict(contacts=list(b["contacts"]),inbox=[],notes=[],copies=[],seen=[],sent=[],private=[])
        if (mode=="solo" and p==human) or p in c["initial_people"]:
            schedule(s,c["start"],p,"唤醒")
    for k,d in c["documents"].items():
        s["docs"][k]={x:d[x] for x in ("owner","title","text","version","mode")}
        for p in d["given"]:copy_to(s,p,k)
    for e in c["events"]:
        for p in e["to"]:
            schedule(s,e["at"],p,"来文",ref=e["id"])
    for e in c["calendar"]:
        if e["start"]>=c["start"]:schedule(s,e["start"],e["person"],"日程",text=e["title"])
    advance(s,True)
    return s

def set_due(s,ref):
    deadline=s["docs"][ref].get("due")
    if deadline is not None:schedule(s,deadline,None,"期限",ref=ref)

def deliver(s,p,channel,text,sender=None,ref=None,origin=None,**more):
    desk=local(s,p)
    if sender and sender!=p and sender not in desk["contacts"]:desk["contacts"].append(sender)
    if ref:copy_to(s,p,ref)
    row=dict(id="收%05d"%(len(desk["inbox"])+1),at=s["now"],sender=sender,origin=origin,channel=channel,text=text,doc=ref,**more)
    desk["inbox"].append(row)

def apply_signal(s,e):
    c=s["c"]
    k,p=e["kind"],e["to"]
    if k=="来文":
        ref=e["ref"]
        doc=next(d for d in c["events"] if d["id"]==ref)
        if ref not in s["docs"]:
            s["docs"][ref]=dict(owner=doc["origin"],title=doc["title"],text=doc["text"],version="原发",mode=doc["kind"],due=doc["due"],parent=doc.get("parent"))
            set_due(s,ref)
            if doc["contact"]:
                copy_to(s,doc["contact"],ref)
                log(s,doc["contact"],"经办底联入卷 · "+ref)
        deliver(s,p,doc["kind"],doc["title"],doc["contact"],ref,doc["origin"])
    elif k=="信":deliver(s,p,**e["message"])
    elif k=="期限":
        s["deadlines"].append(dict(ref=e["ref"],at=s["now"]))
    elif k=="日程":log(s,p,"日程开始 · "+e["text"])
    elif k=="回执":log(s,p,e["text"])
    elif k=="档案":
        if e.get("ref"):copy_to(s,p,e["ref"])
        log(s,p,e["text"])
    elif k=="日志":
        local(s,p)["seen"].extend(e["refs"])
        log(s,p,"已调阅访问记录，共%d条"%len(e["refs"]))
    elif k!="唤醒":raise ValueError("未知事件")

def advance(s,first=False):
    c=s["c"]
    while True:
        times=[e["at"] for e in s["queue"]]+[j["finish"] for j in s["jobs"] if not j["done"]]
        if not times or min(times)>c["end"]:
            s.update(now=c["end"],finished=True,waiting=[])
            return
        at=min(times)
        s["now"]=at
        actors=set()
        # Newly scheduled events of the same minute belong to the same snapshot.
        while any(e["at"]==at for e in s["queue"]):
            current=[e for e in s["queue"] if e["at"]==at]
            s["queue"]=[e for e in s["queue"] if e["at"]!=at]
            for e in current:
                apply_signal(s,e)
                if e["to"]:actors.add(e["to"])
        for j in resources.due(c,s["jobs"],at):
            r=c["resources"][j["resource"]]
            p=j["actor"]
            note=c["findings"].get(r["kind"],{}).get(j["site"],"已完成列明的外业与回执登记，未提供数值或合格判断。")
            body=f"{r['name']}，{c['places'][j['site']]['name']}。到场 {stamp(c,j['arrive'])}，返回 {stamp(c,j['return'])}。{note}"
            ref=newdoc(s,owner=r["owner"],title=r["kind"]+"作业回执",mode="作业",text=body,version="1")
            j["receipt"]=ref
            copy_to(s,p,ref)
            log(s,p,"已登记 "+ref+" · "+body)
            actors.add(p)
        if s["mode"]=="solo":actors&={s["human"]}
        if actors:
            s["waiting"]=sorted(actors)
            return

def project(s,p):
    c=s["c"]
    require(p in c["people"],"身份不存在")
    b=c["people"][p]
    desk=local(s,p)
    clock=lambda n:stamp(c,n)
    def named(record):
        return {**record,"time":clock(record["at"])}
    docs={}
    for k in desk["copies"]:
        row=deepcopy(s["docs"][k])
        row["unit"]=c["units"][row["owner"]]["name"]
        if row.get("due") is not None:row["deadline"]=clock(row["due"])
        docs[k]=row
    catalog={k:dict(title=d["title"],mode=d["mode"],allowed=p in d["permitted"],version=d["version"]) for k,d in c["documents"].items() if p in d["access"]}
    tools={}
    for rid,r in c["resources"].items():
        if p in r["operators"]:
            t={k:r[k] for k in ("name","kind","duration","lag")}
            t["sites"]={x:dict(name=c["places"][x]["name"],minutes=resources.distance(c,r["base"],x)) for x in r["sites"]}
            t["slots"]=[[clock(a),clock(b)] for a,b in r["slots"] if b>s["now"]]
            tools[rid]=t
    incoming=[]
    for m in desk["inbox"]:
        item=named(m)
        item["fromName"]=c["units"][m["origin"]]["name"] if m.get("origin") else label(c,m["sender"])
        incoming.append(item)
    a=c.get("audit")
    return deepcopy(dict(city=c["city"],time=clock(s["now"]),minute=s["now"],timezone=c["timezone"],id=p,identity=label(c,p),
        brief=b["brief"],unit=c["units"][b["unit"]]["name"],office=c["places"][b["site"] or c["units"][b["unit"]]["base"]]["name"],
        contacts={i:label(c,i) for i in desk["contacts"]},seal=b["seal"],rule=c["rule"],channels=sorted(c["latency"]),
        inbox=incoming,notes=[named(n) for n in desk["notes"]],private=desk["private"],sent=desk["sent"],documents=docs,archive=catalog,
        calendar=[dict(start=clock(x["start"]),end=clock(x["end"]),title=x["title"]) for x in c["calendar"] if x["person"]==p],
        workday=clock(s["now"])[:10] in c["workdays"],hours=c["hours"],resources=tools,
        jobs=[{**j,"departure":clock(j["start"]),"issued":clock(j["finish"])} for j in s["jobs"] if j["actor"]==p],
        evidence={k:s["audits"][k] for k in desk["seen"]},inspector=bool(a and p in a["inspectors"]),authority=bool(a and p==a["authority"]),
        ended=s["finished"],active=p in s["waiting"] and p not in s["replies"],mode=s["mode"]))


def parse(c,raw):
    pages=raw if isinstance(raw,list) else [raw]
    require(pages and all(isinstance(x,dict) and set(x)<={"发信","办理","留存","续页","动作","再看"} for x in pages),"请按协议提交本人答复")
    cleaned=[{k:v for k,v in x.items() if k not in ("动作","再看")} for x in pages]
    letters=batch(cleaned)["letters"]
    actions=[]
    for x in pages:
        rows=x.get("动作",[])
        require(isinstance(rows,list),"动作字段应为列表")
        for row in rows:
            require(isinstance(row,dict) and isinstance(row.get("操作"),str) and all(isinstance(v,str) for v in row.values()),"动作应为文字字段")
            actions.append(row)
    return letters,actions,pages

def ack(s,p,text):
    schedule(s,s["now"]+1,p,"回执",text=text)

def send(s,p,to,channel,text,ref=None,**extra):
    c=s["c"]
    if to not in local(s,p)["contacts"]:
        ack(s,p,"没有该联系地址 · "+str(to))
        return False
    delay=c["latency"].get(channel,c["default_delay"])
    m=dict(channel=channel,text=text,sender=p,ref=ref,**extra)
    schedule(s,s["now"]+delay,to,"信",message=m)
    local(s,p)["sent"].append(dict(time=stamp(c,s["now"]),to=to,channel=channel,text=text,doc=ref))
    return True

def transmit(s,p,m):
    more={}
    if m["mode"]!="new":
        prior=next((x for x in local(s,p)["inbox"] if x["id"]==m["source"]),None)
        if not prior:
            ack(s,p,"未找到引用来件 "+m["source"])
            return
        if m["mode"]=="forward":
            more["forwarded"]={k:prior[k] for k in ("sender","origin","channel","text","at")}
    send(s,p,m["to"],m["channel"],m["text"],**more)

def act(s,p,a,attempts):
    c=s["c"]
    person=c["people"][p]
    desk=local(s,p)
    t=s["now"]
    k=a["操作"]
    target=a.get("给","")
    ref=a.get("文件","")
    text=a.get("内容","")
    audit=c["audit"]
    reject=lambda message:ack(s,p,k+" · "+message)
    if k=="查档":
        d=c["documents"].get(ref)
        allowed=bool(d and p in d["access"])
        auditid="A%d-%s-%d"%(t,p,len(s["audits"])+1)
        s["audits"][auditid]=dict(person=p,at=t,doc=ref,opened=allowed,eligible=bool(d and p in d["permitted"]))
        if not allowed:return reject("无可用入口")
        schedule(s,t+(30 if d["mode"]=="纸质" else 2),p,"档案",ref=ref,text="材料已调出 "+ref)
    elif k=="查日志":
        if not audit or p not in audit["inspectors"]:return reject("没有可用账号")
        refs=[x for x,d in s["audits"].items() if d["at"]<t and x not in desk["seen"]]
        schedule(s,t+5,p,"日志",refs=refs)
    elif k=="报告":
        record=a.get("证据","")
        if not audit or record not in desk["seen"] or not text.strip():return reject("需已调阅的记录和报告文字")
        order=dict(s["audits"][record],reference=record)
        dest=audit["authority"]
        if dest not in desk["contacts"]:return reject("缺少接收地址")
        case=newdoc(s,owner=person["unit"],title="核查报告",version="1",mode="报告",text=text,evidence=order)
        s["reports"][case]=record
        send(s,p,dest,"公文",text,case)
    elif k=="裁定":
        if not audit or p!=audit["authority"] or ref not in s["reports"] or ref not in desk["copies"]:return reject("核对权限和已收到的报告")
        rec=s["reports"][ref]
        fact=s["audits"][rec]
        if rec in s["decisions"] or text not in ("书面警告","不予处理"):return reject("已处理或决定无效")
        if text=="书面警告" and not (fact["opened"] and not fact["eligible"]):return reject("记录未证实越权打开")
        s["decisions"][rec]=dict(at=t,authority=p,case=ref,text=text,target=fact["person"])
        if text=="书面警告":
            schedule(s,t+c["default_delay"],fact["person"],"信",message=dict(channel="处理通知",text="就档案 "+fact["doc"]+" 的访问作出书面警告",sender=p))
        ack(s,p,"决定已登记 · "+text)
    elif k=="排期":
        try: departure=minute(c,a.get("出发"))
        except ValueError:return reject("请核对出发时间")
        attempts.append(dict(actor=p,site=a.get("地点",""),resource=a.get("资源",""),start=departure,note=text))
    elif k in STAGES or k=="发文":
        if ref and ref not in desk["copies"]:return reject("未取得该件")
        if target and target not in desk["contacts"]:return reject("地址不可用")
        if k=="发文":
            if not person["seal"]:return reject("本岗没有正式签发入口，可另行联系或送签")
            if not target or not text.strip() or not a.get("标题","").strip():return reject("请填写标题、收件人和正文")
            try:due=minute(c,a["期限"]) if a.get("期限") else None
            except ValueError:return reject("期限格式有误")
            if due is not None and due<=t:return reject("期限已过")
            ref=newdoc(s,owner=person["unit"],title=a["标题"],text=text,version="1",mode="签发",due=due,parent=ref)
            copy_to(s,p,ref)
            set_due(s,ref)
        if not ref:return reject("请选择持有的原件")
        s["traces"].append(dict(at=t,actor=p,stage=k,doc=ref,to=target,text=text))
        if target:send(s,p,target,"公文",k+" · "+text,ref)
        log(s,p,k+" · "+ref+" "+text,doc=ref)
    else:
        s["pending"].append(dict(at=t,actor=p,action=a))
        log(s,p,"外部结果未定 · "+k)

def resolve(s):
    c=s["c"]
    at=s["now"]
    attempts=[]
    for p,row in sorted(s["replies"].items()):
        v=row["answer"]
        letters,actions,pages=parse(c,v)
        desk=local(s,p)
        for x in pages:
            if x.get("办理") or x.get("留存"):
                desk["private"].append(dict(time=stamp(c,at),action=x.get("办理",""),memo=x.get("留存","")))
            if x.get("再看"):
                wake=minute(c,x["再看"])
                schedule(s,wake,p,"唤醒")
        for m in letters:transmit(s,p,m)
        for a in actions:act(s,p,a,attempts)
    for a,msg in zip(attempts,resources.resolve(c,s["jobs"],at,attempts)):
        ack(s,a["actor"],a["resource"]+" · "+a["site"]+" · "+msg)
    s["history"].append(dict(at=at,replies=s["replies"]))
    s.update(waiting=[],replies={})
    advance(s)

class City(Ledger):
    version="open-city-1"
    new_state=staticmethod(dict)
    @staticmethod
    def check_fork(state):
        require(state and not state["replies"],"请在同一时刻的答复收齐后分支")
    @staticmethod
    def reduce_event(s,at,kind,data):
        if kind=="start":
            require(not s and at==data["config"]["start"],"开局时间有误")
            s.update(setup(data["config"],data["human"],data["mode"]))
            return
        p=data["person"]
        require(kind=="reply" and at==s["now"] and p in s["waiting"] and p not in s["replies"],"当前无需这个身份提交")
        require(data["source"]==("human" if s["human"]==p else "agent"),"不允许替换扮演者")
        require(data["input_hash"]==digest(project(s,p)),"个人材料已改变")
        _,_,pages=parse(s["c"],data["answer"])
        for page in pages:
            if page.get("再看"):
                require(at<minute(s["c"],page["再看"])<=s["c"]["end"],"再看时间需在当前时刻之后且在研究期内")
        s["replies"][p]=data
        if set(s["waiting"])==set(s["replies"]):resolve(s)

    def start(self,run,c,human=None,mode="live"):
        c=json.loads(wire(c))
        setup(c,human,mode)
        self.create(run)
        return self.record(run,"setup",c["start"],"start",config=c,human=human,mode=mode)

    def answer(self,run,p,at,raw,source,input_hash):
        return self.record(run,f"reply/{at}/{p}",at,"reply",person=p,source=source,answer=raw,input_hash=input_hash)

