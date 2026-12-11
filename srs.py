#!/usr/bin/env python3
"""prep-srs: Theo's prep-lesson review deck (content cards C### and vocab cards V###).

The deck lives in cards.json. Lessons read only the cards that are due and record
results with `grade`; the script applies the Leitner rules and the dates, so nobody
reads or rewrites the whole deck by hand.

Commands (run from the repo root):
  python3 srs.py due [--date D] [--max 10] [--vmax 15]  today's review lists (the 'prep review' check-in)
  python3 srs.py sweep [--max 25]                       one-time sweep of cards untested since the Nov 2 move
  python3 srs.py backlog [--date D]                     every due card, one line each
  python3 srs.py show C032 V019 ...                     full card(s), with history
  python3 srs.py grade C032 ok|half|miss|easy [sure|unsure|-] [--missed 2,4] [--sweep] [--note ..] [--lesson N]
  python3 srs.py retry C032 ok|miss [--lesson N]        end-of-lesson retry of an item missed earlier today
  python3 srs.py split C032                             split a multi-part card into one-question cards
  python3 srs.py park C032 [--note ..] / unpark C032    take a card out of review for a mini-lesson / put it back
  python3 srs.py add --track L --q "one question" --key ".." --a "full answer" [--lesson N]
  python3 srs.py add-v --word onerous --meaning ".." --use ".." --confusable ".." --example ".." [--lesson N]
  python3 srs.py note C032 "text" · edit C032 --q ".." · stats

Rules (revised 2026-12-03 so answers he gets right count and the backlog can clear):
  One question per card. A multi-part card answered with some parts missed is graded
  `--missed 2,4`: it splits into one-question cards (C032.1, C032.2 ...); the parts he got
  right move up as correct answers, only the missed parts go to Box 1.
  Boxes 1-3. Intervals: Box 1 = the next day, Box 2 = +7 days, Box 3 = +21 (since 2026-12-11 the
  review runs any day, weekends too, so dates no longer roll to Monday). Correct (sure or unsure)
  -> up one box; correct in Box 3 -> retired.
  Half without --missed = "hard": still moves up one box but at half the wait (Box 2 +4,
  Box 3 +10); a half in Box 3 stays there (+10) and does not retire.
  Wrong -> Box 1. "easy" (Theo marks !) -> retired at once.
  Confident miss (wrong + sure) -> ⚠️ until answered correctly twice (a retry counts as one);
  a ⚠️ card moves up normally but cannot retire while flagged.
  Retry (end of the same lesson): correct -> Box 2 (+7 days); wrong -> stays in Box 1.
  Third miss (✘ or retry ✘) -> parked automatically: out of review, a mini-lesson cue.
  After the mini-lesson, write a fresh one-question card (add) and leave the old one parked.
  Sweep (--sweep, for cards untested since the Nov 2 move): correct cold after 6+ weeks -> retired;
  missed parts split off into Box 1. Box 2/3 waits get ±1/±3 days of spread.
  Word review: at least 5 words. If fewer than 5 V cards are due, `due` says how many NEW words
  to teach in the review itself (from the 04-vocab queue), added with add-v afterwards.
  Review list: at most 10 C items, most overdue first; Box 1 / ⚠️ take at most 4 slots
  (⚠️ first); at least 2 tracks. V list: most overdue first.
"""
import argparse
import datetime as dt
import json
import os
import re
import zlib
import sys

try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("Europe/Skopje")
except Exception:  # pragma: no cover
    TZ = None

HERE = os.path.dirname(os.path.abspath(__file__))
DECK = os.path.join(HERE, "cards.json")
INTERVAL = {2: 7, 3: 21}
HALF_INTERVAL = {2: 4, 3: 10}
MAX_BOX = 3
PARK_AFTER = 3  # misses (✘ or retry ✘) before a card is parked for a mini-lesson
V_FORMATS = ["cloze", "produce", "discriminate", "define + contrast"]


def today():
    now = dt.datetime.now(TZ) if TZ else dt.datetime.now()
    return now.date()


def parse_date(s):
    return dt.date.fromisoformat(s) if s else today()


def next_lesson_day(d):
    """Box 1: the next day (reviews run any day since 2026-12-11)."""
    return d + dt.timedelta(days=1)


FUZZ = {2: 1, 3: 3}  # ± days, so cards answered on the same day don't all come back on the same day


def due_date(box, d, half=False, cid=""):
    if box <= 1:
        return next_lesson_day(d)
    days = (HALF_INTERVAL if half else INTERVAL)[box]
    if cid:
        f = FUZZ[box]
        days += (zlib.crc32(f"{cid}{d.isoformat()}".encode()) % (2 * f + 1)) - f
    return d + dt.timedelta(days=days)


def split_parts(c):
    """Return (prefix, [(n, question, key)]) for a numbered multi-part card, else (None, [])."""
    q, keys = c.get("q", ""), [k.strip() for k in c.get("key", "").split("·")]
    pos, n, idx = [], 1, 0
    while True:
        m = re.search(r"(?:^|(?<=\s))%d\) " % n, q[idx:])
        if not m:
            break
        pos.append((n, idx + m.start(), idx + m.end()))
        idx += m.end()
        n += 1
    if len(pos) < 2 or len(pos) != len(keys):
        return None, []
    prefix = q[:pos[0][1]].strip()
    parts = []
    for i, (num, s0, s1) in enumerate(pos):
        stop = pos[i + 1][1] if i + 1 < len(pos) else len(q)
        k = re.sub(r"^%d\s+" % num, "", keys[i]).strip()
        parts.append((num, q[s1:stop].strip(), k))
    return prefix, parts


def misses(c):
    return sum(1 for e in c.get("log", []) if e["result"] in ("✘", "retry ✘"))


def load():
    with open(DECK, encoding="utf-8") as f:
        return json.load(f)


def save(deck, d):
    deck["meta"]["updated"] = d.isoformat()
    tmp = DECK + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(deck, f, ensure_ascii=False, indent=1)
        f.write("\n")
    os.replace(tmp, DECK)


def find(deck, cid):
    cid = cid.upper()
    for c in deck["cards"]:
        if c["id"] == cid:
            return c
    sys.exit(f"No card {cid}")


def is_v(c):
    return c["id"].startswith("V")


def conf_kind(conf):
    """Return 'sure', 'unsure' or None (not given / middling)."""
    if conf is None or conf in ("-", ""):
        return None
    c = str(conf).lower()
    if c in ("sure", "s", "yes"):
        return "sure"
    if c in ("unsure", "u", "no", "guess"):
        return "unsure"
    try:
        x = float(c)
    except ValueError:
        sys.exit(f"Confidence must be sure, unsure, 1-3 or -, not {conf!r}")
    if x >= 2.5:
        return "sure"
    if x <= 1:
        return "unsure"
    return None


def last_result(c):
    if c.get("log"):
        e = c["log"][-1]
        return f'{e["result"]} {e["date"][5:]}'
    return "—"


def tail(text, n=260):
    text = (text or "").strip()
    if len(text) <= n:
        return text
    cut = text[-n:]
    sp = cut.find(" ")
    return "…" + cut[sp + 1:] if sp != -1 else "…" + cut


def flag(c):
    return " ⚠️" if c.get("warn", 0) > 0 else ""


def head(c):
    return f'{c["id"]} · {c["track"]} · Box {c["box"]}{flag(c)} · due {c["next_due"]} · last {last_result(c)}'


def next_v_format(c):
    used = [e.get("format") for e in c.get("log", []) if e.get("format")]
    if not used:
        return V_FORMATS[0]
    last = used[-1]
    i = V_FORMATS.index(last) if last in V_FORMATS else -1
    return V_FORMATS[(i + 1) % len(V_FORMATS)]


def print_card(c, full=False):
    print(head(c))
    if is_v(c):
        print(f'  Word: {c["word"]}')
        print(f'  Meaning: {c["meaning"]}')
        if c.get("use"):
            print(f'  Use: {c["use"]}')
        if c.get("confusable"):
            print(f'  Confusable: {c["confusable"]}')
        if c.get("example"):
            print(f'  Example: {c["example"]}')
        if not full:
            print(f'  Suggested format: {next_v_format(c)}')
    else:
        print(f'  Q: {c["q"]}')
        if c.get("key"):
            print(f'  Key: {c["key"]}')
        print(f'  A: {c["a"]}')
    notes = c.get("history", "")
    if full:
        print(f'  Created: {c.get("created", "")}')
        if notes:
            print(f"  History: {notes}")
        for e in c.get("log", []):
            bits = [e["date"], f'#{e["lesson"]}' if e.get("lesson") else "", e["result"],
                    e.get("conf") or "", e.get("format") or "", e.get("note") or ""]
            print("  · " + " ".join(b for b in bits if b))
    else:
        recent = " | ".join(e["note"] for e in c.get("log", [])[-2:] if e.get("note"))
        if recent:
            print(f"  Recent: {tail(recent, 220)}")
        elif notes:
            print(f"  Note: {tail(notes)}")
    print()


def sweep_pending(c):
    """Cards made before the Nov 2 move to GitHub and never graded since: handled by `sweep`, not `due`."""
    return (not is_v(c) and not c.get("log") and not c.get("parent")
            and c.get("created", "9999")[:10] < "2026-11-03")


def due_cards(deck, d, v):
    return [c for c in deck["cards"]
            if c.get("status", "active") == "active" and is_v(c) == v
            and dt.date.fromisoformat(c["next_due"]) <= d]


def pick(cards, n, box1_first, mix_tracks, weak_cap=4):
    """Most-overdue first, so the backlog actually moves. Box 1 / ⚠️ cards get at most
    `weak_cap` slots (⚠️ first), unless there are not enough other cards to fill the list."""
    weak = sorted([c for c in cards if c["box"] == 1 or c.get("warn", 0) > 0],
                  key=lambda c: (0 if c.get("warn", 0) > 0 else 1, c["next_due"], c["id"]))
    rest = sorted([c for c in cards if c not in weak],
                  key=lambda c: (c["next_due"], c["box"], c["id"]))
    k = min(weak_cap, len(weak), n)  # a list shorter than weak_cap (e.g. --max 3) must not overflow
    chosen = weak[:k] + rest[:n - k]
    if len(chosen) < n:
        chosen += weak[k:k + n - len(chosen)]
    ordered = chosen + [c for c in weak[k:] + rest[n - k:] if c not in chosen]
    if mix_tracks and chosen and len({c["track"] for c in chosen}) < 2:
        other = next((c for c in ordered[len(chosen):] if c["track"] != chosen[0]["track"]), None)
        if other:
            chosen[-1] = other
    return chosen


def cmd_due(a):
    deck, d = load(), parse_date(a.date)
    cs, vs = due_cards(deck, d, False), due_cards(deck, d, True)
    sw = [c for c in cs if sweep_pending(c)]
    cs = [c for c in cs if not sweep_pending(c)]
    pc = pick(cs, a.max, box1_first=len(cs) > 10, mix_tracks=True)
    pv = pick(vs, a.vmax, box1_first=True, mix_tracks=False, weak_cap=a.vmax)
    print(f"== {d.isoformat()} · {len(cs)} C cards due, showing {len(pc)} · "
          f"{len(vs)} V cards due, showing {len(pv)} =="
          + (f" · {len(sw)} old cards wait for the sweep (srs.py sweep)" if sw else ""))
    print("Send ALL items as one numbered list. Theo replies once: '1 b · 2 40 · 3 n?' "
          "(sure by default, ? = unsure, ! = too easy). Grade all at once against Key; "
          "comment only on ½ and ✘ (one line from A). A multi-part card with some parts missed: "
          "`grade ID half --missed 2,4` (splits it; only the missed parts come back). Retry round: srs.py retry.\n")
    for c in pc:
        print_card(c)
    WORD_MIN = 5
    if len(pv) < WORD_MIN:
        print(f"** Word review: only {len(pv)} word(s) due. Top up with {WORD_MIN - len(pv)} NEW word(s) from the "
              "04-vocab queue/bank: teach each in the list (word · short meaning · one example), he writes his own "
              "sentence; then `add-v ... --lesson N` (Box 1, due the next day). **\n")
    if pv:
        print("-- Vocab slot --\n")
    for c in pv:
        print_card(c)
    rest = [c["id"] for c in cs if c not in pc] + [c["id"] for c in vs if c not in pv]
    if rest:
        print(f"Still due after today ({len(rest)}): {' '.join(rest)}")


def cmd_backlog(a):
    deck, d = load(), parse_date(a.date)
    for v in (False, True):
        cs = sorted(due_cards(deck, d, v), key=lambda c: (c["box"], c["next_due"], c["id"]))
        print(f'{"V" if v else "C"} cards due: {len(cs)}')
        for c in cs:
            label = c["word"] if v else c["q"][:70]
            print(f'  {c["id"]} B{c["box"]}{flag(c)} {c["next_due"]}  {label}')


def cmd_show(a):
    deck = load()
    for cid in a.ids:
        print_card(find(deck, cid), full=True)


RESULTS = {"ok": "✔", "✔": "✔", "correct": "✔", "half": "½", "½": "½",
           "miss": "✘", "✘": "✘", "wrong": "✘", "easy": "!", "!": "!"}


def log_entry(c, d, res, a, note=None):
    entry = {"date": d.isoformat(), "result": res}
    if getattr(a, "lesson", None):
        entry["lesson"] = a.lesson
    conf = getattr(a, "conf", None)
    if conf not in (None, "-"):
        entry["conf"] = str(conf)
    if getattr(a, "format", None):
        entry["format"] = a.format
    note = note or getattr(a, "note", None)
    if note:
        entry["note"] = note
    c.setdefault("log", []).append(entry)


def apply_result(c, res, kind, d, sweep=False):
    """Move one card by the rules; return a status message."""
    old_box, warn = c["box"], c.get("warn", 0)
    c["last_tested"] = d.isoformat()
    half_wait = False
    if res == "!":
        c["warn"] = 0
        c["status"], c["next_due"] = "retired", ""
        return f'{c["id"]}: ! → retired'
    if res == "✔":
        if sweep and warn == 0:
            c["status"], c["next_due"] = "retired", ""
            return f'{c["id"]}: ✔ (sweep, cold after 6+ weeks) → retired'
        elif c["box"] >= MAX_BOX and warn == 0:
            c["status"], c["next_due"] = "retired", ""
            return f'{c["id"]}: ✔ → retired'
        else:
            c["box"] = min(MAX_BOX, c["box"] + 1)
        if warn > 0:
            warn -= 1
    elif res == "½":
        half_wait = True
        if c["box"] < MAX_BOX:
            c["box"] += 1
    else:
        c["box"] = 1
        if kind == "sure":
            warn = 2
    c["warn"] = warn
    c["next_due"] = due_date(c["box"], d, half=half_wait, cid=c["id"]).isoformat()
    if res == "✘" and misses(c) >= PARK_AFTER:
        c["status"] = "parked"
        return (f'{c["id"]}: ✘ · PARKED after {misses(c)} misses → mini-lesson, then a fresh card')
    return f'{c["id"]}: {res} · Box {old_box} → {c["box"]}{flag(c)} · due {c["next_due"]}'


def do_split(deck, c, d, note=""):
    prefix, parts = split_parts(c)
    if not parts:
        sys.exit(f'{c["id"]} has no numbered parts matching its key; grade it whole or edit it first')
    kids = []
    for num, q, k in parts:
        kid = {"id": f'{c["id"]}.{num}', "track": c["track"], "box": c["box"], "warn": c.get("warn", 0),
               "q": (prefix + " " + q).strip() if prefix else q, "key": k, "a": c["a"],
               "created": f'{d.isoformat()} (split from {c["id"]})', "last_tested": c.get("last_tested", ""),
               "next_due": c["next_due"], "history": f'Part {num} of {c["id"]}. {note}'.strip(),
               "log": [], "status": "active", "parent": c["id"]}
        deck["cards"].append(kid)
        kids.append(kid)
    c["status"] = "split"
    c["next_due"] = ""
    c["history"] = (c.get("history", "") + f' {d.isoformat()}: split into {", ".join(k["id"] for k in kids)}.').strip()
    return kids


def cmd_grade(a):
    deck, d = load(), parse_date(a.date)
    c = find(deck, a.id)
    res = RESULTS.get(a.result.lower())
    if not res:
        sys.exit("Result must be ok, half, miss or easy")
    kind = conf_kind(a.conf)
    if a.missed and not is_v(c):
        missed = {int(x) for x in a.missed.replace(" ", "").split(",") if x}
        log_entry(c, d, res, a, note=(a.note or "") + f" [missed parts {sorted(missed)}; split]")
        kids = do_split(deck, c, d)
        for k in kids:
            n = int(k["id"].split(".")[1])
            r = "✘" if n in missed else "✔"
            log_entry(k, d, r, a, note=a.note if n in missed else None)
            # a part missed inside a half answer is a plain miss; ⚠️ only when the whole answer was a sure miss
            print(apply_result(k, r, kind if res == "✘" else None, d, sweep=a.sweep))
        save(deck, d)
        return
    log_entry(c, d, res, a)
    print(apply_result(c, res, kind, d, sweep=a.sweep))
    save(deck, d)


def cmd_retry(a):
    deck, d = load(), parse_date(a.date)
    c = find(deck, a.id)
    ok = a.result.lower() in ("ok", "✔", "correct")
    if not ok and a.result.lower() not in ("miss", "✘", "wrong", "half", "½"):
        sys.exit("Retry result must be ok or miss")
    warn = c.get("warn", 0)
    if ok:
        warn = max(0, warn - 1)
        c["box"] = 2
        res, note = "retry ✔", "retry correct"
    else:
        c["box"] = 1
        res, note = "retry ✘", "missed twice — mini-lesson cue"
    c["warn"] = warn
    c["next_due"] = due_date(c["box"], d, cid=c["id"]).isoformat()
    log_entry(c, d, res, a, note=note)
    if not ok and misses(c) >= PARK_AFTER:
        c["status"] = "parked"
        msg = f'{c["id"]}: retry ✘ · PARKED after {misses(c)} misses → mini-lesson, then a fresh card'
    else:
        msg = f'{c["id"]}: {res} · Box {c["box"]}{flag(c)} · due {c["next_due"]}'
    save(deck, d)
    print(msg)


def cmd_split(a):
    deck, d = load(), today()
    c = find(deck, a.id)
    kids = do_split(deck, c, d)
    save(deck, d)
    print(f'{c["id"]} → ' + ", ".join(f'{k["id"]} (Box {k["box"]}, due {k["next_due"]})' for k in kids))


def cmd_park(a, park=True):
    deck, d = load(), today()
    c = find(deck, a.id)
    if park:
        c["status"] = "parked"
        c["history"] = (c.get("history", "") + f' {d.isoformat()}: parked for a mini-lesson. {a.note or ""}').strip()
        print(f'{c["id"]}: parked (out of review)')
    else:
        c["status"], c["box"] = "active", 1
        c["next_due"] = next_lesson_day(d).isoformat()
        print(f'{c["id"]}: back in review, Box 1, due {c["next_due"]}')
    save(deck, d)


def cmd_sweep(a):
    deck, d = load(), parse_date(a.date)
    cs = sorted([c for c in due_cards(deck, d, False) if sweep_pending(c)],
                key=lambda c: c["id"])
    print(f"== Sweep: {len(cs)} cards untested since the Nov 2 move, showing {min(a.max, len(cs))} ==")
    print("One list, one reply. Grade with --sweep: all parts right -> `grade ID ok sure --sweep` (retired); "
          "! -> easy (retired); some parts missed -> `grade ID half sure --sweep --missed 2,3` (right parts "
          "retire, missed parts -> Box 1).\n")
    for c in cs[:a.max]:
        print_card(c)


def cmd_add(a, v=False):
    deck, d = load(), parse_date(a.date)
    key = "next_v" if v else "next_c"
    n = deck["meta"][key]
    cid = f'{"V" if v else "C"}{n:03d}'
    c = {"id": cid, "track": "V" if v else a.track.upper(), "box": 1, "warn": 0}
    if v:
        c.update(word=a.word, meaning=a.meaning, use=a.use or "",
                 confusable=a.confusable or "", example=a.example or "")
    else:
        if re.search(r"(?:^|\s)2\) ", a.q) and not a.multi:
            sys.exit("New C cards ask ONE question (since 2026-12-03). Split the idea into separate cards, or pass --multi.")
        c.update(q=a.q, a=a.a, key=a.key)
    c.update(created=d.isoformat() + (f" (Lesson #{a.lesson})" if a.lesson else ""),
             last_tested="", next_due=next_lesson_day(d).isoformat(),
             history=a.note or "", log=[], status="active")
    deck["cards"].append(c)
    deck["meta"][key] = n + 1
    save(deck, d)
    print(f'Added {cid} · due {c["next_due"]}')


def cmd_note(a):
    deck, d = load(), today()
    c = find(deck, a.id)
    c["history"] = (c.get("history", "").rstrip() + " " + f"{d.isoformat()}: {a.text}").strip()
    save(deck, d)
    print(f'Note added to {c["id"]}')


def cmd_edit(a):
    deck, d = load(), today()
    c = find(deck, a.id)
    for field in ("q", "a", "key", "word", "meaning", "use", "confusable", "example"):
        val = getattr(a, field, None)
        if val is not None:
            c[field] = val
    save(deck, d)
    print(f'Edited {c["id"]}')


def cmd_stats(a):
    deck, d = load(), parse_date(a.date)
    for v in (False, True):
        cs = [c for c in deck["cards"] if is_v(c) == v]
        act = [c for c in cs if c.get("status", "active") == "active"]
        boxes = {b: sum(1 for c in act if c["box"] == b) for b in range(1, MAX_BOX + 1)}
        due = due_cards(deck, d, v)
        over = [c for c in due if c["next_due"] < d.isoformat()]
        warn = [c["id"] for c in act if c.get("warn", 0) > 0]
        nxt = deck["meta"]["next_v" if v else "next_c"]
        parked = [c["id"] for c in cs if c.get("status") == "parked"]
        cs = [c for c in cs if c.get("status") != "split"]
        print(f'{"V" if v else "C"}: active {len(act)} · retired {sum(1 for c in cs if c.get("status") == "retired")} · '
              f'parked {parked or "none"} · '
              f'boxes {boxes} · due {len(due)} (overdue {len(over)}) · ⚠️ {warn or "none"} · '
              f'next free {"V" if v else "C"}{nxt:03d}')
    print(f'Deck updated: {deck["meta"].get("updated", "")}')


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("due"); x.add_argument("--date"); x.add_argument("--max", type=int, default=10)
    x.add_argument("--vmax", type=int, default=15); x.set_defaults(f=cmd_due)
    x = s.add_parser("backlog"); x.add_argument("--date"); x.set_defaults(f=cmd_backlog)
    x = s.add_parser("show"); x.add_argument("ids", nargs="+"); x.set_defaults(f=cmd_show)
    x = s.add_parser("grade"); x.add_argument("id"); x.add_argument("result")
    x.add_argument("conf", nargs="?"); x.add_argument("--note"); x.add_argument("--lesson", type=int)
    x.add_argument("--format"); x.add_argument("--date"); x.add_argument("--missed")
    x.add_argument("--sweep", action="store_true"); x.set_defaults(f=cmd_grade)
    x = s.add_parser("split"); x.add_argument("id"); x.set_defaults(f=cmd_split)
    x = s.add_parser("park"); x.add_argument("id"); x.add_argument("--note"); x.set_defaults(f=lambda a: cmd_park(a, True))
    x = s.add_parser("unpark"); x.add_argument("id"); x.set_defaults(f=lambda a: cmd_park(a, False))
    x = s.add_parser("sweep"); x.add_argument("--date"); x.add_argument("--max", type=int, default=25)
    x.set_defaults(f=cmd_sweep)
    x = s.add_parser("retry"); x.add_argument("id"); x.add_argument("result")
    x.add_argument("--lesson", type=int); x.add_argument("--date"); x.set_defaults(f=cmd_retry)
    x = s.add_parser("add"); x.add_argument("--track", required=True); x.add_argument("--q", required=True)
    x.add_argument("--a", required=True); x.add_argument("--key", required=True); x.add_argument("--note"); x.add_argument("--lesson", type=int)
    x.add_argument("--multi", action="store_true")
    x.add_argument("--date"); x.set_defaults(f=lambda a: cmd_add(a, False))
    x = s.add_parser("add-v"); x.add_argument("--word", required=True); x.add_argument("--meaning", required=True)
    x.add_argument("--use"); x.add_argument("--confusable"); x.add_argument("--example")
    x.add_argument("--note"); x.add_argument("--lesson", type=int); x.add_argument("--date")
    x.set_defaults(f=lambda a: cmd_add(a, True))
    x = s.add_parser("note"); x.add_argument("id"); x.add_argument("text"); x.set_defaults(f=cmd_note)
    x = s.add_parser("edit"); x.add_argument("id")
    for field in ("q", "a", "key", "word", "meaning", "use", "confusable", "example"):
        x.add_argument(f"--{field}")
    x.set_defaults(f=cmd_edit)
    x = s.add_parser("stats"); x.add_argument("--date"); x.set_defaults(f=cmd_stats)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
