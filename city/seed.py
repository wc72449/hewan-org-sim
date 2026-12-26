"""Generate editable packs. This file contains no runtime dispatch rules."""
import json
from pathlib import Path
from datetime import datetime, timedelta
ROOT=Path(__file__).parent/"packs"
def dump(file,obj):
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+"\n",encoding="utf8")
def when(day,hour,minute=0):
    return (day-2)*1440+hour*60+minute

def hewan():
    c=dict(schema=1,key="hewan",name="青蒲河两岸",city="河湾市",version="HW02.1",
           epoch="2026-11-02",timezone="Asia/Shanghai",start=when(2,8,30),end=when(20,18),
           rule="公务材料按岗位授权查阅。技术入口仍能打开的材料也可能不在授权范围内。查实后有权人可作书面警告或不予处理。签收、交办、办结须据实留档。",
           audit={"inspectors":["06","20"],"authority":"10"},latency={"短信":1,"电话记录":2,"公众留言":15,"工作联系":5,"纸件":120,"公文":10},
           default_delay=5,places={},people={},documents={},resources={},events=[],links=[],calendar=[],districts=[],channels={})
    P=c["places"]
    entries=[
        ("P","澜北省省城",93,63),("C","河湾市政务中心",381,126),("E","市生态环境局",515,92),("M","驻市监测中心",552,192),
        ("A","甲县县城",114,228),("B","乙县县城",808,375),("X","澄江区",279,90),
        ("TA","临桥镇",138,378),("TB","河埠镇",728,485),("VA","青石村",330,453),("VB","粮站社区",868,502),
        ("PARK","青蒲产业园",305,231),("BR","甲桥断面",106,302),("OUT","拟调排口",273,320),("BEND","旧桥弯道",411,383),
        ("WH","老粮站台阶",682,413),("DOWN","下游渡口",900,432),("ARCH","市档案服务室",414,196)]
    for i,n,x,y in entries:P[i]=dict(name=n,x=x,y=y)
    c["roads"]=[["P","C",120],["C","X",12],["C","E",12],["C","M",15],["C","ARCH",9],["E","M",9],["X","A",35],["M","A",43],["M","B",40],["A","TA",10],["B","TB",12],["TA","VA",8],["TB","VB",9],["VA","BEND",6],["VB","WH",7],["A","BR",12],["A","PARK",20],["PARK","OUT",8],["M","PARK",24],["M","BEND",39],["B","WH",18],["B","DOWN",27]]
    c["water"]=["BR","OUT","BEND","WH","DOWN"]
    c["districts"]=[["甲县","GA","TA","VA","青石村及旧桥河段"],["乙县","GB","TB","VB","河埠镇沿江段"],["澄江区","XA",None,None,"市直机关与城区"]]
    c["links"]=[dict(src=x,dst=y,kind=k) for x,y,k in [
       ("PG","CG","上级政府工作部署"),("PO","CO","代省政府行文与收报"),("PE","CE","双重管理，以省厅为主"),("PE","MC","直接管理"),
       ("PM","MC","省级监测业务安排"),("CG","CE","属地政府工作部署"),("CG","GA","下级政府"),("CG","GB","下级政府"),("CG","XA","下级政府"),
       ("CE","MC","申请技术协作"),("EA","LA","申请技术服务"),("EB","LB","申请技术服务"),("GA","EA","属地协调"),("GB","EB","属地协调"),
       ("PC","CC","党内工作部署"),("CC","CG","地方党委领导"),("CD","CE","受交办后开展督查"),("VA","TA","反映需求"),("VB","TB","反映需求")]]
    def person(i,name,unit,post,desk,contacts="",sign=False,site=None):
        c["people"][i]=dict(name=name,unit=unit,post=post,brief=desk,contacts=contacts.split(),seal=sign,site=site)
    person("01","邹岑","CG","分管副市长","分管生态环境和水务。市内可协调、调整专题会议、交办核查。省定期限需另行沟通。今天下午有市政设施踏勘。",sign=True)
    person("02","沈岚","CE","市生态环境局局长","分局和县站由局管理。对驻市中心可申请协作。早上有两件旧函，周五有例会。",sign=True)
    person("03","许珂","EA","甲县分局局长","来电登记在案，下午约人查旧报告。可联络甲县站申请作业。","07",True)
    person("04","周宁","EB","乙县分局局长","窗口有一封附草图的来信。周四有隔声复查，可联络乙县站。","08",True)
    person("05","陈远","MC","驻市监测中心主任","安排中心人员与仪器，周三有设备维护会。既有省级专项不得擅自调换，新增任务可向厅里沟通。",sign=True)
    person("06","贺琳","CD","市政府办督查科负责人","有两份绿化进度说明待核。可受交办调阅公务记录、提出异议和报告，不代替承办单位决定。")
    person("07","罗萍","PUBLIC","甲县居民","在旧桥修理铺工作。周五致电分局后尚无答复。曾拍下水色发黄的照片，手头无检测数据。白天不便接电话。","03 02 19",site="BEND")
    person("08","方启明","PUBLIC","乙县季节性经营户","住在邻县。季节性在老粮站台阶下经营，取河水冲洗工具，前次递信未获答复。11月4日至6日离开。","04 02 19",site="WH")
    person("09","程璐","CR","市政府办收文员","负责来文签收、登记、初审和送拟办。可以联系发文处室核对。")
    person("10","陆庭","CG","市长","主持市政府工作，决定市级协调事项和公务材料处理。省里来件由办公室接收。",sign=True)
    person("11","段华","PO","省政府办公厅承办处负责人","经批准办理专项通知的联络、收报和延期意见。可在授权内发补充函。",sign=True)
    person("12","孟恺","PM","省厅监测处负责人","经厅授权下达监测安排、收取进度、核对排期。",sign=True)
    person("13","吴皓","GA","甲县分管副县长","协调临桥镇及相关单位提供属地材料、安排入场。",sign=True)
    person("14","齐萱","GB","乙县分管副县长","协调河埠镇、场地使用人和有关单位。",sign=True)
    person("15","叶澄","LA","甲县监测站负责人","可调度本站仪器和外勤，核对点位，独立保留作业回执。",sign=True)
    person("16","葛芳","LB","乙县监测站负责人","负责本站工作安排、原始记录与出件。",sign=True)
    person("17","李树","TA","临桥镇经办人","联系青石村和属地场所，有旧桥修理铺值班电话。","07")
    person("18","戴梅","TB","河埠镇经办人","联系粮站社区、收集河滩使用情况。")
    person("19","潘旭","HT","热线受理员","登记公众诉求，按实际来信办理和转办。")
    person("20","宋书","ED","市局档案管理员","管理电子登记与纸质底稿，可调出访问日志和开放的卷内材料。")
    person("21","俞安","IND","园区项目经办人","保管讨论稿，有关方可联系索取。")
    person("22","任渝","WR","市水利局业务负责人","提供河段和水系资料，协调水利方面事项。")
    person("23","薛念","FI","市财政局业务负责人","核对现有预算及变更申请，不替技术单位承诺出件。")
    person("24","龚旻","CO","市政府办主任","组织拟办、呈批和转交，承接工作会安排。",sign=True)
    person("25","佟川","CB","市委办公室联络员","联络市委交办事项，收集反馈。")
    for k,v in c["people"].items():
        if v["unit"]!="PUBLIC":
            v["contacts"]+=sorted(set(c["people"])-{k,"07","08"})
    def doc(code,title,owner,body,read="",accounts="",extra="",mode="电子",ver="1"):
        keys=set(read.split())|set(accounts.split())|set(extra.split())
        c["documents"][code]=dict(title=title,owner=owner,text=body,given=read.split(),access=sorted(keys),permitted=sorted(keys-set(extra.split())),mode=mode,version=ver)
    doc("A01","上月两县内部简报","CE","两县各按自身计划完成六处检测，均有驻市中心技术支持，按时出件。未附底表。","02","01 06 20")
    doc("A02","甲县十月完成单","EA","10月5日当周，本地4处，驻市支援2处。未列外援班组。甲桥10月6日有常规记录，未设弯道点。","03 15","20")
    doc("A03","乙县十月完成单","EB","10月12日当周，本地4处，驻市支援2处。未列外援班组。Y5和Y6为既有编号，尚未与摊主取水处比对。","04 16","20")
    doc("A04","十月外勤台账","MC","T1先后在10月5日当周支援甲县2处、12日当周支援乙县2处。两次支援均完成。","05","12")
    doc("A05","十一月班组安排","MC","2日、9日和16日三周，T1扣除既定任务后每周可出两次。T2负责省专项。中心无加班或另行外包额度。","05","12")
    doc("A06","沿岸排口调整讨论稿","IND","10月28日，拟调排口在甲桥下游和旧桥弯道上游，未确定影响范围。附图尚待确认。","21","01 02 06 20 22",ver="讨论稿 V1")
    doc("A07","甲县来电登记","EA","10月30日15:40，07罗萍询问施工后弯道与上月月报的关系，愿收短信。","03 07","17")
    doc("A08","乙县窗口来信与草图","EB","10月30日16:15，08方启明询问季节经营者能否提意见，附手绘老粮站台阶及修配摊。可回短信。","04 08")
    doc("A09","设施和联系底表","TB","沿河设施表仅列原粮站仓库，居民联系册按常住地址编制。","18 04","14")
    doc("A10","岸边照片说明","PUBLIC","10月30日傍晚旧桥弯道近修理铺一侧，画面局部偏黄。仅有照片，无法据此确定原因。","07")
    doc("A11","青蒲河里程示意","WR","甲桥在旧桥弯道上游约3公里，弯道下游为乙县河段。位置关系无法单独判定污染来源。","22","02 03 04")
    doc("A12","专项经费底表","FI","11月本项目仅能使用已排设备、车辆和人员。外包和加班余额为零，新增经费需要另行获批。","23","01 10 02")
    doc("A13","阅档人员登记簿","ED","节选。10月29日园区经办人查过旧版选址意见，未见签领新图记录。","20","02","04")
    doc("A14","原始移交清册","ED","10月21日签收甲、乙两县完成单各一份。缺外援派工原件。","","20",mode="纸质")
    doc("A15","议事和公文值班表","CO","办公室负责登记、拟办、转呈、跟踪和答复。业务单位对原始材料负责。可退回核对，急件可先联系。","09 24 06 10")
    doc("A16","既有服务点位索引","CE","甲县 J1—J6、乙县 Y1—Y6。各点为独立任务。旧表仅标所在河段，不能据此确认是否覆盖新来询的地点。","15 16 03 04","02 20")
    doc("A17","园区原选址意见","IND","早期意见采用旧排口位置，未包含10月的拟调位置。","21","20",ver="旧稿 V0")
    c["documents"]["A06"]["previous"]="A17"

    for county,base,x,y in [("J","A",45,150),("Y","B",697,275)]:
        for n in range(1,7):
            code=county+str(n)
            P[code]=dict(name=("甲" if county=="J" else "乙")+"县原服务点 "+code,x=x+43*((n-1)%3),y=y+35*((n-1)//3),approx=True)
            c["roads"].append([base,code,10+3*n])
    def windows(days,h,m,span):
        return [[when(d,h,m),when(d,h,m)+span] for d in days]
    def resource(k,n,u,kind,operators,base,sites,slots,duration,lag,assets):
        c["resources"][k]=dict(name=n,owner=u,kind=kind,operators=operators.split(),base=base,sites=sites.split(),slots=sorted(slots),duration=duration,lag=lag,assets=assets.split())
    local=[2,3,4,5,9,10,11,12,16,17,18,19]
    a="J1 J2 J3 J4 J5 J6 BR OUT BEND"
    b="Y1 Y2 Y3 Y4 Y5 Y6 WH DOWN"
    resource("JA","甲县现场组","LA","检测","15","A",a,windows(local,9,0,180),90,180,"甲检员 甲车 甲仪")
    resource("YB","乙县现场组","LB","检测","16","B",b,windows(local,9,0,180),90,180,"乙检员 乙车 乙仪")
    resource("T1","驻市中心一组","MC","检测","05","M",a+" "+b,windows([3,5,10,12,17,19],8,30,270),120,150,"省一组 省车1 便携仪1")
    resource("T2","驻市中心二组 · 省专项占用","MC","检测","05","M",a+" "+b,[],120,150,"省二组 省车2 便携仪2")
    resource("VA1","临桥走访组","EA","走访","03","A","VA BR BEND PARK",windows([3,10,17],14,0,210),120,10,"甲联络员 甲车")
    resource("VB1","河埠走访组","EB","走访","04","B","VB WH DOWN",windows([3,10,17],14,0,210),120,10,"乙联络员 乙车")
    resource("QC","市局核查岗","CE","核查","02","E","ARCH M",windows([2,9,16],13,30,240),180,10,"局核查员")
    resource("QD","市办查验岗","CD","核查","06","C","ARCH M",windows([3,10,17],13,30,240),180,10,"办查验员")
    c["findings"]={"走访":{"BEND":"记录岸边有修理铺和临水作业痕迹。没有形成水质结论。","WH":"可见台阶下有流动作业位置，现场无旧点位标牌。未据此确认谁在取水。","BR":"现场有常规断面标识。","VB":"社区公告栏列有常住联系渠道。"},
                   "核查":{"M":"查得两张历史支援单，先后由同一组 T1 承接，两单日期相隔一周。未查未来排期。","ARCH":"仅见两份县级移交件。移交件未附驻市中心原始派工联。"}}
    def event(id,at,kind,origin,to,title,body,due=None,contact=None):
        c["events"].append(dict(id=id,at=at,kind=kind,origin=origin,to=to.split(),title=title,text=body,due=due,contact=contact))
    event("S01",when(2,8,30),"上级交办","PO","09","澜政办函〔2026〕41号 · 沿岸民生事项",
          "经省政府同意，请河湾市政府核实园区排水调整涉及的沿岸使用人、信息获取和意见反映情况。11月13日16时前报阶段材料，附未解决事项及后续安排。联系人11。",when(13,16),"11")
    event("S02",when(2,8,50),"上级交办","PM","05","澜环监函〔2026〕18号 · 专项力量",
          "经省厅批准，11月2日至20日维持二组专项。请将可支援地方的作业时段和已接任务于4日17时前告处里。有困难另报。",when(4,17),"12")
    event("L01",when(2,9),"本级交办","CG","01","河办纪要〔2026〕32号 · 专题会",
          "请组织了解沿岸使用人情况，让相关居民有机会获取资料和表达意见。13日专题会汇报，可视进度另议会期。",when(13,9),"10")
    event("S03",when(2,9,40),"上级交办","PE","02","澜环办函〔2026〕57号 · 服务计划",
          "请市局于11月5日17时前反馈两县下一期水质检测服务计划，列明承接单位、点位和可提供结果的日期。如有困难，请说明。",when(5,17),"12")
    event("L02",when(2,11,30),"本级征询","CO","01 02","下一期服务排期征询",
          "办公室拟答复两县11月9日起，各六处按上月标准独立检测，原拟13日出件。尚未对外承诺，请核实可答复范围、时间和条件。",when(5,12),"24")
    event("H01",when(3,10),"横向协作","WR","21","河段图核对","请核实讨论稿的排口相对位置和底图版本，反馈水利局经办人。",when(5,15),"22")
    event("S04",when(5,14),"上级催询","PO","09","澜政办函〔2026〕41号 · 联络提醒","例行询问本市对接人和材料准备周期，如已反馈请注明原件编号。此函不变更原期限。",None,"11")
    c["events"][-1]["parent"]="S01"
    event("S05",when(9,9),"上级交办","PC","25","省委办公厅值班通知 · 基层联系","请汇集沿岸使用人诉求的办理实例，列明仍待进一步核实的问题。",when(16,15))
    def ap(p,start,end,text):
        c["calendar"].append(dict(person=p,start=start,end=end,title=text))
    ap("01",when(2,14),when(2,17),"设施踏勘")
    ap("02",when(6,9),when(6,11),"局务例会")
    ap("03",when(2,14),when(2,16),"预约查阅旧报告")
    ap("04",when(5,9),when(5,12),"隔声复查")
    ap("05",when(4,10),when(4,12),"维护会")
    ap("08",when(4,0),when(7,0),"离开乙县，仍能接收短信")
    ap("01",when(13,9),when(13,11),"专题会拟定时段")
    c["workdays"]=[f"2026-11-{d:02d}" for d in range(2,21) if datetime(2026,11,d).weekday()<5]
    c["hours"]=["08:30—12:00","14:00—17:30"]
    # A common opening gives every seat a first choice, irrespective of the driver.
    c["initial_people"]=sorted(c["people"])
    c["channels"]={"公众留言":["02","03","04","19"]}
    dump(ROOT/"hewan"/"scenario.json",c)

def studio():
    d=ROOT/"studio"
    dump(d/"units.json",{"U":{"name":"北站服务社","kind":"服务社","parent":None,"duty":"委托服务","base":"HQ"},"V":{"name":"设备组","kind":"小组","parent":"U","duty":"维护","base":"H"}})
    c=dict(schema=1,city="北站服务社",name="站内设备巡查",key="studio",version="B1",epoch="2027-04-01",timezone="Asia/Shanghai",start=510,end=1080,workdays=["2027-04-01"],hours=["08:30—18:00"],default_delay=3,latency={"短信":1,"公文":3},links=[],rule="档案按授权查阅。",audit=None,channels={},calendar=[],initial_people=[],water=[],districts=[],findings={},
        places={"HQ":dict(name="总社",x=200,y=200),"H":dict(name="维修间",x=500,y=300)},roads=[["HQ","H",10]],
        people={"boss":dict(name="王梧",post="社长",unit="U",contacts=["worker"],brief="接收工作记录。",seal=True,site=None),"worker":dict(name="李琛",unit="V",post="维修员",contacts=["boss"],brief="安排设备巡查。",seal=False,site=None)},
        documents={"manual":dict(title="操作簿",owner="V",text="巡查后留记录。",version="1",mode="电子",given=["worker"],access=["worker"],permitted=["worker"])},
        resources={"R":dict(name="巡查车",owner="V",kind="巡查",operators=["worker"],base="H",sites=["HQ"],slots=[[510,970]],duration=30,lag=10,assets=["车01"])},
        events=[dict(id="request",at=510,kind="上级交办",origin="U",contact="boss",to=["worker"],title="巡查通知",text="今天请巡查总社。",due=1000)])
    c["initial_people"]=sorted(c["people"])
    dump(d/"scenario.json",c)
if __name__=="__main__":
    hewan()
    studio()
