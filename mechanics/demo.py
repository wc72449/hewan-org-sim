"""Rehearse machine effects with fixed actions, without writing to an existing study."""
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

from mechanics.world import World, scene, visible


def seen(db, branch, person):
    return sum("body" in r for r in visible(db.replay(branch),person)["receipts"])


def run(path):
    with closing(World(path)) as w:
        w.start("base",scene())
        w.step("base",1,{"03":{"kind":"send","to":"09","text":"请给我一份签到簿。"}})
        cursor=w.step("base",3,{"09":{"kind":"read","id":"1/03"}})
        for branch in ("silence","quote","copy"):
            w.fork("base",cursor,branch)
        w.step("silence",10,{})
        w.step("quote",4,{"09":{"kind":"send","to":"03","text":"我看到29个签名。"}})
        w.step("quote",10,{"03":{"kind":"read","id":"4/09"}})
        w.step("copy",4,{"09":{"kind":"open"}})
        w.step("copy",5,{"09":{"kind":"send","to":"03","text":"请查收。","copy":True}})
        w.step("copy",7,{})
        assert seen(w,"copy","03")==0
        w.step("copy",10,{"03":{"kind":"read","id":"5/09"}})
        heads={r:w.meta(r) for r in ("silence","quote","copy")}
    with closing(World(path)) as w:
        for branch,label in (("silence","保管人没有回复"),("quote","保管人只发了文字"),("copy","保管人另附了副本")):
            assert w.meta(branch)==heads[branch]
            view=visible(w.replay(branch),"03")
            texts=[x["text"] for x in view["receipts"] if x["status"]=="displayed"]
            print(label,"｜03 读到的回信",texts or "无","｜03 看到的原件副本数",seen(w,branch,"03"))
            assert seen(w,branch,"02")==0
        assert [seen(w,r,"03") for r in heads]==[0,0,1]


if __name__=="__main__":
    with TemporaryDirectory() as directory:
        run(Path(directory)/"world.sqlite")
