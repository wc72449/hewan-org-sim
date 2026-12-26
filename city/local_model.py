"""Optional, explicitly invoked adapter for a locally operated chat service."""
import argparse, json, time, http.client, sys
from pathlib import Path
from city.core import parse, minute
from city.room import publish

def ask(port,model,messages):
    api=http.client.HTTPConnection("127.0.0.1",port,timeout=300)
    try:
        request=json.dumps(dict(model=model,messages=messages,stream=False),ensure_ascii=False).encode("utf8")
        api.request("POST","/v1/chat/completions",request,{"Content-Type":"application/json"})
        res=api.getresponse()
        if res.status!=200:raise ValueError("本机接口返回 HTTP "+str(res.status))
        return json.loads(res.read())["choices"][0]["message"]["content"]
    finally:api.close()

def pending(folder):
    for path in sorted((folder/"agents").glob("*/*.input.json"),key=lambda f:(int(f.name.split(".")[0]),f.parent.name)):
        target=path.with_name(path.name.replace(".input.",".reply."))
        if not target.exists():yield path,target

def drive(path,target,port,model,query=ask):
    def read(p):return json.loads(p.read_text(encoding="utf8"))
    pkt=read(path)
    p=path.parent.name
    if p!=pkt["person"] or target.exists():raise ValueError("身份或答复文件不符")
    # Each invocation is stateless. The projected desk already contains this
    # person's inbox, notes, private work and outbox across the whole run.
    messages=[dict(role="system",content=pkt["instructions"]),
              dict(role="user",content=json.dumps(pkt["view"],ensure_ascii=False))]
    raw=query(port,model,messages)
    record=dict(person=p,minute=pkt["minute"],model=model,reply=raw)
    trial=1
    while path.with_name(str(pkt["minute"])+".model."+str(trial)+".json").exists():trial+=1
    publish(path.with_name(str(pkt["minute"])+".model."+str(trial)+".json"),record)
    answer=json.loads(raw)
    _,_,pages=parse({},answer)
    for page in pages:
        if page.get("再看"):
            if minute(dict(epoch=pkt["view"]["time"][:10]),page["再看"])<=pkt["minute"]%1440:
                raise ValueError("再看时刻已经过去，请检查原答复")
    if target.exists():raise ValueError("已收到另一份答复")
    publish(target,dict(person=p,minute=pkt["minute"],input_hash=pkt["input_hash"],answer=answer))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("--port",type=int,required=True)
    parser.add_argument("--model",required=True)
    parser.add_argument("--windows",type=int,default=1,help="至多处理几个模拟时刻")
    a=parser.parse_args()
    if not (a.folder/"city.sqlite").is_file() or not 1<=a.port<=65535 or a.windows<=0:parser.error("请核实本场目录、端口和时段数")
    count=0
    while count<a.windows:
        items=list(pending(a.folder))
        if not items:break
        t=items[0][0].name.split(".")[0]
        for src,dst in items:
            if src.name.split(".")[0]!=t:continue
            drive(src,dst,a.port,a.model)
            print(src.parent.name,t,"答复已保存",flush=True)
        count+=1
        if count<a.windows:
            for _ in range(10):
                time.sleep(.5)
                if next(pending(a.folder),None):break
    print("本次处理时刻数",count,"。未收到的新任务保持等待。")

if __name__=="__main__":
    try:main()
    except (OSError,KeyError,ValueError,TypeError,IndexError) as exc:
        print("已暂停，未代填缺失答复。",exc,file=sys.stderr)
        sys.exit(1)

