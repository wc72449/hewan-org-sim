import tempfile
import unittest
from pathlib import Path

from ledger import Ledger, demo, view


class Probe(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "test.sqlite"
        self.db = Ledger(self.path)
        self.addCleanup(lambda: self.db.close())
        self.frames = demo(self.db)

    def state(self, seq=None, run="main"):
        return self.db.replay(run, seq)

    def test_post_delivery_is_not_open(self):
        self.assertFalse(view(self.state(7), "zhou")["inbox"])
        z = view(self.state(8), "zhou")
        self.assertEqual(z["inbox"], ["中心值班函"])
        self.assertFalse(z["seen"])
        self.assertEqual(view(self.state(8), "zhou"), z)
        self.assertIn("周四", view(self.state(9), "zhou")["seen"][0])

    def test_personal_mail_and_grant_survive_post_change(self):
        old = view(self.state(), "lin")
        new = view(self.state(), "zhou")
        self.assertIsNone(old["post"])
        self.assertEqual(old["powers"], ["查阅专题底稿"])
        self.assertIn("取水点", old["seen"][0])
        self.assertNotIn("取水点", str(new))
        self.assertNotIn("查阅专题底稿", new["powers"])
        self.assertNotIn("中心值班函", str(old))

    def test_access_denied_does_not_commit(self):
        head = self.db.meta("main")
        for p, mid in [("zhou", "a"), ("lin", "b")]:
            with self.assertRaisesRegex(ValueError, "access denied"):
                self.db.record("main", "bad", 28, "open", person=p, id=mid)
        self.assertEqual(head, self.db.meta("main"))

    def test_fork_no_future_or_sibling_memories(self):
        for child in ["east", "west"]:
            self.db.fork("main", 6, child)
            self.assertEqual(self.db.meta(child)[1], self.frames[5]["check"])
        self.db.record("east", "arrive", 15, "deliver", id="b")
        self.db.record("east", "read", 16, "open", person="lin", id="b")
        self.assertIn("周四", str(view(self.state(run="east"), "lin")))
        self.assertNotIn("周四", str(view(self.state(run="west"), "lin")))
        self.assertNotIn("周四", str(view(self.state(), "lin")))
        self.assertEqual(self.db.meta("main")[1], self.frames[-1]["check"])

    def test_hidden_change_does_not_affect_other_input(self):
        self.db.fork("main", 5, "alt")
        self.db.record("alt", "alt-6", 12, "send", id="b", sender="chen", to="post",
                       subject="中心值班函", body="TEST-CANARY")
        self.assertNotEqual(self.state(6), self.state(run="alt"))
        for p in ["lin", "zhou"]:
            self.assertEqual(view(self.state(6), p), view(self.state(run="alt"), p))

    def test_two_promises_one_attendance(self):
        for site in ("A", "B"):
            self.db.record("main", site, 30, "promise", slot="T1@ThuPM", site=site)
        self.db.record("main", "doA", 31, "attend", slot="T1@ThuPM", site="A")
        with self.assertRaises(ValueError):
            self.db.record("main", "doB", 31, "attend", slot="T1@ThuPM", site="B")
        self.assertEqual(2, len(self.state()["committed"]))
        self.assertEqual({"T1@ThuPM": "A"}, self.state()["work"])

    def test_retry_same_effect_only(self):
        self.assertEqual(self.db.record("main", "op9", 22, "open", person="zhou", id="b"), 9)
        with self.assertRaisesRegex(ValueError, "retry input"):
            self.db.record("main", "op9", 22, "open", person="lin", id="b")
        self.assertEqual(9, self.db.meta("main")[0])

    def test_reopen_and_missing_receipt(self):
        for person in ("lin", "zhou"):
            self.db.record("main", "plan-"+person, 30, "prepare", person=person,
                           id=person, input=view(self.state(), person))
        self.db.record("main", "reply-lin", 30, "receipt", id="lin", reply="等待")
        old = self.state()
        self.db.close()
        self.db = Ledger(self.path)
        self.assertEqual(old, self.state())
        missing = [k for k, req in self.state()["requests"].items() if req["reply"] is None]
        self.assertEqual(missing, ["zhou"])
        with self.assertRaisesRegex(ValueError, "pending"):
            self.db.fork("main", 12, "unsafe")
        self.db.record("main", "reply-zhou", 30, "receipt", id="zhou", reply="询问")
        self.assertEqual("等待", self.state()["requests"]["lin"]["reply"])

    def test_missing_event_stops_replay(self):
        with self.db.db:
            self.db.db.execute("DELETE FROM events WHERE run='main' AND seq=4")
        with self.assertRaisesRegex(ValueError, "gap/order at 4"):
            self.state()

    def test_altered_event_stops_replay(self):
        with self.db.db:
            self.db.db.execute("UPDATE events SET minute=7 WHERE run='main' AND seq=4")
        with self.assertRaisesRegex(ValueError, "mismatch at 4"):
            self.state()

    def test_independent_fixture_run(self):
        other = Ledger(":memory:")
        self.addCleanup(other.close)
        self.assertEqual(self.frames, demo(other))


if __name__ == "__main__":
    unittest.main()
