#!/usr/bin/env python3
"""practice.py: Theo's timed sets and their results (prep-srs repo, added 2026-12-11).

Each lesson opens with a timed set. Sets are written ahead of time, checked blind by a
separate agent, saved here with `save-set`, sent with `next`, and graded with `log`.
`stats` tracks first-try accuracy against the 60-75% target, and `compare` lines up
in-chat accuracy with the official practice tests, question family by family, so the
sets can be kept at real difficulty.

Commands (run from the repo root):
  python3 practice.py save-set --file set.json        store a checked set; prints its id (S001 ...)
  python3 practice.py next [--kind LR] [--keys]       the oldest ready set, formatted to send
  python3 practice.py show S001 [--keys]
  python3 practice.py list                            every set and its status
  python3 practice.py log --set S001 --answers "1C 2A 3D 4B 5E 6A" [--flags 2,5] [--time 7:40] [--lesson 35]
  python3 practice.py flaw --set S001 --item 3 --note "two defensible answers"   (excluded from stats)
  python3 practice.py retire S001                     drop a ready set without using it
  python3 practice.py stats [--last 20]
  python3 practice.py pt-add --pt 2 --date 2026-12-28 --scaled 166 --lr 42/51 --rc 22/27 --fam "ASM:9/13,CON:5/6"
  python3 practice.py compare [--pt 2]

Set file (JSON): {"kind": "LR|RC|GQ|GV|MIX", "made_for": "Mon · Lesson #35", "passage": "(RC only)",
  "checked": {"by": "blind agent", "date": "2026-12-11", "agreed": 6, "fixed": [3], "difficulty": [4,3,4,4,3,4]},
  "items": [{"n": 1, "type": "NA", "level": 4, "stem": "...", "choices": {"A": "...", ..., "E": "..."},
             "key": "C", "why": "one line", "traps": {"A": "too strong", "B": "restates a premise", ...}}]}
Numeric-entry items ("NE") have no choices and a number as the key; multiple-answer items ("MA")
have a key like "AC".
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
from fractions import Fraction

try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("Europe/Skopje")
except Exception:  # pragma: no cover
    TZ = None

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "practice.json")

# LSAT LR question types -> the family they are compared under (map LawHub's score-report
# categories onto the same families when entering a practice test with pt-add).
LR_FAMILY = {
    "MP": "CON", "DIS": "CON",            # main point, point at issue
    "ROLE": "TECH", "METHOD": "TECH",     # role of a statement, method of reasoning
    "NA": "ASM", "SA": "ASM",             # necessary / sufficient assumption
    "STR": "EVID", "WK": "EVID", "EVAL": "EVID",
    "FLAW": "FLAW",
    "MBT": "INF", "MSS": "INF",           # must be true, most strongly supported
    "PRIN": "PRIN",                       # principle: identify, apply, justify
    "PAR": "ANLG", "PARF": "ANLG",        # parallel reasoning, parallel flaw
    "PARA": "EXPL",                       # paradox / resolve
}
OTHER_AREA = {
    "RC-MP": "RC", "RC-FN": "RC", "RC-INF": "RC", "RC-DET": "RC", "RC-ATT": "RC",
    "RC-APP": "RC", "RC-STR": "RC",
    "QC": "GQ", "PS": "GQ", "NE": "GQ", "MA": "GQ", "DI": "GQ",
    "TC": "GV", "SE": "GV", "RD": "GV",
    "JK": "JK", "ENG": "ENG",
}
TYPES = set(LR_FAMILY) | set(OTHER_AREA)
KINDS = {"LR", "RC", "GQ", "GV", "MIX"}
LETTERS = "ABCDEFGHIJ"


def today():
    now = dt.datetime.now(TZ) if TZ else dt.datetime.now()
    return now.date()


def area(t):
    return "LR" if t in LR_FAMILY else OTHER_AREA.get(t, "?")


def family(t):
    return LR_FAMILY.get(t) or OTHER_AREA.get(t, "?")


def load():
    if not os.path.exists(DATA):
        return {"meta": {"created": today().isoformat(), "updated": "", "next_set": 1},
                "sets": [], "results": [], "sessions": [], "pts": []}
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def save(db):
    db["meta"]["updated"] = today().isoformat()
    tmp = DATA + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=1)
        f.write("\n")
    os.replace(tmp, DATA)


def find_set(db, sid):
    for s in db["sets"]:
        if s["id"].upper() == sid.upper():
            return s
    sys.exit(f"No set {sid}")


def validate(s):
    errs = []
    if s.get("kind") not in KINDS:
        errs.append(f"kind must be one of {sorted(KINDS)}")
    items = s.get("items") or []
    if not items:
        errs.append("no items")
    seen = set()
    for it in items:
        n = it.get("n")
        tag = f"item {n}"
        if not isinstance(n, int) or n in seen:
            errs.append(f"{tag}: n must be a unique integer")
        seen.add(n)
        t = it.get("type")
        if t not in TYPES:
            errs.append(f"{tag}: unknown type {t!r}")
        if not str(it.get("stem", "")).strip():
            errs.append(f"{tag}: empty stem")
        key = str(it.get("key", "")).strip().upper()
        if not key:
            errs.append(f"{tag}: no key")
        if t == "NE":
            continue
        ch = it.get("choices") or {}
        if not ch:
            errs.append(f"{tag}: no choices")
        elif any(k not in ch for k in key):
            errs.append(f"{tag}: key {key} not among the choices")
        if t != "MA" and len(key) != 1:
            errs.append(f"{tag}: single-answer key expected")
    if s.get("kind") == "RC" and not str(s.get("passage", "")).strip():
        errs.append("RC set without a passage")
    if errs:
        sys.exit("Set not saved:\n  " + "\n  ".join(errs))


def print_set(s, keys=False):
    head = f'Set {s["id"]} · {s["kind"]} · {len(s["items"])} items · {s.get("status", "")}'
    if s.get("made_for"):
        head += f' · for {s["made_for"]}'
    print(head)
    chk = s.get("checked") or {}
    if keys and chk:
        print(f'  Checked: {json.dumps(chk, ensure_ascii=False)}')
    if s.get("passage"):
        print("\n" + s["passage"].strip() + "\n")
    for it in s["items"]:
        print(f'\n{it["n"]}. {it["stem"].strip()}')
        for letter, text in sorted((it.get("choices") or {}).items()):
            print(f"   ({letter}) {text}")
        if keys:
            lvl = f' · level {it["level"]}' if it.get("level") else ""
            print(f'   Key: {it["key"]} · {it["type"]}{lvl} · {it.get("why", "")}')
            for letter, why in sorted((it.get("traps") or {}).items()):
                print(f"     {letter}: {why}")
    print()


def cmd_save_set(a):
    with open(a.file, encoding="utf-8") as f:
        s = json.load(f)
    validate(s)
    db = load()
    sid = f'S{db["meta"]["next_set"]:03d}'
    s.update(id=sid, created=today().isoformat(), status="ready")
    for it in s["items"]:
        it["key"] = str(it["key"]).strip().upper()
    db["sets"].append(s)
    db["meta"]["next_set"] += 1
    save(db)
    print(f'Saved {sid} ({s["kind"]}, {len(s["items"])} items, ready)')


def cmd_next(a):
    db = load()
    ready = [s for s in db["sets"] if s.get("status") == "ready" and (not a.kind or s["kind"] == a.kind.upper())]
    if not ready:
        print("No ready set" + (f" of kind {a.kind.upper()}" if a.kind else "") +
              ": write one and have it checked blind before sending it.")
        return
    print_set(ready[0], keys=a.keys)


def cmd_show(a):
    print_set(find_set(load(), a.id), keys=a.keys)


def cmd_list(a):
    db = load()
    if not db["sets"]:
        print("No sets yet.")
    for s in db["sets"]:
        used = f' · used {s["used"]["date"]} (#{s["used"].get("lesson", "?")})' if s.get("used") else ""
        print(f'{s["id"]} · {s["kind"]} · {len(s["items"])} items · {s.get("status")}{used} · {s.get("made_for", "")}')


def cmd_retire(a):
    db = load()
    s = find_set(db, a.id)
    s["status"] = "retired"
    save(db)
    print(f'{s["id"]}: retired')


def parse_answers(text):
    """'1C 2A 3=12.5 4AC' or '1 C 2 A' -> {1: 'C', 2: 'A', 3: '12.5', 4: 'AC'}."""
    toks = [t for t in re.split(r"[\s,·;]+", text.strip()) if t]
    out, i = {}, 0
    while i < len(toks):
        m = re.match(r"^(\d+)[=:.)]?(.*)$", toks[i])
        if not m:
            sys.exit(f"Can't read answer token {toks[i]!r}")
        n, ans = int(m.group(1)), m.group(2).strip()
        if not ans and i + 1 < len(toks) and not re.match(r"^\d+[=:.)]?\D", toks[i + 1]) and \
                not re.match(r"^\d+$", toks[i + 1]):
            ans = toks[i + 1]
            i += 1
        out[n] = ans.upper()
        i += 1
    return out


def as_number(x):
    try:
        return Fraction(x.replace(",", ""))
    except (ValueError, ZeroDivisionError):
        return None


def is_right(it, ans):
    key = it["key"]
    if not ans or ans in ("—", "-", "?"):
        return False
    if it["type"] == "NE":
        a, k = as_number(ans), as_number(key)
        return a == k if a is not None and k is not None else ans == key
    if it["type"] == "MA":
        return sorted(ans) == sorted(key)
    return ans[:1] == key


def ints(text):
    return {int(x) for x in re.split(r"[\s,]+", text or "") if x.strip()}


def cmd_log(a):
    db = load()
    s = find_set(db, a.set)
    if s.get("status") == "used" and not a.again:
        sys.exit(f'{s["id"]} was already logged on {s["used"]["date"]}; pass --again to log it twice')
    d = a.date or today().isoformat()
    picks, flags = parse_answers(a.answers), ints(a.flags)
    score, lines = 0, []
    for it in s["items"]:
        ans = picks.get(it["n"], "")
        ok = is_right(it, ans)
        score += ok
        db["results"].append({"date": d, "lesson": a.lesson, "set": s["id"], "n": it["n"], "type": it["type"],
                              "family": family(it["type"]), "area": area(it["type"]), "level": it.get("level"),
                              "picked": ans or "—", "key": it["key"], "correct": ok,
                              "flagged": it["n"] in flags, "flawed": bool(it.get("flawed"))})
        if not ok:
            trap = (it.get("traps") or {}).get(ans[:1], "") if ans else "blank"
            lines.append(f'✘ {it["n"]} ({it["type"]}): picked {ans or "—"} → key {it["key"]}'
                         + (f' · trap: {trap}' if trap else "") + f' · {it.get("why", "")}')
        elif it["n"] in flags:
            lines.append(f'✔ {it["n"]} ({it["type"]}) flagged')
    total = len(s["items"])
    db["sessions"].append({"date": d, "lesson": a.lesson, "set": s["id"], "kind": s["kind"],
                           "score": score, "total": total, "time": a.time or "", "flags": sorted(flags)})
    s["status"], s["used"] = "used", {"date": d, "lesson": a.lesson}
    save(db)
    print(f'{s["id"]} · {score}/{total}' + (f' · {a.time}' if a.time else "") +
          (f' · flags {",".join(map(str, sorted(flags)))}' if flags else ""))
    for line in lines:
        print("  " + line)


def cmd_flaw(a):
    db = load()
    s = find_set(db, a.set)
    hit = False
    for it in s["items"]:
        if it["n"] == a.item:
            it["flawed"], it["flaw_note"], hit = True, a.note or "", True
    if not hit:
        sys.exit(f'{s["id"]} has no item {a.item}')
    for r in db["results"]:
        if r["set"] == s["id"] and r["n"] == a.item:
            r["flawed"] = True
    save(db)
    print(f'{s["id"]} item {a.item}: marked flawed (no credit either way; left out of stats)')


def acc(rows):
    rows = [r for r in rows if not r.get("flawed")]
    if not rows:
        return None, 0
    return sum(r["correct"] for r in rows) / len(rows), len(rows)


def pct(x):
    return "—" if x is None else f"{round(100 * x)}%"


def cmd_stats(a):
    db = load()
    res = [r for r in db["results"] if not r.get("flawed")]
    lr = [r for r in res if r["area"] == "LR"]
    last = lr[-a.last:]
    x, n = acc(last)
    print(f"LR first try, last {n}: {pct(x)}  (target 60–75%)")
    if n >= 10:
        if x > 0.75:
            print("  → above target: make the next LR sets one notch harder")
        elif x < 0.5:
            print("  → below target: worked example first, then the next set of the weakest type")
        else:
            print("  → in the target band: hold the difficulty")
    else:
        print("  → too few items yet for a difficulty call")
    fams = {}
    for r in lr[-60:]:
        fams.setdefault(r["family"], []).append(r)
    if fams:
        print("LR by family (last 60 LR items): " +
              " · ".join(f"{f} {pct(acc(rs)[0])} ({acc(rs)[1]})" for f, rs in sorted(fams.items())))
    for ar, k in (("RC", 18), ("GQ", 18), ("GV", 16), ("JK", 20), ("ENG", 20)):
        rows = [r for r in res if r["area"] == ar][-k:]
        if rows:
            y, m = acc(rows)
            print(f"{ar} first try, last {m}: {pct(y)}")
    sess = db["sessions"][-5:]
    if sess:
        print("Recent sets: " + " · ".join(
            f'{s["date"][5:]} {s["set"]} {s["kind"]} {s["score"]}/{s["total"]}' + (f' {s["time"]}' if s.get("time") else "")
            for s in sess))
    flawed = sum(1 for r in db["results"] if r.get("flawed"))
    if flawed:
        print(f"Flawed items so far: {flawed} (left out of all figures)")


def frac(text):
    m = re.match(r"^\s*(\d+)\s*/\s*(\d+)\s*$", text or "")
    if not m:
        sys.exit(f"Expected a fraction like 40/51, not {text!r}")
    return [int(m.group(1)), int(m.group(2))]


def cmd_pt_add(a):
    db = load()
    fam = {}
    for part in [p for p in re.split(r"[,;]", a.fam or "") if p.strip()]:
        k, v = part.split(":", 1)
        fam[k.strip().upper()] = frac(v)
    pt = {"pt": a.pt, "date": a.date, "scaled": a.scaled, "lr": frac(a.lr) if a.lr else None,
          "rc": frac(a.rc) if a.rc else None, "fam": fam, "note": a.note or ""}
    db["pts"] = [p for p in db["pts"] if p["pt"] != a.pt] + [pt]
    db["pts"].sort(key=lambda p: p["date"])
    save(db)
    print(f"PT {a.pt} saved ({a.date}, {a.scaled})")


def cmd_compare(a):
    db = load()
    if not db["pts"]:
        sys.exit("No practice tests recorded (pt-add)")
    pts = db["pts"]
    pt = next((p for p in pts if p["pt"] == a.pt), None) if a.pt else pts[-1]
    if not pt:
        sys.exit(f"No PT {a.pt}")
    i = pts.index(pt)
    end = dt.date.fromisoformat(pt["date"])
    start = dt.date.fromisoformat(pts[i - 1]["date"]) if i > 0 else end - dt.timedelta(days=60)
    rows = [r for r in db["results"] if not r.get("flawed")
            and start < dt.date.fromisoformat(r["date"]) <= end]
    print(f'PT {pt["pt"]} ({pt["date"]}, {pt.get("scaled")}) vs in-chat sets {start.isoformat()} → {end.isoformat()}')
    print("  family   in-chat        official       gap")
    lines = []
    for name, off in sorted(pt.get("fam", {}).items()):
        lines.append((name, [r for r in rows if r["family"] == name], off))
    if pt.get("lr"):
        lines.append(("LR all", [r for r in rows if r["area"] == "LR"], pt["lr"]))
    if pt.get("rc"):
        lines.append(("RC all", [r for r in rows if r["area"] == "RC"], pt["rc"]))
    for name, rs, off in lines:
        x, n = acc(rs)
        o = off[0] / off[1] if off and off[1] else None
        gap = None if x is None or o is None else round(100 * (x - o))
        note = ""
        if n < 5:
            note = "  (too few in-chat items to judge)"
        elif gap is not None and gap > 10:
            note = "  ⚠ in-chat runs easier: make this family harder"
        print(f"  {name:8s} {pct(x):>4s} ({n:>3d})     {pct(o):>4s} ({off[0]}/{off[1]})"
              f"   {'' if gap is None else f'{gap:+d}'}{note}")


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("save-set"); x.add_argument("--file", required=True); x.set_defaults(f=cmd_save_set)
    x = s.add_parser("next"); x.add_argument("--kind"); x.add_argument("--keys", action="store_true"); x.set_defaults(f=cmd_next)
    x = s.add_parser("show"); x.add_argument("id"); x.add_argument("--keys", action="store_true"); x.set_defaults(f=cmd_show)
    x = s.add_parser("list"); x.set_defaults(f=cmd_list)
    x = s.add_parser("retire"); x.add_argument("id"); x.set_defaults(f=cmd_retire)
    x = s.add_parser("log"); x.add_argument("--set", required=True); x.add_argument("--answers", required=True)
    x.add_argument("--flags"); x.add_argument("--time"); x.add_argument("--lesson", type=int); x.add_argument("--date")
    x.add_argument("--again", action="store_true"); x.set_defaults(f=cmd_log)
    x = s.add_parser("flaw"); x.add_argument("--set", required=True); x.add_argument("--item", type=int, required=True)
    x.add_argument("--note"); x.set_defaults(f=cmd_flaw)
    x = s.add_parser("stats"); x.add_argument("--last", type=int, default=20); x.set_defaults(f=cmd_stats)
    x = s.add_parser("pt-add"); x.add_argument("--pt", type=int, required=True); x.add_argument("--date", required=True)
    x.add_argument("--scaled", type=int); x.add_argument("--lr"); x.add_argument("--rc"); x.add_argument("--fam")
    x.add_argument("--note"); x.set_defaults(f=cmd_pt_add)
    x = s.add_parser("compare"); x.add_argument("--pt", type=int); x.set_defaults(f=cmd_compare)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
