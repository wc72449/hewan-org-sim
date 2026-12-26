"""Version 2. Host-bound identities, per-item delivery and explicit discovery."""
from copy import deepcopy

from proof.ledger import require


def validate(c):
    require(all("/" not in p for p in c["people"]), "invalid person id")
    gap = c.get("dispatch_gap", 0)
    require(type(gap) is int and gap >= 0, "invalid dispatch delay")
    policy = c.get("discipline")
    if policy is not None:
        require(policy["authority"] in c["people"] and
                set(policy["inspectors"]) <= set(c["people"]), "bad discipline roles")


def _prior(s, p, status):
    return [r for r in s["receipts"][p] if r["at"] < s["now"] and r["status"] == status]


def _queue(s, p, index, packet, emit):
    """An optional service time delays messages. It cannot discard them."""
    now = s["now"]
    mid = f"{now}/{p}" + (f"/{index}" if index else "")
    require(mid not in s["mail"], "duplicate envelope")
    depart = max(now, s["queue"].get(p, now))
    s["queue"][p] = depart + s["scenario"].get("dispatch_gap", 0)
    letter = dict(packet, sender=p, depart=depart,
                  at=depart + s["scenario"]["delivery_minutes"])
    s["mail"][mid] = letter
    emit(s, p, "sent" if depart == now else "queued", id=mid, item=index,
         to=packet["to"], depart=depart, text=packet["text"],
         channel=packet["channel"], copy="document" in packet)
    return mid


def _send(s, p, a, index, shown, docs, emit):
    require(isinstance(a,dict) and a.get("kind") == "send" and
            set(a) <= {"kind","to","text","channel","copy","source","mode"}
            and isinstance(a.get("text"), str) and type(a.get("copy",False)) is bool,
            "malformed mail")
    channel = a.get("channel","未注明")
    require(isinstance(channel,str) and channel.strip(), "bad channel")
    if a.get("to") not in s["receipts"]:
        return emit(s,p,"bad_address",item=index)
    m = {"to":a["to"],"channel":channel,"text":a["text"]}
    mode = a.get("mode","new")
    require(mode in ("new","forward","retell"),"bad transmission mode")
    if mode == "new":
        require("source" not in a,"unexpected origin")
    else:
        source = a.get("source")
        if source not in shown:
            return emit(s,p,"unavailable",item=index)
        orig = s["mail"][source]
        m.update(source=source,mode=mode)
        if mode == "forward":
            # Only the already shown envelope travels. No internal references,
            # disciplinary powers or automatically recovered attachment.
            m["forwarded"] = {k:deepcopy(orig[k]) for k in ("sender","channel","text","depart")}
    if a.get("copy"):
        doc = s["scenario"]["archive"]
        if doc["id"] not in docs:
            return emit(s,p,"no_copy",item=index)
        m.update(document=doc["id"],body=doc["body"])
    _queue(s,p,index,m,emit)


def _read(s,p,mid,emit):
    message = s["mail"].get(mid)
    if not message or message["to"] != p or message["at"] > s["now"]:
        return emit(s,p,"unavailable")
    fields=("text","channel","body","document","sender","forwarded","case","evidence","notice")
    visible={k:deepcopy(message[k]) for k in fields if k in message}
    emit(s,p,"displayed",id=mid,**visible)


def _review(s,p,a,index,shown,emit):
    """Illustrative scenario rule about actual archive access, not all irregularities."""
    c, now = s["scenario"].get("discipline"),s["now"]
    deny = lambda: emit(s,p,"no_effect")
    if not c:
        return deny()
    if a["kind"] == "inspect":
        if p not in c["inspectors"]:
            return deny()
        # All past accesses in scope, including regular and unsuccessful ones.
        # No alarm, violation label, finding or future data.
        rows = {f"A/{r['at']}/{r['person']}":deepcopy(r)
                for r in s["audit"] if r["at"] < now}
        s["observations"].setdefault(p,{}).update(rows)
        return emit(s,p,"access_log",records=rows)
    if a["kind"] == "report":
        ref=a.get("evidence")
        entry=s["observations"].get(p,{}).get(ref)
        reason=a.get("reason")
        if not entry or not isinstance(reason,str) or not reason.strip():
            return deny()
        # A report is an allegation, including the possibility of a false one.
        case=f"C/{now}/{p}"
        claim=dict(observation=deepcopy(entry),reference=ref,witness=p,reason=reason,time=now)
        mid=_queue(s,p,index,dict(to=c["authority"],channel="核查报告",text=reason,
                                  case=case,evidence=deepcopy(claim)),emit)
        s["findings"][case]=dict(claim,delivery=mid)
        return
    ref,verdict = a.get("case"),a.get("verdict")
    if p != c["authority"] or verdict not in ("书面警告","不予处理"):
        return deny()
    report = s["findings"].get(ref)
    if not report or report["delivery"] not in shown:
        return deny()
    obs=report["observation"]
    if a.get("target") != obs["person"] or report["reference"] in s["decisions"]:
        return deny()
    if verdict == "书面警告" and (not obs["opened"] or obs["eligible"]):
        return deny()
    record=dict(time=now, authority=p, case=ref, target=obs["person"], verdict=verdict)
    s["decisions"][report["reference"]] = record
    emit(s,p,"decided",decision=deepcopy(record))
    if verdict == "书面警告":
        _queue(s,p,index,dict(to=obs["person"],channel="处理通知",
                               text=f"就第{obs['at']}分钟的档案查阅作出书面警告。",
                               notice=deepcopy(record)),emit)


def process(s,p,action,emit,presented=()):
    """A packet may contain any number of letters, opens and one other operation.
    New evidence becomes usable only in a later decision. Unknown acts stay open.
    """
    require(isinstance(action,dict),"malformed action")
    if action.get("kind")=="batch":
        require(set(action) <= {"kind","letters","read","operation","pages"},"malformed packet")
        letters, reads, op = action.get("letters",[]),action.get("read",[]),action.get("operation")
        require(isinstance(letters,list) and isinstance(reads,list),"malformed lists")
        if "pages" in action:
            # Stored by the host for review, never parsed as physical effects.
            s["requests"][f"{s['now']}/{p}"]=deepcopy(action["pages"])
    elif action.get("kind")=="send":
        letters,reads,op=[action],[],None
    else:
        letters,reads,op=[],[],action
    prior=_prior(s,p,"displayed")
    shown={r["id"] for r in prior if "id" in r} | set(presented)
    docs={r["document"] for r in prior if "document" in r}
    for i,letter in enumerate(letters):
        _send(s,p,letter,i,shown,docs,emit)
    for mid in reads:
        require(isinstance(mid,str),"invalid envelope id")
        _read(s,p,mid,emit)
    if op is None:
        return None
    require(isinstance(op,dict) and isinstance(op.get("kind"),str),"bad operation")
    kind=op["kind"]
    if kind=="read":
        require(set(op)=={"kind","id"} and isinstance(op["id"],str),"malformed read")
        _read(s,p,op["id"],emit)
    elif kind in ("inspect","report","decide"):
        _review(s,p,op,len(letters),shown,emit)
    elif kind in ("batch","send"):
        raise ValueError("use letters for outgoing mail")
    else:
        return op
