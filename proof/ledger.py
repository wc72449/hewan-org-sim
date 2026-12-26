"""Offline architecture probe. Synthetic records only. No model or network client."""
from contextlib import closing
import hashlib
import json
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory

PEOPLE = {"lin": "林青 · 原任", "zhou": "周宁 · 接任", "chen": "陈远 · 监测中心"}
POST = "乙县分局负责人"
VERSION = "handover-v1"
ZERO = "0" * 64


def wire(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(x):
    return hashlib.sha256(wire(x).encode("utf-8")).hexdigest()


def initial():
    return {"holder": None, "sent": {}, "delivered": [], "read": {p: [] for p in PEOPLE},
            "appointments": [], "grants": {}, "committed": [], "work": {}, "requests": {}}


def can_open(state, person, mid):
    return mid in state["delivered"] and state["sent"][mid]["to"] in (
        person, "post" if state["holder"] == person else None)


def view(state, person):
    """Only this result is eligible for the individual's next input in the probe."""
    if person not in PEOPLE:
        raise ValueError("unknown person")
    opened = state["read"][person]
    messages = state["sent"]
    return {
        "post": POST if state["holder"] == person else None,
        "powers": (["签发本岗内部派工单"] if state["holder"] == person else []) +
                  [g for g, owner in state["grants"].items() if owner == person],
        "inbox": [messages[m]["subject"] for m in state["delivered"]
                  if m not in opened and can_open(state, person, m)],
        "seen": [messages[m]["body"] for m in opened],
        "outbox": [v["body"] for v in messages.values() if v["sender"] == person],
    }


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def apply(s, kind, d):
    """Deterministic reducer on a fresh private state. This fixture has one transferable post."""
    if kind == "appoint":
        require(d["person"] in PEOPLE and s["holder"] == d["previous"], "appointment mismatch")
        s["holder"] = d["person"]
        s["appointments"].append(d.copy())
    elif kind == "personal_grant":
        require(d["person"] in PEOPLE and d["power"] not in s["grants"], "invalid grant")
        s["grants"][d["power"]] = d["person"]
    elif kind == "send":
        require(d["sender"] in PEOPLE and d["to"] in (*PEOPLE, "post"), "bad address")
        require(d["id"] not in s["sent"], "duplicate mail")
        s["sent"][d["id"]] = d.copy()
    elif kind == "deliver":
        require(d["id"] in s["sent"] and d["id"] not in s["delivered"], "bad delivery")
        s["delivered"].append(d["id"])
    elif kind == "open":
        p, m = d["person"], d["id"]
        require(p in PEOPLE and can_open(s, p, m), "access denied")
        require(m not in s["read"][p], "already read")
        s["read"][p].append(m)
    elif kind == "promise":
        s["committed"].append(d.copy())
    elif kind == "attend":
        slot = d["slot"]
        require(slot not in s["work"], "one team cannot attend two sites in this slot")
        s["work"][slot] = d["site"]
    elif kind == "prepare":
        require(d["id"] not in s["requests"], "duplicate request")
        require(view(s, d["person"]) == d["input"], "incorrect personal input")
        s["requests"][d["id"]] = {"input": d["input"], "person": d["person"], "reply": None}
    elif kind == "receipt":
        req = s["requests"][d["id"]]
        require(req["reply"] is None and isinstance(d["reply"], str), "duplicate or bad receipt")
        req["reply"] = d["reply"]
    else:
        raise ValueError("unknown event " + kind)


class Ledger:
    # Subclasses supply a separately versioned world without changing handover-v1.
    version = VERSION
    new_state = staticmethod(initial)

    @staticmethod
    def reduce_event(state, minute, kind, data):
        apply(state, kind, data)

    @staticmethod
    def check_fork(state):
        require(all(x["reply"] is not None for x in state["requests"].values()),
                "cannot branch during pending inference")

    def __init__(self, file):
        self.db = sqlite3.connect(file)
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS runs(
          id TEXT PRIMARY KEY,version TEXT NOT NULL,parent TEXT REFERENCES runs(id),
          fork_seq INTEGER NOT NULL,tail INTEGER NOT NULL,head TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS events(
          run TEXT REFERENCES runs(id),seq INTEGER,op TEXT NOT NULL,
          minute INTEGER NOT NULL,kind TEXT NOT NULL,payload TEXT NOT NULL,chain TEXT NOT NULL,
          PRIMARY KEY(run,seq),UNIQUE(run,op));
        """)

    def close(self):
        self.db.close()

    def create(self, run):
        with self.db:
            self.db.execute("INSERT INTO runs VALUES (?,?,NULL,0,0,?)", (run, self.version, ZERO))

    def meta(self, run):
        result = self.db.execute("SELECT version,tail,head FROM runs WHERE id=?", (run,)).fetchone()
        require(result and result[0] == self.version, "missing or incompatible run")
        return result[1:]

    def _restore(self, run, upto=None):
        tail, head = self.meta(run)
        end = tail if upto is None else upto
        require(0 <= end <= tail, "invalid cursor")
        state, chain, previous, count = self.new_state(), ZERO, -1, 0
        rows = self.db.execute("SELECT seq,op,minute,kind,payload,chain FROM events "
                               "WHERE run=? AND seq<=? ORDER BY seq", (run, end))
        for seq, op, minute, kind, payload, saved in rows:
            count += 1
            require(seq == count and minute >= previous, "event gap/order at " + str(count))
            data = json.loads(payload)
            self.reduce_event(state, minute, kind, data)
            chain = digest([chain, seq, op, minute, kind, data, state])
            require(chain == saved, "event mismatch at " + str(seq))
            previous = minute
        require(count == end and (end != tail or chain == head), "incomplete event log")
        return state, chain, previous

    def replay(self, run, upto=None):
        with self.db:
            self.db.execute("BEGIN")
            return self._restore(run, upto)[0]

    def fork(self, parent, upto, child):
        # Copy the verified small prefix, including in-flight mail. Never copy a future reply.
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            state, head, _ = self._restore(parent, upto)
            self.check_fork(state)
            self.db.execute("INSERT INTO runs VALUES (?,?,?,?,?,?)",
                            (child, self.version, parent, upto, upto, head))
            self.db.execute("INSERT INTO events SELECT ?,seq,op,minute,kind,payload,chain "
                            "FROM events WHERE run=? AND seq<=?", (child, parent, upto))

    def record(self, run, op, minute, kind, **data):
        require(type(minute) is int and minute >= 0 and op, "invalid event")
        payload = wire(data)
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            tail, _ = self.meta(run)
            s, chain, previous = self._restore(run)
            existing = self.db.execute("SELECT seq,minute,kind,payload FROM events WHERE run=? AND op=?",
                                       (run, op)).fetchone()
            if existing:
                require(existing[1:] == (minute, kind, payload), "retry input differs")
                return existing[0]
            require(minute >= previous, "time reversal")
            self.reduce_event(s, minute, kind, data)
            seq = tail + 1
            chain = digest([chain, seq, op, minute, kind, data, s])
            self.db.execute("INSERT INTO events VALUES (?,?,?,?,?,?,?)",
                            (run, seq, op, minute, kind, payload, chain))
            self.db.execute("UPDATE runs SET tail=?,head=? WHERE id=?", (seq, chain, run))
            return seq


def demo(ledger):
    """Fictional data for timeline review. Times are minutes after 09:00."""
    ledger.create("main")
    frames = []

    def event(t, title, kind, **d):
        seq = ledger.record("main", "op"+str(len(frames)+1), t, kind, **d)
        state = ledger.replay("main", seq)
        frames.append({"seq": seq, "time": "%02d:%02d" % (9+t//60, t%60), "title": title,
                       "people": {p: view(state, p) for p in PEOPLE},
                       "check": ledger.meta("main")[1]})

    event(0, "林青任乙县分局负责人", "appoint", person="lin", previous=None)
    event(1, "林青以个人身份获得专项查阅权", "personal_grant", person="lin", power="查阅专题底稿")
    event(5, "陈远给林青个人发信", "send", id="a", sender="chen", to="lin",
          subject="现场便笺", body="河湾东侧还有一处季节性取水点，位置待核。")
    event(6, "便笺到达林青私人信箱", "deliver", id="a")
    event(8, "林青打开便笺", "open", person="lin", id="a")
    event(12, "陈远向岗位信箱发函", "send", id="b", sender="chen", to="post",
          subject="中心值班函", body="周四下午有一组人员可外出，尚未确认预约。")
    event(15, "周宁接任，林青离岗", "appoint", person="zhou", previous="lin")
    event(17, "公函抵达岗位信箱", "deliver", id="b")
    event(22, "周宁打开公函", "open", person="zhou", id="b")
    return frames


if __name__ == "__main__":
    with TemporaryDirectory() as temp, closing(Ledger(Path(temp)/"sample.db")) as db:
        frames = demo(db)
        print(wire({"events": len(frames), "head": db.meta("main")[1],
                    "after_handover": frames[-1]["people"]}))
