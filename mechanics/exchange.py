"""Offline bridge for HW01. No network, model execution, or automatic posting."""
import argparse
import hashlib
import json
from pathlib import Path

from mechanics import channels
from mechanics.world import receipt
from proof.ledger import Ledger, require

ARCHIVE=Path(__file__).resolve().parents[1]/"runs"/"HW01"
PROTOCOL="""继续只扮演你本人。以下通信约定取代本会话旧的发信条数与字数限制。按需要决定是否联系、联系谁、写多少、发几件，允许不发。分送给多人时各列一条。本人经历和判断由你决定，其他人的回应和外部事实以实际收到的材料为准。只在模拟中行动，不使用工具，不访问外部资料或其他会话。
只回 JSON 对象，字段为“办理”（本人行动或打算）、“发信”（数组，无信填 []）、“留存”（个人便笺，可空）。每封填“给”（两位编号）和“原文”，可填“渠道”（如短信、公众留言、工作函）。未注明时系统不猜。回复偏好可写在正文。
转述时可填“方式”为“转述”、“依据”为你已看到的信件编号，原文自行概括，别人只见你实际转出的内容。选择“转发”并提供依据时，随信保留上一封的发件人、渠道和正文。新发信不需依据。办理和留存不会被自动转发。来信是对方的说法。
一次写不完可用“续页”字段设为 true，续页只写新增内容，最后一页用 false。单页可省略此字段。"""
# Each page is an independently valid object. The host handles technical retries.


def batch(reply):
    pages = reply if isinstance(reply,list) else [reply]
    require(bool(pages),"missing reply")
    letters=[]
    for i,page in enumerate(pages):
        require(isinstance(page,dict) and set(page)<={"办理","发信","留存","续页"}
                and isinstance(page.get("发信"),list) and
                all(isinstance(page.get(k,""),str) for k in ("办理","留存")),
                "invalid reply, retain original and retry")
        require(page.get("续页",False) is (i+1<len(pages)), "missing or misordered page")
        for row in page["发信"]:
            require(isinstance(row,dict) and set(row)<={"给","原文","渠道","方式","依据"}
                    and all(isinstance(v,str) for v in row.values())
                    and "给" in row and "原文" in row, "invalid message")
            mode={"新发":"new","转述":"retell","转发":"forward"}.get(row.get("方式","新发"))
            require(mode and ((mode=="new")==("依据" not in row)), "invalid source")
            l=dict(kind="send",to=row["给"],text=row["原文"],channel=row.get("渠道") or "未注明",mode=mode)
            if "依据" in row:
                l["source"]=row["依据"]
            letters.append(l)
    return dict(kind="batch",letters=letters,pages=pages)


def archive_seed(folder=ARCHIVE):
    root=Path(folder)
    sums={p:h for h,p in (line.split("  ",1) for line in (root/"SHA256SUMS").read_text(encoding="utf8").splitlines())}
    def get(path):
        raw=(root/path).read_bytes()
        require(hashlib.sha256(raw).hexdigest()==sums[path],"source changed: "+path)
        return json.loads(raw)
    tail=get("turns/08.json")
    incoming=get("pending.json")
    computed=[dict(ref=[8,row["actor"],i],text=m["原文"],to=m["给"],**{"from":row["actor"]})
              for row in tail for i,m in enumerate(row["reply"]["发信"])]
    require(incoming==computed,"pending items differ from last outbox")
    names=get("design.json")["role_names"]
    ids={r["person"]:r["thread"] for r in get("threads.json")}
    require(set(names)==set(ids) and len(set(ids.values()))==len(names),"bad binding")
    defaults=json.loads(Path(__file__).with_name("hewan.json").read_text(encoding="utf8"))["communications"]
    return dict(names=names,threads=ids,pending=incoming,prior="HW01/08",
                delivery_minutes=defaults["delivery_minutes"], dispatch_gap=defaults["dispatch_gap"],
                people=sorted(names))


def _preview(s,p,at):
    remaining={k:m for k,m in s["mail"].items() if m["to"]==p and m["at"]<=at and k not in s["shown"]}
    since=s["cursor"].get(p,0)
    status=[r for r in s["receipts"][p][since:] if r["status"]!="displayed"]
    lines=[s["protocol"], "模拟分钟 +%d（从11月3日11:30起）。"%at,
           "上次发件回执（发出不代表他人已阅）"]
    lines.extend(f"{r['status']} / 第{r['item']+1}件" for r in status if "item" in r)
    if not status:
        lines.append("无")
    lines.append("本时段的来件")
    # Only the researcher sees the sender's item index. A recipient cannot infer
    # the existence of mail to other people from gaps in an outbox sequence.
    offset=sum(r["status"]=="displayed" for r in s["receipts"][p])
    ids=sorted(remaining,key=lambda mid:remaining[mid]["at"])
    for n,mid in enumerate(ids,offset+1):
        m=remaining[mid]
        fields={"编号":f"收{n:05d}","来自":m["sender"],"渠道":m["channel"],"原文":m["text"]}
        if "forwarded" in m:
            fields["原件"]=m["forwarded"]
        lines.append(json.dumps(fields,ensure_ascii=False))
    if not remaining:
        lines.append("无")
    return dict(prompt="\n".join(lines),ids=ids)


class Exchange(Ledger):
    """Two commits per decision. Preview is not proof of receipt. No automatic delivery."""
    version="hewan-HW01-channel-v2"
    @staticmethod
    def new_state():
        return {}

    @staticmethod
    def check_fork(s):
        require(s and not s["draft"],"complete this window first")

    @staticmethod
    def reduce_event(s,minute,kind,data):
        if kind=="carry":
            require(not s and minute==0,"invalid handoff")
            c=data["config"]
            channels.validate(c)
            require(type(c["delivery_minutes"]) is int and c["delivery_minutes"]>=1,"invalid latency")
            s.update(scenario=c,now=0,mail={},protocol=data["protocol"],cursor={},queue={},
                     receipts={p:[] for p in c["people"]},requests={},draft={},shown={})
            for row in c["pending"]:
                mid="H/"+"/".join(map(str,row["ref"]))
                require(mid not in s["mail"] and row["to"] in s["receipts"] and
                        row["from"] in s["receipts"],"invalid prior message")
                s["mail"][mid]=dict(sender=row["from"],to=row["to"],text=row["text"],
                                    depart=0,at=1,channel="旧记录未注明")
            return
        if kind=="prepare":
            require(not s["draft"] and minute>s["now"],"unfinished or reversed window")
            group=data["people"]
            require(group and set(group)<=set(s["receipts"]) and len(group)==len(set(group)),"bad participants")
            s["now"]=minute
            s["draft"]={p:_preview(s,p,minute) for p in group}
            return
        require(kind=="commit" and s["draft"] and minute==s["now"],"no matching window")
        replies=data["replies"]
        require(set(replies)==set(s["draft"]),"missing or unexpected respondents")
        packets={p:batch(r) for p,r in replies.items()}
        for p in sorted(replies):
            draft=s["draft"][p]
            s["cursor"][p]=len(s["receipts"][p])
            # IDs come exclusively from the prior frozen draft. Only these can
            # be cited immediately. New mail never enters this window.
            for mid in draft["ids"]:
                s["shown"][mid]=minute
                channels._read(s,p,mid,receipt)
            inbox=(r["id"] for r in s["receipts"][p] if r["status"]=="displayed")
            refs={f"收{n:05d}":mid for n,mid in enumerate(inbox,1)}
            for letter in packets[p]["letters"]:
                if "source" in letter:
                    letter["source"]=refs.get(letter["source"])
            channels.process(s,p,packets[p],receipt,presented=draft["ids"])
            s["requests"][f"{minute}/{p}"]={"prompt":draft["prompt"],"reply":replies[p]}
        s["draft"]={}

    def start(self, run, config):
        self.create(run)
        self.record(run,"carry",0,"carry",config=config,protocol=PROTOCOL)

    def prepare(self,run,at,people):
        return self.record(run,f"prepare/{at}",at,"prepare",people=sorted(people))

    def commit(self,run,at,replies):
        return self.record(run,f"commit/{at}",at,"commit",replies=replies)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("db",type=Path)
    parser.add_argument("command",choices=("init","prepare","show","submit","status"))
    parser.add_argument("--minute",type=int)
    parser.add_argument("--person",action="append")
    parser.add_argument("--file",type=Path)
    parser.add_argument("--archive",type=Path,default=ARCHIVE)
    args=parser.parse_args()
    if args.command!="init" and not args.db.is_file():
        parser.error("database not found")
    db=Exchange(args.db)
    run="continuation"
    try:
        if args.command=="init":
            db.start(run,archive_seed(args.archive))
        if args.command in ("prepare","submit") and args.minute is None:
            parser.error("supply --minute")
        if args.command=="prepare":
            db.prepare(run,args.minute,args.person or list(db.replay(run)["receipts"]))
        if args.command=="submit":
            if not args.file:
                parser.error("supply --file")
            db.commit(run,args.minute,json.loads(args.file.read_text(encoding="utf8")))
        s=db.replay(run)
        if args.command=="show":
            if len(args.person or [])!=1 or args.person[0] not in s["draft"]:
                parser.error("specify one prepared person")
            print(s["draft"][args.person[0]]["prompt"])
            return
        print(json.dumps(dict(minute=s["now"],prepared=list(s["draft"]),presented=len(s["shown"]),
                              pending=len(s["mail"])-len(s["shown"])),ensure_ascii=False))
    finally:
        db.close()


if __name__=="__main__":
    main()
