"""Synthetic unit inputs for the location, occupancy and receipt primitives."""

from copy import deepcopy
import json
import unittest

from city import resources


def fixture():
    def team(*assets):
        return {"name": "测试资源", "kind": "检查", "base": "O", "operators": ["p", "q"],
                "sites": ["A", "B", "O"], "slots": [[10, 90], [100, 160]],
                "duration": 20, "lag": 50, "assets": list(assets)}
    return {
        "places": {key: {"name": key} for key in ("O", "J", "A", "B")},
        "roads": [["O", "A", 80], ["J", "O", 5], ["J", "A", 5], ["J", "B", 15]],
        "people": {"p": {}, "q": {}, "v": {}},
        "resources": {
            "r": team("vehicle", "gauge"),
            "s": team("vehicle", "staff"),
            "t": team("staff", "sensor"),
            "u": team(),
        },
    }


def action(resource="r", site="A", actor="p", start=10, **extra):
    return dict(resource=resource, site=site, actor=actor, start=start, **extra)


class ScheduleTests(unittest.TestCase):
    def setUp(self):
        self.c = fixture()
        resources.validate(self.c)
        self.jobs = []

    def resolve(self, *items, now=10):
        return resources.resolve(self.c, self.jobs, now, list(items))

    def test_shortest_route_in_both_directions_and_same_location(self):
        for a, b, time in (("O", "A", 10), ("A", "O", 10), ("B", "A", 20), ("O", "O", 0)):
            self.assertEqual(resources.distance(self.c, a, b), time)
        with self.assertRaises(ValueError):
            resources.distance(self.c, "O", "missing")

    def test_configuration_rejects_partial_road_network_and_bad_references(self):
        for field, value in (("base", "Z"), ("operators", ["other"]), ("duration", 0),
                             ("lag", -1), ("slots", [[1, 1]]), ("assets", [" ", "g"]),
                             ("sites", ["missing"]), ("slots", [[False, 2]])):
            with self.subTest(field=field):
                cfg = fixture()
                cfg["resources"]["r"][field] = value
                with self.assertRaises(ValueError):
                    resources.validate(cfg)
        for roads in (self.c["roads"][:-1], [["A", "O", 0]], [["O", "B", True]],
                      [["J", "other", 5]], [["J"]]):
            with self.assertRaises(ValueError):
                resources.validate(dict(self.c, roads=roads))

    def test_single_site_works_without_roads(self):
        c = dict(self.c, places={"O": {}}, roads=[], resources={})
        resources.validate(c)
        self.assertEqual(resources.distance(c, "O", "O"), 0)
        self.assertEqual(resources.resolve(c, [], 0, []), [])

    def test_travel_occupies_equipment_but_processing_delay_does_not(self):
        self.resolve(action())
        j = self.jobs[0]
        self.assertEqual([j[k] for k in ("start", "arrive", "leave", "return", "finish")],
                         [10, 20, 40, 50, 100])
        for t in (10, 19, 20, 40, 49):
            self.resolve(action("s", "O", "q", t), now=t)
        self.assertEqual(len(self.jobs), 1)
        self.resolve(action("s", "A", "q", 50), now=50)
        self.assertEqual(self.jobs[-1]["return"], 90)
        self.assertFalse(any(j["done"] for j in self.jobs))

    def test_no_spanning_unavailable_gap_backdating_or_start_at_slot_end(self):
        statuses = self.resolve(action(start=9), action(start=51), action(start=90),
                                action(site="B", start=101), action(site="B", start=100))
        self.assertEqual([s.startswith("已排期") for s in statuses],
                         [False, False, False, False, True])
        self.assertEqual([j["return"] for j in self.jobs], [160])
        self.c["resources"]["t"]["slots"] = []
        self.resolve(action("t"))
        self.assertEqual(len(self.jobs), 1)

    def test_conflicting_batch_has_no_winner_by_order(self):
        actions = [action("r"), action("s", actor="q"), action("t"), action("u")]
        for items in (actions, actions[::-1]):
            self.jobs = []
            statuses = self.resolve(*items)
            self.assertEqual([j["resource"] for j in self.jobs], ["u"])
            self.assertEqual([a["resource"] for a, s in zip(items, statuses) if "冲突" in s],
                             [a["resource"] for a in items if a["resource"] != "u"])

    def test_same_resource_exclusive_without_named_assets(self):
        self.resolve(action("u"), action("u", actor="q"))
        self.assertFalse(self.jobs)

    def test_impossible_requests_do_not_block_others_or_disclose_reserved_work(self):
        self.resolve(action("r", note="private"))
        statuses = self.resolve(action("s", "B", "q"), action("s", "B", "v"), action("t"))
        self.assertEqual([j["resource"] for j in self.jobs], ["r", "t"])
        for secret in ("private", "vehicle", "A", "p"):
            self.assertNotIn(secret, statuses[0])
        self.assertEqual(statuses[1], self.resolve(action("unknown"))[0])

    def test_invalid_action_fails_locally(self):
        invalid = [None, "", " ", {}, [], action(site=[]), action(start=True), action(note=42),
                   action(start="10"), action(start=10.5), action(resource=" "), action(actor={}),
                   action(site="J"), action(done=True), action(finish=5)]
        statuses = self.resolve(*invalid, action())
        self.assertEqual(len(statuses), len(invalid)+1)
        self.assertTrue(all(isinstance(s, str) and s for s in statuses))
        self.assertEqual(len(self.jobs), 1)
        self.assertEqual(self.jobs[0]["note"], "")

    def test_due_only_once_after_json_round_trip_and_clock_jump(self):
        self.c["resources"]["t"]["lag"] = 0
        request = action("t", "O", start=50, note="原文")
        before = deepcopy(request)
        self.resolve(action("r", start=100), action("r"), request)
        self.assertEqual(request, before)
        request["note"] = "changed"
        jobs = json.loads(json.dumps(self.jobs))
        self.assertEqual(resources.due(self.c, jobs, 69), [])
        ready = resources.due(self.c, jobs, 70)
        self.assertEqual([j["note"] for j in ready], ["原文"])
        self.assertEqual(resources.due(self.c, jobs, 70), [])
        self.assertEqual([j["finish"] for j in resources.due(self.c, jobs, 200)], [100, 190])
        self.assertTrue(all(j["done"] for j in jobs))
        self.assertEqual(resources.due(self.c, jobs, 201), [])


if __name__ == "__main__":
    unittest.main()
