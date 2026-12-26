"""Deterministic round-trip scheduling. All times are local simulation minutes.

The half-open occupancy interval [start, return) includes travel both ways and
on-site work. Processing after return is a delay, not a second asset claim.
The caller binds the actor and passes all requests for one instant together.
"""

from heapq import heappop, heappush


def _require(ok, message):
    if not ok:
        raise ValueError(message)


def _id(value):
    return isinstance(value, str) and value and value == value.strip()


def _minute(value):
    return type(value) is int and value >= 0


def _graph(c):
    places = c.get("places")
    roads = c.get("roads")
    _require(isinstance(places, dict) and places and all(_id(k) for k in places),
             "地点表无效")
    _require(isinstance(roads, list), "缺少路网")
    graph = {p: [] for p in places}
    for road in roads:
        _require(isinstance(road, list) and len(road) == 3, "道路条目格式有误")
        a, b, minutes = road
        _require(_id(a) and _id(b) and a in graph and b in graph and a != b
                 and _minute(minutes) and minutes > 0, "道路端点或耗时无效")
        graph[a].append((b, minutes))
        graph[b].append((a, minutes))
    return graph


def _travel_times(graph, src):
    _require(_id(src) and src in graph, "起点不存在")
    times = {src: 0}
    queue = [(0, src)]
    while queue:
        total, here = heappop(queue)
        if total != times[here]:
            continue
        for there, weight in graph[here]:
            candidate = total + weight
            if there not in times or candidate < times[there]:
                times[there] = candidate
                heappush(queue, (candidate, there))
    return times


def distance(c, src, dst):
    """Return minimum one-way travel minutes on the configured undirected roads."""
    times = _travel_times(_graph(c), src)
    _require(_id(dst) and dst in times, "目的地不存在或不可达")
    return times[dst]


def validate(c):
    """Validate the configuration once, before admitting any work."""
    _require(isinstance(c, dict), "场景格式有误")
    graph = _graph(c)
    _require(len(_travel_times(graph, next(iter(graph)))) == len(graph), "路网不连通")
    people, resources = c.get("people"), c.get("resources")
    _require(isinstance(people, dict) and isinstance(resources, dict), "缺少人员表或资源表")
    for rid, r in resources.items():
        _require(_id(rid) and isinstance(r, dict) and _id(r.get("name"))
                 and _id(r.get("kind")), "资源标识、名称或类型无效")
        _require(_id(r.get("base")) and r["base"] in graph, f"{rid} 基地不存在")
        for key, pool in (("operators", people), ("sites", graph), ("assets", None)):
            ids = r.get(key)
            _require(isinstance(ids, list) and all(_id(k) for k in ids)
                     and len(set(ids)) == len(ids)
                     and (pool is None or all(k in pool for k in ids)),
                     f"{rid} 的 {key} 无效")
        _require(_minute(r.get("duration")) and r["duration"] > 0
                 and _minute(r.get("lag")), f"{rid} 的作业或出件时间无效")
        _require(isinstance(r.get("slots"), list), f"{rid} 缺少排期")
        for slot in r["slots"]:
            _require(isinstance(slot, list) and len(slot) == 2
                     and all(_minute(t) for t in slot) and slot[0] < slot[1],
                     f"{rid} 的工作时段无效")


def _conflict(c, a, b):
    if a["return"] <= b["start"] or b["return"] <= a["start"]:
        return False
    x, y = a["resource"], b["resource"]
    if x == y:
        return True
    # Identical equipment, staff or vehicle IDs stay exclusive across teams.
    resources = c["resources"]
    return not {x, *resources[x]["assets"]}.isdisjoint({y, *resources[y]["assets"]})


def _propose(c, jobs, now, action, graph, routes):
    if (not isinstance(action, dict)
            or not action.keys() <= {"actor", "resource", "site", "start", "note"}
            or not all(_id(action.get(k)) for k in ("actor", "resource", "site"))
            or not isinstance(action.get("note", ""), str)
            or not _minute(action.get("start"))):
        return None, "未排期，请核对资源、地点、出发时间和说明。"
    r = c["resources"].get(action["resource"])
    if r is None or action["actor"] not in r["operators"]:
        return None, "当前没有可用的调度入口。"
    if action["site"] not in r["sites"]:
        return None, "该资源无法到此地点作业。"
    start = action["start"]
    if start < now:
        return None, "已过拟出发时刻，不能补排。"
    base = r["base"]
    if base not in routes:
        routes[base] = _travel_times(graph, base)
    travel = routes[base][action["site"]]
    arrive = start + travel
    leave = arrive + r["duration"]
    back = leave + travel
    if not any(a <= start and back <= b for a, b in r["slots"]):
        return None, "往返和作业未能落在同一可用时段。"
    job = {**action, "note": action.get("note", ""), "arrive": arrive, "leave": leave,
           "return": back, "finish": back + r["lag"], "done": False}
    if any(_conflict(c, job, old) for old in jobs):
        return None, "所需资源已被占用，请另选时段。"
    return job, "已排期，返程后按出件时刻登记回执。"


def resolve(c, jobs, now, attempts):
    """Append uncontested jobs and return a private result per attempt, in order.

    Invalid or already blocked attempts do not contend. No task, authority or
    actor gets priority from arrival order within a batch. A conflict is local
    to the contested intervals, leaving unrelated requests unaffected.
    """
    _require(_minute(now), "模拟时间无效")
    graph, routes = _graph(c), {}
    results, eligible = [], []
    for index, action in enumerate(attempts):
        job, result = _propose(c, jobs, now, action, graph, routes)
        results.append(result)
        if job is not None:
            eligible.append((index, job))
    contested = set()
    for i, (index, job) in enumerate(eligible):
        for other, candidate in eligible[:i]:
            if _conflict(c, job, candidate):
                contested.update((index, other))
    for index, job in eligible:
        if index in contested:
            results[index] = "同时申请的资源存在冲突，未占用，请协调后重排。"
        else:
            jobs.append(job)
    return results


def due(c, jobs, now):
    """Return newly issued work receipts once, even when several ticks elapsed.

    Job times were fixed on admission. This does not attest to a measurement,
    approval, review, notification to another person, or to task completion.
    """
    _require(_minute(now), "模拟时间无效")
    ready = sorted((j for j in jobs if not j["done"] and j["finish"] <= now),
                   key=lambda j: (j["finish"], j["resource"], j["start"]))
    for job in ready:
        job["done"] = True
    return ready
