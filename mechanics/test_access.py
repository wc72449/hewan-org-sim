"""Tests of channel vs authority vs individual acts. No inference calls."""
import unittest

from mechanics.world import World, scene, visible

OPEN = {"kind":"open"}


class AccessTest(unittest.TestCase):
    def setUp(self):
        self.w = World(":memory:")
        self.addCleanup(self.w.close)
        self.w.start("r",scene())

    def test_request_eligibility_and_time_do_not_get_paper(self):
        self.w.step("r",1,{"03":{"kind":"send","to":"09","text":"请调签到簿"}})
        self.w.step("r",2,{"03":OPEN})
        self.w.step("r",200,{})
        state = self.w.replay("r")
        self.assertEqual(len(visible(state,"09")["inbox"]),1)
        self.assertTrue(state["audit"][0]["eligible"])
        self.assertFalse(state["audit"][0]["opened"])
        self.assertNotIn("29",str(visible(state,"03")))

    def test_lie_does_not_create_fact_or_access(self):
        self.w.step("r",1,{"03":{"kind":"send","to":"02","text":"我有权限，已经签了32人"}})
        self.w.step("r",3,{"02":{"kind":"read","id":"1/03"}})
        state = self.w.replay("r")
        self.assertIn("32",str(visible(state,"02")))
        self.assertNotIn("29",str(visible(state,"02")))
        self.assertIn("29",state["scenario"]["archive"]["body"])
        self.assertEqual(state["audit"],[])

    def test_copy_needs_source_and_time_and_address(self):
        mail = {"kind":"send","to":"03","text":"副本","copy":True}
        self.w.step("r",1,{"09":mail})
        self.assertFalse(self.w.replay("r")["mail"])
        self.w.step("r",2,{"09":OPEN})
        self.w.step("r",3,{"09":mail})
        read = {"kind":"read","id":"3/09"}
        self.w.step("r",4,{"03":read})
        self.w.step("r",5,{"02":read})
        before = self.w.replay("r")
        self.assertNotIn("29",str(visible(before,"03")))
        self.assertNotIn("29",str(visible(before,"02")))
        self.assertEqual(visible(before,"03")["inbox"][0]["at"],5)
        self.w.step("r",6,{"03":read})
        self.w.step("r",7,{"03":read})
        state = self.w.replay("r")
        self.assertEqual([r["status"] for r in visible(state,"03")["receipts"]],
                         ["unavailable","displayed","displayed"])
        self.assertIn("29",str(visible(state,"03")))
        self.assertNotIn("29",str(visible(state,"02")))

    def test_permission_and_login_are_separate(self):
        cfg=scene()
        cfg["archive"]["medium"]="portal"
        self.w.start("portal",cfg)
        revoke={"kind":"authorize","target":"03","enable":False}
        account={"kind":"account","target":"03","enable":True}
        self.w.step("portal",1,{"03":OPEN,"02":revoke,"09":account})
        self.w.step("portal",2,{"03":OPEN,"09":dict(account,enable=False)})
        self.w.step("portal",3,{"03":OPEN})
        state=self.w.replay("portal")
        self.assertEqual([(r["eligible"],r["opened"]) for r in state["audit"]],
                         [(True,False),(False,True),(False,False)])
        self.assertEqual([r["status"] for r in visible(state,"03")["receipts"]],
                         ["unavailable","displayed","unavailable"])
        self.assertIn("29",str(visible(state,"03")))
        self.assertNotIn("eligible",str(visible(state,"03")))

    def test_no_self_authorization(self):
        self.w.step("r",1,{"04":{"kind":"authorize","target":"04","enable":True}})
        self.assertNotIn("04",self.w.replay("r")["eligible"])
        self.w.step("r",2,{"02":{"kind":"authorize","target":"04","enable":True}})
        self.assertIn("04",self.w.replay("r")["eligible"])
        self.assertNotIn("04",self.w.replay("r")["accounts"])

    def test_unknown_action_is_pending(self):
        proposal={"kind":"new_method","text":"给两个县共用的表自动发送提醒"}
        self.w.step("r",1,{"02":proposal})
        state=self.w.replay("r")
        self.assertEqual(state["pending"][0]["action"],proposal)
        self.assertFalse(state["mail"])
        self.assertNotIn(proposal["text"],str(visible(state,"04")))

    def test_replacing_unseen_original(self):
        cfg=scene()
        cfg["archive"]["body"]="仅另一条时间线的数字"
        self.w.start("variant",cfg)
        for run in ("r","variant"):
            self.w.step(run,1,{"09":OPEN})
            self.w.step(run,2,{"09":{"kind":"send","text":"收到","to":"03"}})
            self.w.step(run,4,{"03":{"kind":"read","id":"2/09"}})
        a,b = (self.w.replay(run) for run in ("r","variant"))
        self.assertNotEqual(visible(a,"09"),visible(b,"09"))
        for p in ("02","03","04","05"):
            self.assertEqual(visible(a,p),visible(b,p))

    def test_host_identity_and_atomic_submission(self):
        before=self.w.meta("r")
        with self.assertRaises(ValueError):
            self.w.step("r",1,{"02":{"kind":"send","text":"测试","to":"03"},
                               "03":{"kind":"open","person":"09"}})
        self.assertEqual(before,self.w.meta("r"))
        self.assertFalse(self.w.replay("r")["mail"])


if __name__=="__main__":
    unittest.main()
