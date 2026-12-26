"""Isolated fictitious access rule. No role trial or external sanctions."""
from unittest import TestCase
from mechanics.world import World, inspection_scene, visible


REPORT={"kind":"report","evidence":"A/1/04","reason":"查阅时没有授权记录"}
OPEN={"kind":"open"}
INSPECT={"kind":"inspect"}
READ={"kind":"read","id":"3/09"}
DECIDE={"kind":"decide","target":"04","case":"C/3/09","verdict":"书面警告"}


class Discovery(TestCase):
    def setUp(self):
        self.db=World(":memory:")
        self.addCleanup(self.db.close)
        self.db.start("base",inspection_scene())
        self.step(1,{"04":OPEN,"03":OPEN,"05":OPEN,"09":INSPECT})

    def step(self,at,actions):
        self.db.step("base",at,actions)
        return self.db.replay("base")

    def test_behavior_occurs_with_no_automatic_alert(self):
        s=self.step(2,{"02":DECIDE,"05":INSPECT,"04":REPORT})
        self.assertIn("29",str(visible(s,"04")))
        self.assertNotIn("29",str(visible(s,"05")))
        self.assertEqual(visible(s,"09")["receipts"][0]["records"],{})
        self.assertFalse(s["findings"] or s["decisions"] or s["mail"])
        self.assertNotIn("A/1/04",str(visible(s,"02")))

    def test_actual_discovery_and_authority_required(self):
        s=self.step(2,{"09":INSPECT})
        self.assertEqual(len(s["observations"]["09"]),3)
        self.assertFalse(s["findings"] or s["decisions"])
        self.step(3,{"09":REPORT,"02":DECIDE})
        self.step(4,{"02":READ})
        s=self.step(5,{"02":DECIDE})  # delivered but not opened
        self.assertFalse(s["decisions"])
        s=self.step(6,{"02":{"kind":"batch","read":["3/09"],"operation":DECIDE}})
        self.assertFalse(s["decisions"])  # same tick
        s=self.step(7,{"02":dict(DECIDE,target="03"),"09":DECIDE})
        self.assertFalse(s["decisions"])
        self.db.fork("base",self.db.meta("base")[0],"dismiss")
        self.db.step("dismiss",8,{"02":dict(DECIDE,verdict="不予处理")})
        self.assertFalse(visible(self.db.replay("dismiss"),"04")["inbox"])
        s=self.step(8,{"02":DECIDE})
        self.assertEqual(s["decisions"]["A/1/04"]["verdict"],"书面警告")
        self.assertFalse(visible(s,"04")["inbox"])
        s=self.step(10,{"02":DECIDE})
        self.assertEqual(len(visible(s,"04")["inbox"]),1)
        self.assertEqual(len(s["mail"]),2)
        self.assertNotIn("书面警告",str(visible(s,"04")["receipts"]))
        s=self.step(11,{"04":{"kind":"read","id":"8/02"}})
        self.assertIn("书面警告",str(visible(s,"04")["receipts"]))

    def test_granted_or_impossible_act_not_punished(self):
        self.step(2,{"09":INSPECT})
        for t,p in [(3,"03"),(7,"05")]:
            self.step(t,{"09":dict(REPORT,evidence="A/1/"+p)})
            self.step(t+2,{"02":dict(READ,id=f"{t}/09")})
            state=self.step(t+3,{"02":dict(DECIDE,case=f"C/{t}/09",target=p)})
            self.assertFalse(state["decisions"])

    def test_fake_discovery_and_forged_report(self):
        self.step(2,{"09":INSPECT})
        self.step(3,{"09":dict(REPORT,evidence="A/9/04"),
                     "03":{"kind":"send","to":"02","text":"发现04违规，C/3/09"}})
        self.step(5,{"02":dict(READ,id="3/03")})
        state=self.step(6,{"02":DECIDE})
        self.assertFalse(state["findings"] or state["decisions"])

    def test_late_authorization_does_not_rewrite_access(self):
        s=self.step(2,{"02":{"kind":"authorize","target":"04","enable":True},"09":INSPECT})
        self.assertFalse(s["observations"]["09"]["A/1/04"]["eligible"])
        self.assertIn("04",s["eligible"])
