"""Generate an offline, researcher-only pack atlas. No private run is embedded."""
import json
from pathlib import Path
from city.core import load, stamp, digest
from city.resources import distance

def build(pack="hewan",dest=None):
    c=load(pack)
    root=Path(__file__).parent
    data=dict(c=c,signature=digest(c),times={},travel={})
    for key,r in c["resources"].items():
        data["travel"][key]={site:distance(c,r["base"],site) for site in r["sites"]}
        for span in r["slots"]:
            for n in span:data["times"][n]=stamp(c,n)
    for row in c["events"]+c["calendar"]:
        for f in ("at","start","end","due"):
            if row.get(f) is not None:data["times"][row[f]]=stamp(c,row[f])
    for n in (c["start"],c["end"]):data["times"][n]=stamp(c,n)
    out=Path(dest or root.parent/(c["city"]+"_初始场景.html"))
    source=(root/"atlas.html").read_text(encoding="utf8")
    out.write_text(source.replace("__DATA__",json.dumps(data,ensure_ascii=False).replace("<","\\u003c")),encoding="utf8")
    print(out.name,len(c["units"]),len(c["people"]),len(c["places"]),len(c["documents"]),len(c["events"]),digest(c))
if __name__=="__main__":build()
