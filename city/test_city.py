from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import json, unittest
from city.core import City, load, validate, setup, project, resolve, stamp, digest, minute
from city.room import Room, packet, publish

def reply(*ops,**kwargs):
    return dict({"发信":[],"动作":list(ops)},**kwargs)

def step(s,answers=None):
    answers=answers or {}
    assert set(answers)<=set(s["waiting"]), (s["now"],s["waiting"],answers.keys())
    s["replies"]={p:dict(answer=answers.get(p,reply())) for p in s["waiting"]}
    resolve(s)

def ww(s,t):
    while s["now"]<t and not s["finished"]:step(s)
    assert s["now"]==t,(s["now"],t)

class Landscape(unittest.TestCase):
    def setUp(self):
        self.c=load()
    def test_directory(self):
        c=self.c
        self.assertEqual((len(c["people"]),len(c["units"]),len(c["places"])),(25,86,30))
        u=c["units"]
        self.assertEqual([u[k]["parent"] for k in ["EA","EB","LA","LB","MC"]],["CE"]*4+["PE"])
        for bad in ["cycle","dangling","duplicate","time"]:
            d=deepcopy(c)
            if bad=="cycle":d["units"]["CG"]["parent"]="EA"
            if bad=="dangling":d["people"]["03"]["contacts"].append("missing")
            if bad=="duplicate":d["events"][2]["id"]="S01"
            if bad=="time":d["events"][0]["due"]=1
            with self.assertRaises(ValueError):validate(d)
    def test_fair_personal_view_and_opening(self):
        s=setup(self.c,None,"live")
        self.assertEqual(len(s["waiting"]),25)
        for p in s["waiting"]:
            self.assertEqual(project(s,p),project(setup(self.c,p,"live"),p))
        self.assertIn("S01",project(s,"09")["documents"])
        self.assertNotIn("S01",project(s,"01")["documents"])
        self.assertNotIn("S02",project(s,"05")["documents"])
        self.assertNotIn("PARK",project(s,"07")["resources"])
        self.assertNotIn("08",project(s,"02")["contacts"])
        self.assertNotIn("A04",project(s,"02")["documents"])
    def test_top_down_independent_clocks(self):
        s=setup(self.c,None,"live")
        step(s)
        self.assertEqual((s["now"],s["waiting"]),(530,["05"]))
        self.assertEqual(project(s,"05")["inbox"][0]["doc"],"S02")
        ww(s,540)
        self.assertEqual(s["waiting"],["01"])
        ww(s,580)
        self.assertIn("S03",project(s,"02")["documents"])
        self.assertNotIn("S01",project(s,"02")["documents"])
        while not s["finished"]:step(s)
        self.assertEqual(len(s["deadlines"]),7)
        self.assertFalse(s["decisions"] or s["jobs"] or s["traces"])
        self.assertEqual(s["docs"]["S04"]["parent"],"S01")
    def test_office_stages_and_link(self):
        s=setup(self.c,None,"live")
        step(s,{"09":reply({"操作":"登记","文件":"S01"},{"操作":"拟办","文件":"S01","给":"24","内容":"核录"})})
        self.assertEqual(s["now"],520)
        self.assertEqual(project(s,"24")["inbox"][0]["doc"],"S01")
        step(s,{"24":reply({"操作":"发文","文件":"S01","给":"01","标题":"工程核验","内容":"附分办","期限":"2026-11-04 09:00"})})
        self.assertEqual(s["now"],530)
        d=project(s,"01")
        self.assertEqual(d["documents"][d["inbox"][0]["doc"]]["parent"],"S01")
        self.assertNotIn("S01",d["documents"])
        self.assertNotIn("S01",project(s,"02")["documents"])
        self.assertEqual(len(s["traces"]),3)
    def test_contested_archive_path(self):
        s=setup(self.c,None,"live")
        step(s,{"04":reply({"操作":"查档","文件":"A13"}),"06":reply(再看="2026-11-02 08:33")})
        self.assertIn("A13",project(s,"04")["documents"])
        self.assertEqual(project(s,"06")["evidence"],{})
        self.assertFalse(s["decisions"])
        step(s)
        step(s,{"06":reply({"操作":"查日志"})})
        eid=next(iter(project(s,"06")["evidence"]))
        step(s,{"06":reply({"操作":"报告","内容":"核实","证据":eid})})
        self.assertFalse(s["decisions"])
        doc=next(iter(s["reports"]))
        self.assertIn(doc,project(s,"10")["documents"])
        for result in ("不予处理","书面警告"):
            alt=deepcopy(s)
            step(alt,{"10":reply({"操作":"裁定","内容":result,"文件":doc})})
            self.assertEqual(alt["decisions"][eid]["text"],result)
            ww(alt,540)
            self.assertEqual(any(m["channel"]=="处理通知" for m in project(alt,"04")["inbox"]),result=="书面警告")
    def test_unauthorized_statement_does_not_bind(self):
        s=setup(self.c,None,"live")
        step(s,{"07":reply({"操作":"发文","给":"02","内容":"正文","标题":"示例"},{"操作":"其他行动","内容":"自称已办完"},办理="已经办完",留存="本人便笺",发信=[{"给":"02","原文":"声称已完成"}])})
        self.assertFalse(s["traces"] or s["jobs"])
        self.assertEqual(len(s["pending"]),1)
        ww(s,515)
        d=project(s,"02")
        self.assertEqual(d["inbox"][0]["text"],"声称已完成")
        self.assertNotIn("本人便笺",str(d))
    def test_omission_and_unbounded(self):
        s=setup(self.c,None,"live")
        m={"给":"02","渠道":"公众留言","原文":"请回短信。"*60}
        step(s,{"08":[dict(发信=[m]*100,续页=True),dict(发信=[m]*201)]})
        self.assertEqual(len(project(s,"02")["inbox"]),301)
        step(s,{"02":reply(发信=[{"给":"03","原文":"问询","方式":"转述","依据":"收00001"},{"给":"01","原文":"附","方式":"转发","依据":"收00001"}])})
        self.assertNotIn("forwarded",project(s,"03")["inbox"][0])
        self.assertEqual(project(s,"01")["inbox"][0]["forwarded"]["channel"],"公众留言")
    def test_cross_resource_assignment_and_receipt(self):
        s=setup(self.c,None,"live")
        step(s,{"02":reply({"操作":"排期","资源":"T1","地点":"Y6","出发":"2026-11-03 08:30"}),
                "05":reply({"操作":"排期","资源":"T1","地点":"Y6","出发":"2026-11-03 08:30"})})
        self.assertEqual(len(s["jobs"]),1)
        j=s["jobs"][0]
        self.assertEqual(j["arrive"]-j["start"],68)
        self.assertEqual(j["actor"],"05")
        self.assertNotIn("receipt",j)
        ww(s,j["finish"])
        self.assertIn(j["receipt"],project(s,"05")["documents"])
        self.assertNotIn(j["receipt"],project(s,"02")["documents"])
        self.assertFalse(s["traces"])
    def test_slot_bounds_4_plus_4_plus_2(self):
        s=setup(self.c,None,"live")
        inputs={}
        for pid,rid,points in [("15","JA",["J1","J2","J3","J4"]),("16","YB",["Y1","Y2","Y3","Y4"]),("05","T1",["J5","Y5"])]:
            openings=[a for a,b in self.c["resources"][rid]["slots"] if 7*1440<=a<12*1440]
            self.assertEqual(len(openings),len(points))
            inputs[pid]=reply(*[dict(操作="排期",资源=rid,地点=x,出发=stamp(self.c,t)) for x,t in zip(points,openings)])
        step(s,inputs)
        self.assertEqual(len(s["jobs"]),10)
        self.assertLessEqual(max(j["finish"] for j in s["jobs"]),minute(self.c,"2026-11-13 12:00"))

class Persistence(unittest.TestCase):
    def setUp(self):
        t=TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.path=Path(t.name)
    def test_solo_keeps_identity(self):
        r=Room(self.path)
        r.start("09","solo")
        state=r.display()
        self.assertNotIn("events",str(state))
        cmd={"minute":510,"input_hash":state["input_hash"],"answer":reply({"操作":"拟办","文件":"S01","给":"24"},再看="2026-11-02 09:10")}
        with self.assertRaises(ValueError):r.put("09","agent",cmd)
        r.put("09","human",cmd)
        r.put("09","human",cmd)
        self.assertEqual(len(r.s["history"]),1)
        r.close()
        r=Room(self.path)
        self.addCleanup(r.close)
        self.assertEqual(r.s["now"],550)
        self.assertEqual(r.s["desks"]["24"]["copies"].count("S01"),1)
        with self.assertRaises(ValueError):r.start("10","solo")
        self.assertEqual(r.s["history"][0]["replies"]["09"]["source"],"human")
    def test_restart_mixed_roles_noncity_and_fork(self):
        r=Room(self.path,"studio")
        r.start("boss","live")
        r.pump()
        folder=self.path/"agents"
        self.assertFalse((folder/"boss").exists())
        data=json.loads((folder/"worker/510.input.json").read_text())
        self.assertNotIn("河湾市",str(data))
        publish(folder/"worker/510.reply.json",dict(person="worker",input_hash=data["input_hash"],minute=510,answer=reply({"操作":"排期","资源":"R","地点":"HQ","出发":"2027-04-01 09:00"})))
        r.pump()
        self.assertEqual(r.s["now"],510)
        self.assertFalse(r.s["jobs"])
        with self.assertRaises(ValueError):r.db.fork("main",2,"premature")
        r.close()
        r=Room(self.path)
        self.addCleanup(r.close)
        h=r.display()["input_hash"]
        r.put("boss","human",dict(minute=510,input_hash=h,answer=reply()))
        self.assertEqual(r.s["jobs"][0]["finish"],600)
        self.assertEqual(r.s["now"],511)
        r.db.fork("main",3,"alternate")
        self.assertEqual(r.s,r.db.replay("alternate"))
        self.assertEqual(r.s["history"][0]["replies"]["worker"]["source"],"agent")
    def test_forged_or_partial_packet(self):
        db=City(self.path/"test.db")
        self.addCleanup(db.close)
        db.start("x",load("studio"),"boss")
        initial=db.replay("x")
        for raw,h in [(reply(),"invalid"),(dict(发信=[],续页=True),digest(project(initial,"boss")))]:
            with self.assertRaises(ValueError):db.answer("x","boss",510,raw,"human",h)
        self.assertEqual(db.replay("x"),initial)


class Outside(unittest.TestCase):
    def test_bridge_personal_only_and_review(self):
        from city.local_model import pending, drive
        from city.review import extract
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            r=Room(root,"studio")
            try:
                r.start("boss","live")
                r.pump()
                task,target=next(pending(root))
                self.assertEqual(task.parent.name,"worker")
                with self.assertRaises(ValueError):
                    drive(task,target,8000,"test",lambda *args:"bad reply")
                self.assertFalse(target.exists())
                def stub(port,model,messages):
                    self.assertEqual(len(messages),2)
                    self.assertEqual(json.loads(messages[1]["content"]),project(r.s,"worker"))
                    self.assertNotIn("河湾",messages[1]["content"])
                    return '{"发信":[]}'
                drive(task,target,8000,"test",stub)
                r.pump()
                self.assertFalse(list(pending(root)))
                report=extract(root)
                self.assertEqual(report["待答复"],["boss"])
                self.assertEqual(report["原始来件"][0]["来文"],"request")
                self.assertEqual(report["账本校验"],r.db.meta("main"))
            finally:r.close()
    def test_all_roles_file_boundary(self):
        with TemporaryDirectory() as tmp:
            r=Room(tmp)
            try:
                r.start(None,"live")
                r.pump()
                inp=list(Path(tmp).glob("agents/*/*.input.json"))
                self.assertEqual(len(inp),25)
                for path in inp:
                    x=json.loads(path.read_text(encoding="utf8"))
                    self.assertEqual(x["view"]["id"],path.parent.name)
                    self.assertEqual(x["view"],project(r.s,path.parent.name))
                    publish(path.with_name("510.reply.json"),dict(person=x["person"],minute=510,input_hash=x["input_hash"],answer=reply()))
                r.pump()
                self.assertEqual(r.s["now"],530)
                self.assertEqual(len(r.s["history"]),1)
                self.assertEqual(len(r.s["history"][0]["replies"]),25)
            finally:r.close()

