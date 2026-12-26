"""A small deterministic environment. Actions arrive in host-bound time windows."""
from copy import deepcopy
from proof.ledger import Ledger, require, wire
from mechanics import channels


def scene():
    """Fictional test data. 09 is an extra file custodian, not an automatic service."""
    return {
        "people": ["02", "03", "04", "05", "09"],
        "delivery_minutes": 2,
        "archive": {"id": "sign@1", "body": "签到簿上有29个不同的到场签名。",
                    "medium": "paper", "keeper": "09", "issuer": "02",
                    "eligible": ["03", "09"], "accounts": ["09"]},
        "team": {"id": "T1", "operators": ["05"], "sites": ["甲县", "乙县"],
                 "origin": "甲县", "travel": 20},
    }


def inspection_scene():
    """A fictional rule. The inspectors and deciding role must act separately."""
    cfg=scene()
    cfg["archive"].update(medium="portal", accounts=["03","04","09"])
    cfg["discipline"]={"inspectors":["09"],"authority":"02",
                       "rule":"电子签到簿仅供获授权者查阅。经核实的越权查阅可予书面警告。"}
    return cfg


def validate(c):
    archive, team = c["archive"], c["team"]
    people = c["people"]
    require(people and all(isinstance(p, str) and p for p in people)
            and len(set(people)) == len(people), "invalid people")
    require(archive["medium"] in ("paper", "portal")
            and archive["keeper"] in people and archive["issuer"] in people
            and isinstance(archive["body"], str) and archive["id"], "invalid archive")
    for group in (archive["eligible"], archive["accounts"], team["operators"]):
        require(isinstance(group, list) and set(group) <= set(people)
                and len(set(group)) == len(group), "invalid members")
    require(len(set(team["sites"])) == 2 and team["origin"] in team["sites"]
            and team["id"], "expected two sites and one team")
    for delay in (c["delivery_minutes"], team["travel"]):
        require(type(delay) is int and delay > 0, "invalid delay")


def visible(s, p):
    """Host projection. A returned record says only what was shown, not what was believed."""
    require(p in s["receipts"], "unknown person")
    inbox = [{"id": mid, "from": m["sender"], "at": m["at"],
              **({"channel":m["channel"]} if "channel" in m else {})}
             for mid, m in s["mail"].items() if m["to"] == p and m["at"] <= s["now"]]
    projection = {"minute":s["now"], "inbox":inbox, "receipts":deepcopy(s["receipts"][p])}
    policy = s["scenario"].get("discipline")
    if policy and policy.get("rule"):
        projection["rule"] = policy["rule"]
    return projection


def receipt(s, p, status, **values):
    s["receipts"][p].append({"at": s["now"], "status": status, **values})


def attempt(s, p, a, starts, changes):
    cfg, now = s["scenario"], s["now"]
    doc, team = cfg["archive"], cfg["team"]
    require(isinstance(a, dict) and isinstance(a.get("kind"), str), "malformed action")
    kind = a["kind"]
    # Identity and time are bound by the host, never by a field in the action.
    if kind == "send":
        allowed = {"kind","to","text","copy"}
        require(a.keys() <= allowed and isinstance(a.get("text"), str)
                and type(a.get("copy", False)) is bool, "malformed mail")
        if a.get("to") not in cfg["people"]:
            return receipt(s, p, "bad_address")
        if a.get("copy") and not any(r.get("document") == doc["id"] for r in s["receipts"][p]):
            return receipt(s, p, "no_copy")
        mid = f"{now}/{p}"
        m = {"to": a["to"], "sender": p, "at": now + cfg["delivery_minutes"], "text": a["text"]}
        if a.get("copy"):
            m.update(document=doc["id"], body=doc["body"])
        s["mail"][mid] = m
        return receipt(s, p, "sent", id=mid, to=m["to"], text=m["text"], copy=bool(a.get("copy")))
    if kind == "read":
        require(set(a) == {"kind", "id"} and isinstance(a["id"], str), "malformed read")
        m = s["mail"].get(a["id"])
        if not m or m["to"] != p or m["at"] > now:
            return receipt(s, p, "unavailable")
        payload = {k: m[k] for k in ("text","body","document","sender") if k in m}
        return receipt(s, p, "displayed", id=a["id"], **payload)
    if kind == "open":
        require(set(a) == {"kind"}, "malformed open")
        possible = p == doc["keeper"] if doc["medium"] == "paper" else p in s["accounts"]
        s["audit"].append({"at":now, "person":p, "eligible":p in s["eligible"],
                           "source":doc["id"], "opened":possible})
        if not possible:
            return receipt(s, p, "unavailable")
        return receipt(s, p, "displayed", document=doc["id"], body=doc["body"])
    if kind in ("authorize", "account"):
        require(set(a) == {"kind","target","enable"} and type(a["enable"]) is bool,
                "malformed change")
        controller = doc["issuer"] if kind == "authorize" else doc["keeper"]
        if p != controller or a["target"] not in cfg["people"]:
            return receipt(s, p, "no_effect")
        changes.append((p, a))
        return
    if kind == "start":
        require(set(a) == {"kind","site","duration"} and type(a["duration"]) is int
                and a["duration"] > 0, "malformed work")
        if p not in team["operators"] or a["site"] not in team["sites"]:
            return receipt(s, p, "no_control")
        starts.append((p, a))
        return
    if kind == "wait":
        return receipt(s, p, "wait")
    # Retain unsupported proposals intact without inventing a consequence.
    s["pending"].append({"at":now, "person":p, "action":deepcopy(a)})
    receipt(s, p, "unresolved")


def resolve(s, starts, changes):
    now = s["now"]
    # Same-window access checks always read the preceding permission state.
    for p,a in changes:
        members = s["eligible" if a["kind"] == "authorize" else "accounts"]
        target = a["target"]
        if a["enable"] and target not in members:
            members.append(target)
        elif not a["enable"] and target in members:
            members.remove(target)
        receipt(s, p, "updated", target=target, kind=a["kind"], enable=a["enable"])
    if not starts:
        return
    last = s["jobs"][-1] if s["jobs"] else None
    if last and now < last["end"]:
        for p,_ in starts:
            receipt(s, p, "busy")
    elif len(starts) > 1:
        # No priority rule in this fixture. Nobody wins because an API answered faster.
        for p,a in starts:
            s["pending"].append({"at":now, "person":p, "action":deepcopy(a)})
            receipt(s, p, "conflict")
    else:
        p,a = starts[0]
        team = s["scenario"]["team"]
        origin = last["site"] if last else team["origin"]
        arrival = now + (team["travel"] if origin != a["site"] else 0)
        job = {"team":team["id"], "operator":p, "site":a["site"], "start":now,
               "arrive":arrival, "end":arrival + a["duration"]}
        s["jobs"].append(job)
        receipt(s, p, "started", interval=job)


class WorldV1(Ledger):
    version = "hewan-operations-v1"

    @staticmethod
    def new_state():
        return {}

    @staticmethod
    def check_fork(state):
        require(bool(state), "cannot branch before setup")

    @staticmethod
    def reduce_event(s, minute, kind, data):
        if kind == "setup":
            require(not s and minute == 0, "duplicate setup")
            cfg = deepcopy(data["config"])
            validate(cfg)
            s.update(scenario=cfg, now=0, jobs=[], mail={}, audit=[], pending=[],
                     eligible=list(cfg["archive"]["eligible"]), accounts=list(cfg["archive"]["accounts"]),
                     receipts={p:[] for p in cfg["people"]})
            return
        require(s and kind == "window" and minute > s["now"], "invalid window")
        acts = data["actions"]
        require(isinstance(acts, dict) and set(acts) <= set(s["receipts"]), "bad actors")
        s["now"] = minute
        starts, changes = [], []
        for p in sorted(acts):
            attempt(s, p, acts[p], starts, changes)
        resolve(s, starts, changes)

    def start(self, run, config):
        validate(config)
        wire(config)
        self.create(run)
        return self.record(run, "setup", 0, "setup", config=config)

    def step(self, run, minute, actions):
        return self.record(run, f"window/{minute}", minute, "window", actions=actions)


class World(WorldV1):
    """Versioned extension. The old reducer still reads hewan-operations-v1."""
    version = "hewan-operations-v2"

    def start(self, run, config):
        channels.validate(config)
        return super().start(run, config)

    @staticmethod
    def reduce_event(s, minute, kind, data):
        if kind == "setup":
            WorldV1.reduce_event(s, minute, kind, data)
            channels.validate(s["scenario"])
            s.update(queue={}, findings={}, decisions={}, observations={}, requests={})
            return
        require(s and kind == "window" and minute > s["now"], "invalid window")
        acts = data["actions"]
        require(isinstance(acts, dict) and set(acts) <= set(s["receipts"]), "bad actors")
        s["now"] = minute
        starts, changes = [], []
        for p in sorted(acts):
            separate = channels.process(s, p, acts[p], receipt)
            if separate is not None:
                attempt(s, p, separate, starts, changes)
        resolve(s, starts, changes)
