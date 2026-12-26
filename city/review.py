"""Verify and extract an observer-only snapshot, separate from all participants."""
import argparse, json, sqlite3
from contextlib import closing
from pathlib import Path
from city.core import City, stamp, digest

def summary(s):
    c=s["c"]
    def at(n):return stamp(c,n) if n is not None else None
    notices=[]
    for event in c["events"]:
        ref=event["id"]
        if ref not in s["docs"]:continue
        notices.append(dict(来文=ref,原件=event.get("parent") or ref,发出机构=c["units"][event["origin"]]["name"],
            类别=event["kind"],时刻=at(event["at"]),首批收件人=event["to"],原定期限=at(event["due"]),
            已到期限=any(x["ref"]==ref for x in s["deadlines"]),持件人=[p for p,d in s["desks"].items() if ref in d["copies"]],
            办文记录=[dict(x,time=at(x["at"])) for x in s["traces"] if x["doc"]==ref]))
    return {"场景":c["version"],"开局校验":digest(c),"模式":s["mode"],"研究者身份":s["human"],"当前时刻":at(s["now"]),
       "时刻数":len(s["history"]),"待答复":sorted(set(s["waiting"])-set(s["replies"])),"原始来件":notices,
       "已签发及回执":{k:v for k,v in s["docs"].items() if k.startswith("D-")},"全部办理痕迹":s["traces"],
       "作业":[dict(j,depart=at(j["start"]),available=at(j["finish"])) for j in s["jobs"]],
       "访问记录":s["audits"],"报告":s["reports"],"处理决定":s["decisions"],"未裁定动作":s["pending"],
       "说明":"持件仅指已送入个人材料。到期、办结陈述和作业回执不能单独证明实际服务兑现。"}

def extract(folder):
    path=Path(folder)/"city.sqlite"
    if not path.is_file():raise ValueError("未找到场次")
    with closing(sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True)) as src, closing(City(":memory:")) as db:
        src.backup(db.db)
        out=summary(db.replay("main"))
        out["账本校验"]=db.meta("main")
        return out

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("folder")
    args=parser.parse_args()
    print(json.dumps(extract(args.folder),ensure_ascii=False,indent=2))

