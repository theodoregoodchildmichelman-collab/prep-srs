# prep-srs

Theo's prep-lesson review deck (LSAT · GRE · FSOT course), in the "Foreign Service + LSAT PREP" project. It holds the content cards (C###) and the vocabulary cards (V###). Only `srs.py` changes `cards.json`: lessons read the cards that are due and record results, and nobody rewrites the whole deck.

## In a lesson
```bash
git clone --depth 1 https://github.com/theodoregoodchildmichelman-collab/prep-srs /home/claude/prep-srs   # or git pull
cd /home/claude/prep-srs
python3 srs.py due                      # today's review list: up to 10 C + 2 V (Friday sweep: --max 16 --vmax 4)
python3 srs.py retry C032 ok --lesson 19   # end-of-lesson retry of a card missed earlier today
python3 srs.py grade C032 half unsure --lesson 19 --note "pacing given as 2:00 only"
python3 srs.py grade V019 ok sure --format "define + contrast" --lesson 19
python3 srs.py add --track E --q "1) ... 2) ... 3) ..." --key "1 b · 2 40 · 3 n" --a "full answer" --lesson 19
python3 srs.py add-v --word onerous --meaning "..." --use "..." --confusable "..." --example "..." --lesson 19
python3 srs.py stats                    # counts for the lesson-log header
git add -A && git commit -m "Lesson #19: grades + new cards" && git push
```
Other commands: `backlog` (every due card, one line each, for Friday review), `show C032` (full card and history), `note C032 "text"`, `edit C032 --q "..."`.

## Rules
- **Quick-answer cards (since 2026-11-18):** every C card asks numbered parts that take a letter, a number, an arrow, y/n or a few words (≤10). Theo answers in one line ("1 b 2 40 3 n s"); grade against `key`, and use `a` (the full answer) for the one-line correction. A new card must have `--key` and at most 4 parts; split a bigger idea into two cards rather than asking for a paragraph. **At most 2 new C cards per lesson** while more than 20 are due.
- **Batch review (since 2026-11-25):** all items go out as one numbered list; Theo replies once (`1 b · 2 40 · 3 n?`): sure by default, `?` = unsure, `!` = too easy. One grading message; only ½ and ✘ get a one-line correction. Missed and half cards come back at the end of the lesson as a retry round.
- **Results:** `ok`, `half`, `miss` or `easy`. **Confidence:** `sure` or `unsure` (or 1–3, or `-`).
- Correct (sure or unsure) → up one box. Half → down one box. Wrong → Box 1. `easy` → retired at once.
- A wrong answer given as sure is a confident miss: ⚠️, kept in Box 1 until answered correctly twice (a retry counts as one). ⚠️ cards come first in `due`.
- **Retry** (same lesson, end): correct → Box 2 (due +4 days) instead of the next lesson; wrong again → stays in Box 1, logged "missed twice" (mini-lesson cue).
- Intervals: Box 1 = the next lesson day · Box 2 = +4 days · Box 3 = +10 · Box 4 = +25. Weekend due dates roll to Monday. Correct in Box 4 → retired.
- Review list: at most 10 C cards (Box 1 first when more than 10 are due, at least 2 tracks) and 2 V cards with a rotating format. Friday Block B adds a 20-card backlog sweep in the same list format until the backlog is cleared.
- Tracks: L logic · E econ/systems · P ideas · Q quant · H US govt/history · W world history/affairs · G English usage · T test strategy · GQ GRE quant · GV GRE verbal · WR writing · V vocabulary. Timed-LR (TL) misses become L cards.

## Files
- `cards.json`: the deck. Each card has its box, due date, a `history` (notes carried over from the markdown deck) and a `log` (one entry per graded test).
- `srs.py`: the only thing that edits the deck.
- `archive/`: the last markdown versions of the deck (2026-11-02), kept verbatim, plus older lesson-log and learner-profile notes moved out of the project docs.
- `tools/migrate_2026_11.py`: the one-time conversion from markdown.
- `tools/quick_cards_2026_11.py`: the one-time quick-answer rewrite of C001–C082 (old questions in `archive/c-card-questions-before-2026-11-18.json`).

The rest of the course (curriculum, lesson log, word bank and queue, application timeline) stays in the claude.ai project docs.
