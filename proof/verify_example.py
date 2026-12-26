"""Rebuild the synthetic nine-event handover in a new, disposable database."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import closing

from ledger import Ledger, require, view

EXPECTED = (9, "5b1c8c70e2ace0b7ad394cffcef46b5ea536783b89948ab49fd97ddbb1c6d3df")


def verify():
    raw = Path(__file__).with_name("example.jsonl").read_text(encoding="utf-8")
    with TemporaryDirectory() as temp:
        path = Path(temp)/"recovered.db"
        with closing(Ledger(path)) as db:
            db.create("copy")
            for line, row in enumerate(raw.splitlines(), 1):
                e = json.loads(row)
                require(line == e["seq"], f"gap at event {line}")
                seq = db.record("copy", e["op"], e["minute"], e["kind"], **e["data"])
                require(seq == line and db.meta("copy")[1] == e["chain"], f"mismatch at event {line}")
        with closing(Ledger(path)) as db:
            require(db.meta("copy") == EXPECTED, "unrecognized fixture version or truncated log")
            end = db.replay("copy")
            require("取水点" not in str(view(end, "zhou")), "personal note was transferred")
            require("周四" not in str(view(db.replay("copy", 8), "zhou")), "read before opening")
            require("周四" in str(view(end, "zhou")), "missing delivery")
            return db.meta("copy")


if __name__ == "__main__":
    print("Offline fixture verified:", verify())
