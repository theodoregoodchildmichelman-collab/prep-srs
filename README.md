# prep-srs

Theo's prep-lesson review deck (LSAT · GRE · FSOT course), in the "Foreign Service + LSAT PREP" project. It holds the content cards (C###) and the vocabulary cards (V###). Only `srs.py` changes `cards.json`: lessons read the cards that are due and record results, and nobody rewrites the whole deck.

## In a lesson
```bash
git clone --depth 1 https://github.com/theodoregoodchildmichelman-collab/prep-srs /home/claude/prep-srs   # or git pull
cd /home/claude/prep-srs
python3 srs.py due --max 10 --vmax 15      # today's lists: up to 15 V words + 10 C items
python3 srs.py grade C032 ok sure --lesson 33               # all right
python3 srs.py grade C032 half --missed 2,4 --lesson 33     # some parts missed: splits the card, only parts 2 and 4 come back
python3 srs.py grade C032.2 miss sure --lesson 33           # a one-question card (split part or new card)
python3 srs.py retry C032.2 ok --lesson 33                  # end-of-lesson retry
python3 srs.py sweep --max 21                                # one-time sweep of the old (pre-Nov 2) cards, grade with --sweep
python3 srs.py add --track L --q "one question" --key "..." --a "full answer" --lesson 33
python3 srs.py add-v --word onerous --meaning "..." --use "..." --confusable "..." --example "..." --lesson 33
python3 srs.py stats
git add -A && git commit -m "Lesson #33: grades + new cards" && git push
```
Other commands: `backlog`, `show C032`, `split C032`, `park C032` / `unpark C032`, `note C032 "text"`, `edit C032 --q "..."`.

## Rules (revised 2026-12-03)
- **One question per card.** New C cards ask a single question (`add` refuses a "2)" unless `--multi`). Old multi-part cards split on demand: when Theo misses some parts, grade `half --missed 2,4`; the card becomes C032.1, C032.2 …, the parts he got right move up as correct answers, and only the missed parts go to Box 1.
- **Boxes 1–3.** Box 1 = the next lesson day · Box 2 = +7 days (±1) · Box 3 = +21 days (±3); weekends roll to Monday. Correct (sure or unsure) → up one box; correct in Box 3 → retired. So a right answer is never seen again for at least a week.
- **Half** (no part detail) = "hard": still moves up one box, at half the wait (Box 2 +4, Box 3 +10); a half in Box 3 stays (+10) and doesn't retire.
- **Wrong** → Box 1. **`easy`** (Theo's `!`) → retired.
- **Confident miss** (wrong, not marked `?`) → ⚠️ until answered right twice (a retry counts as one). The card moves up normally but can't retire while flagged. A part missed inside a half answer gets no ⚠️.
- **Retry** (end of lesson): correct → Box 2 (+7); wrong → stays in Box 1.
- **Third miss → parked.** On the third ✘ (review or retry) the card leaves review automatically; it is a mini-lesson cue. After the mini-lesson write a fresh one-question card and leave the old one parked. C052, C074, C085 parked 2026-12-03.
- **Sweep (one-time, Dec 2026):** the cards made before the Nov 2 move and never graded since (40 on Dec 3) are kept out of `due` and cleared with `sweep` in two Friday sittings: all parts right cold → retired; `!` → retired; missed parts split off into Box 1.
- **New cards:** at most 1 new C card per lesson while more than 20 are due (otherwise 2), made from misses only, one question each.
- Review list: at most 10 C items, most overdue first; Box 1 / ⚠️ take at most 4 slots (⚠️ first); at least 2 tracks. Words: up to 15, most overdue first, **at least 5**: when fewer than 5 are due, `due` says how many new words to teach right in the word review (from the `05-vocab` queue: word · short meaning · one example, Theo writes his own sentence), then `add-v` each one.
- Batch format unchanged: one numbered list, one reply (`1 b · 2 40 · 3 n?`, sure by default, `?` unsure, `!` too easy), one grading line; only ½ and ✘ get a one-line correction.
- Tracks: L logic · E econ/systems · P ideas · Q quant · H US govt/history · W world history/affairs · G English usage · T test strategy · GQ GRE quant · GV GRE verbal · WR writing · V vocabulary. Timed-LR (TL) misses become L cards.

## Files
- `cards.json`: the deck. Each card has its box, due date, a `history` (notes carried over from the markdown deck) and a `log` (one entry per graded test).
- `srs.py`: the only thing that edits the deck.
- `archive/`: the last markdown versions of the deck (2026-11-02), kept verbatim, plus older lesson-log and learner-profile notes moved out of the project docs.
- `tools/migrate_2026_11.py`: the one-time conversion from markdown.
- `tools/quick_cards_2026_11.py`: the one-time quick-answer rewrite of C001–C082 (old questions in `archive/c-card-questions-before-2026-11-18.json`).

The rest of the course (curriculum, lesson log, word bank and queue, application timeline) stays in the claude.ai project docs.
