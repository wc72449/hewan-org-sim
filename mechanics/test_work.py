"""班组出勤、重试和分支的离线验证。"""

import tempfile
import unittest
from pathlib import Path

from mechanics.world import World, scene


def dispatch(site, duration=30):
    return {"kind": "start", "site": site, "duration": duration}


class WorkTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = str(Path(folder.name) / "world.sqlite")
        self.db = World(self.path)
        self.addCleanup(lambda: self.db.close())
        self.db.start("r", scene())

    def timeline(self, run="r"):
        return [(j["site"], j["start"], j["arrive"], j["end"])
                for j in self.db.replay(run)["jobs"]]

    def test_two_promises_and_elapsed_time_do_not_dispatch_a_team(self):
        for minute, recipient, site in [(1, "03", "甲县"), (2, "04", "乙县")]:
            self.db.step("r", minute, {"05": {
                "kind": "send", "to": recipient, "text": f"答应10分钟后到{site}出勤。"
            }})
        self.db.step("r", 60, {})
        self.assertEqual(len(self.db.replay("r")["mail"]), 2)
        self.assertEqual(self.timeline(), [])

    def test_travel_and_work_block_a_second_departure_until_release(self):
        self.db.step("r", 10, {"05": dispatch("乙县")})
        first = ("乙县", 10, 30, 60)
        self.assertEqual(self.timeline(), [first])
        for minute in (11, 29, 30, 59):
            with self.subTest(minute=minute):
                self.db.step("r", minute, {"05": dispatch("甲县")})
                self.assertEqual(self.timeline(), [first])
        self.db.step("r", 60, {"05": dispatch("甲县", 5)})
        self.assertEqual(self.timeline(), [first, ("甲县", 60, 80, 85)])

    def test_next_departure_uses_last_site_after_idle_time(self):
        self.db.step("r", 4, {"05": dispatch("甲县", 6)})
        self.db.step("r", 10, {"05": dispatch("乙县", 12)})
        self.db.step("r", 100, {})
        self.db.step("r", 101, {"05": dispatch("乙县", 8)})
        self.assertEqual(self.timeline(), [
            ("甲县", 4, 4, 10), ("乙县", 10, 30, 42), ("乙县", 101, 101, 109)
        ])

    def test_simultaneous_operators_have_no_implicit_priority(self):
        for run, order in [("forward", ["03", "05"]), ("reverse", ["05", "03"])]:
            with self.subTest(order=order):
                cfg = scene()
                cfg["team"]["operators"] = order
                self.db.start(run, cfg)
                sites = {"03": "甲县", "05": "乙县"}
                self.db.step(run, 1, {p: dispatch(sites[p]) for p in order})
                self.db.step(run, 2, {})
                self.assertEqual(self.timeline(run), [])
                self.db.step(run, 3, {"03": dispatch("乙县")})
                self.assertEqual(self.timeline(run), [("乙县", 3, 23, 53)])

    def test_reopen_in_transit_preserves_occupancy_and_retry_identity(self):
        seq = self.db.step("r", 5, {"05": dispatch("乙县")})
        before, meta = self.db.replay("r"), self.db.meta("r")
        self.db.close()
        self.db = World(self.path)
        self.assertEqual(self.db.replay("r"), before)
        self.assertEqual(self.db.step("r", 5, {"05": dispatch("乙县")}), seq)
        with self.assertRaises(ValueError):
            self.db.step("r", 5, {"05": dispatch("甲县")})
        self.assertEqual(self.db.meta("r"), meta)
        self.db.step("r", 6, {"05": dispatch("甲县")})
        self.assertEqual(self.timeline(), [("乙县", 5, 25, 55)])

    def test_fork_inherits_occupied_interval_but_not_parent_future(self):
        cut = self.db.step("r", 5, {"05": dispatch("乙县")})
        self.db.step("r", 55, {"05": dispatch("甲县", 10)})
        parent = self.db.meta("r")
        self.db.fork("r", cut, "new")
        self.db.step("new", 54, {"05": dispatch("甲县")})
        first = ("乙县", 5, 25, 55)
        self.assertEqual(self.timeline("new"), [first])
        self.db.step("new", 55, {"05": dispatch("乙县", 10)})
        self.assertEqual(self.timeline("new"), [first, ("乙县", 55, 55, 65)])
        self.assertEqual(self.timeline(), [first, ("甲县", 55, 75, 85)])
        self.assertEqual(self.db.meta("r"), parent)

    def test_cannot_backdate_work_into_an_elapsed_idle_window(self):
        self.db.step("r", 20, {})
        meta = self.db.meta("r")
        with self.assertRaises(ValueError):
            self.db.step("r", 10, {"05": dispatch("甲县", 2)})
        self.assertEqual(self.db.meta("r"), meta)
        self.assertEqual(self.timeline(), [])


if __name__ == "__main__":
    unittest.main()
