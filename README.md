# prep-srs

Theo's prep-course data and scripts (LSAT · GRE · FSOT), for the "Foreign Service + LSAT PREP" project: the review deck (content cards C### and vocabulary cards V###) and, since 2026-12-11, the timed sets that open each lesson. Only `srs.py` changes `cards.json` and only `practice.py` changes `practice.json`; nobody reads or rewrites either file in full.

The plan, the lesson log and the word queue live in the claude.ai project docs (`01-learner-profile`, `02-plan`, `03-lesson-log`, `04-vocab`); how a review or lesson runs lives in the `prep-daily-lesson` skill.

## prep review (any day, ~10 min)
```bash
git clone --depth 1 https://github.com/theodoregoodchildmichelman-collab/prep-srs /home/claude/prep-srs   # or git pull
cd /home/claude/prep-srs
python3 srs.py due --max 10 --vmax 15      # up to 15 words + 10 cards
python3 srs.py grade V052 ok - --format produce --lesson 35   # a word (generous grading)
python3 srs.py grade C032 ok sure --lesson 35                 # a card, all right
python3 srs.py grade C032 half --missed 2,4 --lesson 35       # some parts missed: splits it, only parts 2 and 4 come back
python3 srs.py grade C032.2 miss sure --lesson 35             # a one-question card
python3 srs.py retry C032.2 ok --lesson 35                    # retry round at the end of the same sitting
python3 srs.py add-v --word onerous --meaning "..." --use "..." --confusable "..." --example "..." --lesson 35
python3 srs.py stats
git add -A && git commit -m "Review 2026-12-12" && git push
```
`--lesson` is the number of the next prep lesson (reviews don't advance the lesson count).

## prep lesson (timed set first)
```bash
python3 practice.py next --kind LR          # today's checked set, ready to send (--keys for grading)
python3 practice.py log --set S001 --answers "1C 2A 3D 4B 5E 6A" --flags 2,5 --time 7:40 --lesson 35
python3 practice.py stats                   # first-try accuracy: last 20 LR items vs the 60-75% target, by family
python3 srs.py add --track L --q "one question" --key "..." --a "full answer" --lesson 35
# at the close: write the next lesson's set, have it checked blind, then
python3 practice.py save-set --file /home/claude/next-set.json
git add -A && git commit -m "Lesson #35" && git push
```
After a full practice test: `python3 practice.py pt-add --pt 2 --date 2026-12-28 --scaled 166 --lr 42/51 --rc 22/27 --fam "ASM:9/13,CON:5/6,..."` then `python3 practice.py compare`. A family where in-chat accuracy runs more than 10 points above the official one gets harder sets.

Other commands: `srs.py backlog`, `show C032`, `split C032`, `park C032` / `unpark C032`, `note C032 "text"`, `edit C032 --q "..."`, `sweep`; `practice.py show S001`, `list`, `flaw --set S001 --item 3 --note "..."`, `retire S001`.

## Timed sets (practice.py, from 2026-12-11)
- **Written ahead and checked blind.** At the close of each lesson Claude writes the next lesson's set (by the weekly rotation in `02-plan`), gives it without keys to a separate checker agent, fixes or replaces every item where the checker's answer differs from the key or it finds two defensible answers, then saves it with `save-set`. If no set is ready, the lesson writes one and checks it before sending it.
- **Kinds:** `LR` (6 LSAT LR items), `RC` (one ~450-word passage + 6 questions), `GQ` (6 GRE quant), `GV` (GRE verbal), `MIX` (Friday A).
- **Item types → families** (used by `stats` and `compare`): MP, DIS → CON · ROLE, METHOD → TECH · NA, SA → ASM · STR, WK, EVAL → EVID · FLAW → FLAW · MBT, MSS → INF · PRIN → PRIN · PAR, PARF → ANLG · PARA → EXPL; RC-MP, RC-FN, RC-INF, RC-DET, RC-ATT, RC-APP, RC-STR → RC; QC, PS, NE (numeric entry), MA (multiple answer), DI → GQ; TC, SE, RD → GV; JK, ENG. When entering a practice test, map LawHub's score-report categories onto these families (e.g. its Assumptions category → ASM).
- **Set file format:** see the top of `practice.py`. Every item needs `n`, `type`, `stem`, `key`, and (except NE) `choices`; add `level`, `why` (one line) and `traps` (one nameable reason per wrong choice).
- **Flawed items** (Theo shows two defensible answers or a broken stem): `flaw`, no credit either way; they're left out of every figure.

## Card rules (revised 2026-12-03; any-day reviews 2026-12-11)
- **One question per card.** New C cards ask a single question (`add` refuses a "2)" unless `--multi`). Old multi-part cards split on demand: when Theo misses some parts, grade `half --missed 2,4`; the card becomes C032.1, C032.2 …, the parts he got right move up as correct answers, and only the missed parts go to Box 1.
- **Boxes 1–3.** Box 1 = the next day · Box 2 = +7 days (±1) · Box 3 = +21 days (±3). Since 2026-12-11 the review runs any day, so dates no longer roll to Monday. Correct (sure or unsure) → up one box; correct in Box 3 → retired. So a right answer is never seen again for at least a week.
- **Half** (no part detail) = "hard": still moves up one box, at half the wait (Box 2 +4, Box 3 +10); a half in Box 3 stays (+10) and doesn't retire.
- **Wrong** → Box 1. **`easy`** (Theo's `!`) → retired.
- **Confident miss** (wrong, not marked `?`) → ⚠️ until answered right twice (a retry counts as one). The card moves up normally but can't retire while flagged. A part missed inside a half answer gets no ⚠️.
- **Retry** (end of the same sitting): correct → Box 2 (+7); wrong → stays in Box 1.
- **Third miss → parked.** On the third ✘ (review or retry) the card leaves review automatically; it is a mini-lesson cue. After the mini-lesson write a fresh one-question card and leave the old one parked.
- **Sweep (one-time, Dec 2026):** the cards made before the Nov 2 move and never graded since are kept out of `due` and cleared with `sweep` (the last 19 in one weekend review): all parts right cold → retired; `!` → retired; missed parts split off into Box 1.
- **New cards:** at most 1 new C card per lesson while more than 20 are due (otherwise 2), made from misses only, one question each.
- **Review list:** at most 10 C items, most overdue first; Box 1 / ⚠️ take at most 4 slots (⚠️ first); at least 2 tracks. Words: up to 15, most overdue first, **at least 5**: when fewer than 5 are due, `due` says how many new words to teach in the review itself (from the `04-vocab` queue: word · short meaning · one example; Theo writes his own sentence), then `add-v` each one.
- **Batch format:** one message with both lists, one reply (`1 b · 2 40 · 3 n?`, sure by default, `?` unsure, `!` too easy), one grading message; only ½ and ✘ get a one-line correction.
- Tracks: L logic · E econ/systems · P ideas · Q quant · H US govt/history · W world history/affairs · G English usage · T test strategy · GQ GRE quant · GV GRE verbal · WR writing · V vocabulary. Timed-set misses become L cards (or the matching track).

## Files
- `cards.json`: the deck. Each card has its box, due date, a `history` (notes carried over from the markdown deck) and a `log` (one entry per graded test).
- `srs.py`: the only thing that edits the deck.
- `practice.json`: timed sets, per-item results, set sessions and official practice tests by family (seeded with PT 1 and Lesson #34's Block C).
- `practice.py`: the only thing that edits `practice.json`.
- `archive/`: older versions kept verbatim: the markdown deck (2026-11-02), the lesson log before the current lesson (`04-lesson-log-history-to-lesson-16.md`, newest first), the learner-profile notes to Lesson #13, and the project docs replaced on 2026-12-11 (`project-docs-2026-12-11/`).
- `tools/`: one-time conversion scripts from November.
