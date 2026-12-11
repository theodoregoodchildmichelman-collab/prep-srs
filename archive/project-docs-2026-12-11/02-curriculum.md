# 02 · Curriculum — LSAT · GRE · Foreign Service · a real education

_15-month plan, Oct 2026 – Dec 2027 (Theo's Peace Corps COS is late 2027; applications go out Dec 2027 – Jan 2028 for a fall 2028 start) · weekdays · **~45 min from Mon 2026-10-19** (two blocks) · re-forged 2026-10-13 after LSAT PT 1 and a goals review; application timeline and Phase 5 added 2026-10-13; 2026-11-03: GRE baseline moved to Fri Nov 6, review cards moved to the prep-srs repo (`srs.py`), recall capped at 10 minutes with sure/unsure confidence · adapt as results come in_

## The goal
By the end of Peace Corps service (late 2027, with applications due Dec 2027 – Jan 2028), Theo should be a **stellar applicant**:
1. **LSAT / law school** (top tier): a strong LSAT score; LSAT Argumentative Writing.
2. **GRE / a politics or policy master's (MPP, MPA, IR)** (top tier): GRE Verbal, Quant and the Analyze an Issue essay. A strong GRE quant score also offsets a weak intermediate macro grade on his transcript.
3. **Foreign Service** (second tier, kept warm): the FSOT (Job Knowledge, English, Logical Reasoning) and the FSOA Written Exercise. FSOT LR is the same skill as LSAT LR, so it gets trained anyway.
4. **Effective in the field**: strong test-essay writing, world history and world affairs, economics, political theory, and clear reasoning.

**Baseline:** LSAT PT 1 (Oct 12, 2026, cold): 164; LR 78%, RC 78%; Levels 1–2 LR 92%, Levels 3–4 61% (see `06-lsat-pt1-analysis.md`). **GRE: no baseline yet**: he plans to take the free official ETS POWERPREP test on **Fri Nov 6** (it slipped from Oct 30). Until then, GRE quant starts at algebra basics.

## Why this shape
Logic is the backbone: it serves LSAT LR, FSOT LR and the GRE's argument questions. GRE Quant is the biggest new demand and sits in his self-rated weakest area, so it gets its own weekly block on top of the Thursday quant lesson. Writing moves from once a month to weekly drills plus a monthly full timed essay. Reading is a strength and becomes the vehicle (Wednesday excerpts, LSAT and GRE question types). Each **day** has one deep main block, because one idea properly learned beats three skimmed, plus a short skill block. Every session is interleaved: mixed-track review cards open every lesson. A **vocabulary thread** (2–3 words per Mon–Thu lesson) runs through everything and now feeds GRE Text Completion and Sentence Equivalence directly; see `05-vocab.md`.

## Weekly rotation (from Mon 2026-10-19)
| Day | Block A · main lesson (~30) | Block B · skill block (~15) | Tests served |
|---|---|---|---|
| **Mon** | **L · Logic & Argument** | **GV · GRE Verbal**: Text Completion and Sentence Equivalence, using the vocab words; later GRE reading formats | LSAT LR, GRE V, FSOT LR |
| **Tue** | **E · Economics & Systems** | **GQ · GRE Quant**: algebra, geometry, number properties, Quantitative Comparison (unit list below) | GRE Q, FSOT JK, policy master's |
| **Wed** | **P · Ideas: philosophy, political theory, IR** (excerpt + LSAT/GRE reading questions) | **WR · Writing skill drill**: thesis, outline, one timed paragraph, feedback against the rubric | GRE AWA, LSAT Writing, FSOA |
| **Thu** | **Q · Quant: stats, probability, data interpretation** (tilted toward GRE data interpretation) | **TL · Timed LSAT LR**: 3–4 hard original LR questions under the 2:00 pick-flag-move rule, then blind review | LSAT LR, GRE Q |
| **Fri** | **F · 4-week cycle** (below), ~30 | **Weekly review** (~10–15): the week's misses by cause tag, one-line pattern read-out, clear the card backlog (`srs.py backlog`) | Everything |

Oct 14–16 ran in the old ~30-minute format (no Block B). The 45-minute format started Mon Oct 19. The rotation shifts by phase as the real test dates approach; see **Phase-specific changes** below.

## Daily lesson template (~45 min)
**Before each lesson, run `python3 srs.py due` in the prep-srs repo** for today's cards (see `03-review-cards.md`), and read `05-vocab.md` for the queued words and **`07-application-timeline.md`** for reminders.

**Block A · main lesson (~30 min)**
0. **Reminders (≤30 sec, only when any are due):** one line per item from `07` whose heads-up (−14 days) or last-call (−2 days) date has arrived since the last lesson, at most 3, soonest first. No discussion unless Theo starts one; mark it done or move its date if he says so.
1. **Recall (hard cap 10 min, vocab included):** up to 8 due cards from `srs.py due`, mixed tracks, answered cold with **sure / unsure** (one word per item). One follow-up per card at most; an incomplete answer is graded half, the missing piece given in one line, and the lesson moves on. **Then a separate vocab slot: up to 3 due V cards**, in the format `srs.py` suggests (cloze / produce / discriminate / define + contrast; on Mondays one of them can be a GRE-style one-blank item). Grade each card with `srs.py grade` right after the verdict.
2. **Pretest hook (2 min):** a question or scenario he answers *before* the teaching.
3. **Core (10–12 min + ~1 min vocab):** one idea, taught properly: a pithy excerpt or concept, a clear explanation, a worked example, **one cross-link** to another track, and a check-for-understanding question partway through. Teach the day's 2–3 words in context.
4. **Practice (6–8 min):** 2–3 original test-style questions on today's idea (worked → faded → independent for logic and quant), plus **1 interleaved drill**. **On Tue and Wed the drill is an original LSAT-style LR item at real Level 3–4 difficulty**, rotating: assumption / principle-justify → conditional chain or direction trap → rebuttal main point → parallel reasoning/flaw. Before the choices he states the gap (assumption items) or the conclusion (main-point items); afterwards he names why one tempting wrong answer fails (too strong / restates a premise or the conclusion / wrong direction / half right / topic but not logic). On Mon and Thu the drill is from another track (US govt/history, world geography or English usage). Blind-review anything he was unsure of before revealing answers.
5. **Explain-back (2 min):** his 1–2 sentence summary, using at least two of today's words; Claude's one-line verdict.

**Block B · skill block (~12–15 min):** the day's block from the table above. A short how-to (2–3 min, only when the unit is new), then timed work, then feedback. GQ follows worked → faded → independent; GV and TL are timed then blind-reviewed; WR is timed writing then rubric feedback.

**Close (1–2 min):** tomorrow's focus. New cards: 2–4 content cards (`srs.py add`; Block B can supply one of them) plus one V card per new word (`srs.py add-v`); then commit and push the repo.

**Sizing:** ~45 min on most days; ~40 when the unit is review-heavy or he's cruising; up to ~48 for a new, hard concept. **Don't go past ~48 unless he asks.** If he's short on time: keep recall, shorten Block A's core and practice, and keep Block B (it carries the GRE and writing work). If he only has 30 minutes, run Block A alone and note that Block B was skipped; the block's unit doesn't advance.

| Day | Typical length | Notes |
|---|---|---|
| Mon · L + GV | ~45 | Logic is the backbone; GV is quick, timed items |
| Tue · E + GQ | ~45 | GQ is new material: pen and paper, fractions first |
| Wed · P + WR | ~45 | 48 when the excerpt is dense |
| Thu · Q + TL | ~45 | Two quant-and-logic-heavy blocks; keep TL strictly timed |
| Fri · F + review | 40–45 | Cycle D (full essay) can run ~48 |
| Diagnostics / checkpoints | ~45 | |

## Friday 4-week cycle (Block A, ~30 min)
| Week | Friday session |
|---|---|
| A | **Timed mixed set:** 5 LSAT LR (Level 3–4, weakest types first), 2 GRE Quant (Quantitative Comparison or problem solving), 1 GRE Verbal (TC/SE), 1 FSOT Job Knowledge, 1 English usage. About 1:20 per LR item and 1:30 per quant item. **Pacing rule:** at about 2:00 on any question, pick the best remaining answer, flag it and move on; never leave a blank. Then blind review. |
| B | **World affairs brief:** one current story (web-search it) with a political / public diplomacy / economic angle, then 2 world history or US government drills. Keeps the "effective in the field" goal and FSOT JK warm. |
| C | **Reading:** one original LSAT-style passage (~450 words) with 5 harder questions (paragraph function, EXCEPT, an inference with a too-strong distractor, a half-right distractor), or now and then a GRE-style short passage with select-in-passage and multiple-answer items. Timed; he names the trap in each wrong answer. |
| D | **Full timed essay** (rotating): GRE **Analyze an Issue** (30 min, then rubric feedback on the GRE 0–6 scale) → LSAT **Argumentative Writing** (a shortened version: 10 min prewriting + 20 min writing; the real one is 15 + 35) → GRE Issue → **FSOA-style memo** (every third D week at most). Scores tracked in the lesson log. |

Every Friday: weave in the week's vocab (no new words) and clear the V-card backlog in Block B.

Checkpoints: the Friday of weeks 12, 25, 38 and 50 is a **mixed diagnostic** instead (LR, GRE quant, verbal, one timed essay paragraph), compared against the earlier ones.

## Practice tests and milestones (outside the daily lesson)
Alternating official full tests, so one comes about every 5–6 weeks. Each one is also a row in `07-application-timeline.md`, so the lesson reminds him ahead of time.
| About | Test |
|---|---|
| **Fri Nov 6, 2026** (moved from Oct 30) | **GRE baseline:** free official ETS POWERPREP practice test #1 |
| late Dec 2026 | LSAT PT 2 (LawHub), after the week-12 checkpoint |
| early Feb 2027 | GRE practice test #2 (the second free POWERPREP) |
| mid-Mar 2027 | LSAT PT 3 |
| late Apr 2027 | GRE practice test #3 (paid POWERPREP Plus or an equivalent official test) |
| late May 2027 | LSAT PT 4 |
| early Jul 2027 | GRE practice test #4 |
| mid-Aug 2027 | LSAT PT 5 |
| mid/late Sep 2027 | GRE practice test #5 |
| late Oct 2027 | LSAT PT 6 (only if retaking the LSAT) |
- The lesson after each test is a **review lesson**: error log with cause tags, comparison against the previous test of that kind, then re-rank the L units (LSAT) or the GQ/GV units (GRE). LSAT findings to track: the assumption-family miss rate, conditional-direction misses, questions over 2:30, rebuttal main points, trap picks.
- **By ~Lesson 30:** look at the State Department's official FSOT practice materials once.
- **Official test targets** (set at Gate 2, Mar 31, 2027; replace with booked dates in `07`): **FSOT** in the summer 2027 window (~late Jun) · **LSAT** Aug–Sep 2027, retake Oct–Nov only if needed (check the international LSAT calendar; see `07` Notes) · **GRE** late Oct 2027.
- **Decision gates:** Gate 1 (Jan 15, 2027): is law school still live? Gate 2 (Mar 31, 2027): final 6–8 schools, GRE confirmed, test dates chosen.
- **Everything else dated** (registrations, recommenders, statements, FAFSA, deadlines) lives in **`07-application-timeline.md`** and reaches Theo as lesson-opening reminders.

---

## Phases
| Phase | Weeks | Dates (approx.) | Aim |
|---|---|---|---|
| 0 · Diagnostic | — | Sep 30 – Nov 6, 2026 | Baseline across all tracks; LSAT PT 1 done; GRE baseline Fri Nov 6 |
| 1 · Foundations | 1–12 | Oct – Dec 2026 | Core concepts in every track; the LSAT LR types that PT 1 exposed; GRE algebra and the writing basics |
| 2 · Building | 13–25 | Jan – Mar 2027 | Remaining LR types, GRE geometry and data, macro, modern theory, statistics, full essays. Gates 1 and 2. |
| 3 · Application | 26–38 | Apr – Jun 2027 | International econ, IR and diplomacy, harder timed sets, essay speed; **FSOT push** for the summer sitting |
| 4 · Performance | 39–50 | Jul – Sep 2027 | **LSAT peak** (official LSAT Aug–Sep); timed sections, weak-spot repair; statement drafting begins |
| 5 · Applications | 51–63 | Oct – Dec 2027 | **GRE peak** (late-Oct sitting); LSAT retake only if needed; application essays finished; COS |

Each track has its own ordered unit list below. The lesson log tracks the **next unit per track** (including GV, GQ, WR and the TL set number). Holidays and missed days don't break anything; the next lesson of that weekday simply takes the next unit.

### Phase-specific changes to the rotation
These follow the test dates; if a booked date moves, move the window with it.
- **FSOT push (the 6 weeks before the FSOT sitting, from ~mid-May 2027):** Friday A swaps 2 of its LSAT LR items for 2 FSOT Job Knowledge items; Friday B adds a 5-item FSOT JK set (US government, world history, economics); every other Thursday, TL becomes a timed FSOT LR set; one Friday C becomes an English usage set. Week before the sitting: one full timed FSOT-style mixed set.
- **LSAT peak (Jul – official LSAT, Aug–Sep 2027):** TL grows to a 25-minute timed half-section (Block B runs ~25 on Thursdays; Block A Q trims to ~20). Monday L units become type-focused repair from the PT 4 and PT 5 error logs. No new GQ units in the 2 weeks before the LSAT: GQ becomes review.
- **Statement drafting (from Jul 15, 2027, reminder A18):** every other Wednesday, WR becomes application writing: one section of the statement of purpose (or the law personal statement) per session, then one targeted revision. Friday D alternates a timed essay with a full statement revision.
- **GRE peak (from the day after the official LSAT until the late-Oct GRE):** Thursday TL becomes a timed GRE quant set (GQ17+); Monday GV becomes timed mixed verbal sets; Tuesday GQ works the weakest topic from GRE PT 4 and PT 5; Friday A becomes a GRE-only timed set. If an LSAT retake is booked, TL returns every other Thursday.
- **Application finish (Nov – Dec 2027):** every Wednesday WR is application writing; Friday D is a full statement revision; P and E run lighter (~20 min) so Block B can run ~20. Lessons may drop to ~30 minutes around COS; recall and reminders are never skipped.

---

## L · Logic & Argument (Mon, Block A)
**Current order (re-ranked after LSAT PT 1, 2026-10-13).** L1–L8, L29, L15 and L16 are done (L15 was held Sun Nov 1, L16 Mon Nov 2; the principle-justify half of L23 moved to TL2). This order overrides the numbered lists below until PT 2; units keep their numbers. Dates slide when lessons are missed: units advance by completion.
| Mon | Unit | Why (PT 1 evidence) |
|---|---|---|
| Oct 19 ✔ | **L8 compressed (~8 min: De Morgan, "or", the all → some existence caveat) + L29 conditional chains in LSAT form:** two-rule chains on full-length stimuli; spot the converse/inverse among five choices | Conditional direction (three misses) |
| Nov 1 ✔ | **L15 Necessary assumption:** prephrase the gap before the choices; brainstorm the alternative that breaks the argument; negation test as the checker; reject restatements | Assumption family: 5 of 9 non-timing misses in the scored LR sections |
| Nov 2 ✔ | **L16 Sufficient assumption / justify + principle-justify (first half of L23):** the answer must fire the premise's trigger and deliver the conclusion's new term; the inverse trap | Same family |
| Nov 9 (or 16) | **L13 + L14 Main point and role, compressed:** rebuttal conclusions; reason vs. conclusion | Both rebuttal main points missed |
| next | L9 Causal reasoning | Foundation for strengthen/weaken |
| next | L10 Samples and analogies | Sampling flaw missed (untaught) |
| next | L24 + L25 Parallel reasoning and parallel flaw: match direction, scope and certainty | Two parallel-flaw misses |
| next | L31 Answer-choice traps (too strong, overreach from a hedge, half right, topic not logic), in LR and RC | Traps in both sections |
| next | L11 + L12 Fallacies, compressed | Flaw ID is a strength (10/11) |
| before PT 2 | L37 Pacing and skip strategy + pre-PT-2 review | Section 3 ran out of time |
| Jan 2027 → | L17/L18 strengthen/weaken, L19/L20 flaw (compressed), L21/L22 inference (with the hedge-overreach trap), rest of L23, L26–L28, L30, L32–L36, L38; re-rank after PT 2 | |

**Phase 1: foundations of reasoning**
- L1 Anatomy of an argument: premises, conclusions, indicator words, main vs. intermediate conclusion
- L2 Validity vs. soundness; deductive vs. inductive strength
- L3 Conditionals I: sufficient vs. necessary, contrapositive
- L4 Conditionals II: translating "only if", "unless", "without", "requires", "no X is Y"
- L5 Conditional fallacies (affirming the consequent, denying the antecedent) and conditional chains
- L6 Quantifiers: all / most / some / none; "most + most ⇒ some" overlap
- L7 Negation and logical opposites (the opposite of "all" is "not all"); the negation test
- L8 Just-enough formal logic: and / or / not, De Morgan, inclusive "or", a 4-row truth table
- L9 Causal reasoning: correlation vs. causation, alternative causes, reverse causation, confounders
- L10 Arguments from samples and analogies: representativeness, relevant similarity
- L11 Fallacies I: ad hominem, straw man, circularity, equivocation, false dilemma
- L12 Fallacies II: part/whole, authority, percent vs. number, necessary/sufficient confusion

**Phase 2: LR question types (LSAT and FSOT LR)**
- L13 Main point · L14 Method of reasoning and role of a statement · L15 Necessary assumption (negation test) · L16 Sufficient assumption / justify · L17 Strengthen · L18 Weaken · L19 Flaw I (the classic catalogue) · L20 Flaw II · L21 Must be true · L22 Most strongly supported · L23 Principle: identify and apply · L24 Parallel reasoning · L25 Parallel flaw

**Phase 3: advanced and applied**
- L26 Paradox / resolve the discrepancy · L27 Point at issue (disagreement) · L28 Evaluate the argument · L29 Conditional-heavy inference: chaining under time pressure · L30 FSOT LR: mapping its four competencies onto LSAT types (schedule it in the FSOT push window) · L31 Answer-choice traps (too strong, scope shift, half-right) · L32 Toulmin model and argument mapping for real op-eds · L33 Steelmanning and charitable interpretation · L34 Bayesian updating (qualitative) · L35 Legal reasoning: rules, exceptions, burdens of proof · L36 Hard-question patterns · L37 Pacing and skip strategy · L38 Checkpoint

**Phase 4: performance**
- L39–L50 Timed half-sections by weakest type (from the error log), blind review, one type-focused repair unit each week, peaking at the official LSAT

**Phase 5: after the official LSAT**
- If retaking: L51+ continue as Phase 4 every other Monday until the retake. If not: Monday L becomes maintenance (one timed LR set) and the freed time goes to GRE verbal and application writing.

## TL · Timed LSAT LR (Thu, Block B)
- Each week: 3–4 original LSAT-style LR questions at Level 3–4, ~1:20 each, under the 2:00 pick-flag-move rule, then blind review and one-line cause tags.
- **Type mix:** at least half from the current weakest types (now: assumption/justify/principle, conditional chains, rebuttal main point, parallel), the rest mixed. After each LSAT PT, re-weight from the new error log.
- Track per set: score, number of items over 2:00, trap picks. Set numbers (TL1, TL2, …) are logged.
- Phase changes: every other week becomes a timed FSOT LR set in the FSOT push; grows to a 25-minute half-section in the LSAT peak; becomes timed GRE quant in the GRE peak (see Phase-specific changes).

## GV · GRE Verbal (Mon, Block B)
_Original items only; point him to ETS POWERPREP and the official guide for real ones._
- GV1 Text Completion I: read for the sentence's logic first, predict the blank in your own words, then match; signal words (although, because, thus)
- GV2 Text Completion II: two- and three-blank items; start with the easiest blank; check the whole sentence at the end
- GV3 Sentence Equivalence: find a pair of choices that make the same meaning; the trap of a synonym pair that doesn't fit the sentence
- GV4 Reversal and continuation signals in depth; tone words (laudatory vs. derisive); words with secondary meanings
- GV5 GRE reading I: short passages; multiple-answer ("select all that apply") items
- GV6 GRE reading II: select-in-passage; paragraph-argument items (the GRE's LR-like questions, mapped to L units)
- GV7 GRE reading III: long passages under time (links to Wednesday P and Friday C)
- GV8+ Timed mixed verbal sets (6–8 items, ~1:00 each), weakest format first; then repair units after each GRE practice test

## GQ · GRE Quant (Tue, Block B)
_Worked → faded → independent. Pen and paper; fractions before decimals; the on-screen calculator is allowed on the GRE, but mental math and estimation are faster for most items. Order may change after the GRE baseline._
- GQ1 Number properties I: integers, odd/even, positive/negative, divisibility rules, primes and prime factorisation
- GQ2 Number properties II: factors and multiples, LCM/GCD, remainders
- GQ3 Exponents and roots: the rules, negative and fractional exponents, simplifying roots
- GQ4 Linear equations and systems; translating word problems into equations
- GQ5 Inequalities and absolute value
- GQ6 Quadratics: factoring, special products, solving
- GQ7 Functions, symbols-as-functions and sequences
- GQ8 Word problems: rates and work, mixtures, interest (links Q4, Q5)
- GQ9 **Quantitative Comparison strategy:** simplify both columns, plug in numbers (try 0, 1, a negative, a fraction), the "D" answer
- GQ10 Lines, angles and triangles: angle rules, the Pythagorean theorem, 30-60-90 and 45-45-90 triangles
- GQ11 Circles, polygons, area, perimeter, volume
- GQ12 Coordinate geometry: slope, lines, distance, simple graphs
- GQ13 Counting and probability, GRE style (links Q9–Q11)
- GQ14 Statistics GRE style: mean/median/mode, range, standard deviation intuition, quartiles and boxplots (links Q13–Q15)
- GQ15 Data interpretation sets (links Q7, Q28)
- GQ16 Answer formats: numeric entry, multiple-answer; when to use the calculator
- GQ17+ Timed mixed quant sets (8–10 items), weakest topic first; repair units after each GRE practice test. In the GRE peak these also take Thursday's Block B.

## WR · Writing (Wed, Block B; full essays on Friday D)
_Feedback uses the official scoring guides: GRE Issue 0–6 (position, reasons and examples, organisation, language); the LSAT Argumentative Writing guidance (engage the perspectives, a clear position, sound reasoning); FSOA memo = clear, concise, recommendation-first; statements of purpose = a specific goal, evidence (Language Wizards, Peace Corps service), fit with the program, no clichés._
- WR1 The GRE Analyze an Issue task: what the prompt asks, the instruction line (it changes the job), what a 6 looks like vs. a 4
- WR2 Thesis: take a position with a qualification ("X, except when Y"); avoid fence-sitting
- WR3 The 5-minute outline: two or three reasons, one example each, one counterargument
- WR4 The body paragraph: claim → reason → specific example (history, politics, economics) → link back to the thesis
- WR5 Counterargument and concession: steelman, then answer (links L33)
- WR6 Intros and conclusions that don't waste time
- WR7 LSAT Argumentative Writing: the format (a debatable question, perspectives, prewriting analysis), how it differs from the GRE Issue
- WR8 Weighing perspectives: criteria, trade-offs, a position that accounts for the strongest opposing view
- WR9 Style and concision: active voice, cutting filler, precise words (vocab), sentence variety (links English usage)
- WR10 FSOA-style memo: bottom line up front, short paragraphs, a recommendation
- WR11+ Rotating timed drills: a 10-minute paragraph to a fresh prompt, then one targeted rewrite of its weakest sentence; an example bank (5–10 go-to historical and political examples he can use in any essay, built from the P and E tracks and the world affairs briefs)
- **WR-A · Application writing (from Jul 15, 2027; every other Wednesday, weekly from Nov):** A1 the statement-of-purpose spine (goal → why now → why this program) · A2 the Language Wizards story as evidence (problem, design, adoption, results) · A3 the Coverdell fellowship statement (500 words max at some schools) · A4 the law personal statement, if law is live · A5 addressing the intermediate macro grade in one or two sentences · A6+ school-specific paragraphs and full revisions

## E · Economics & Systems (Tue, Block A)
**Phase 1: micro and systems foundations**
- E1 Scarcity, opportunity cost, marginal thinking
- E2 Comparative advantage (Ricardo excerpt)
- E3 Supply and demand, equilibrium
- E4 Elasticity
- E5 Price controls, taxes, deadweight loss
- E6 Systems I: stocks and flows (Meadows)
- E7 Systems II: reinforcing and balancing feedback loops, delays
- E8 Externalities and public goods; tragedy of the commons
- E9 Information asymmetry (Akerlof's lemons), principal–agent problems
- E10 Game theory I: prisoner's dilemma, Nash equilibrium
- E11 Game theory II: repeated games, commitment, signalling (Schelling)
- E12 Systems III: archetypes (escalation, shifting the burden, success to the successful), second-order effects, Chesterton's fence

**Phase 2: macro**
- E13 GDP and measurement (real vs. nominal, per capita, PPP) · E14 Inflation and the CPI · E15 Unemployment and labour markets · E16 Money and banking · E17 Central banks and monetary policy (the Fed, rates, QE) · E18 Fiscal policy, deficits and debt · E19 Business cycles and recessions · E20 Growth and institutions (Acemoglu & Robinson) · E21 Bonds and interest rates · E22 Financial crises (2008, Minsky) · E23 Behavioural economics and biases · E24 Systems IV: leverage points (Meadows) · E25 Checkpoint

**Phase 3: international economics and statecraft**
- E26 Trade policy: tariffs, the WTO, trade deficits · E27 Balance of payments · E28 Exchange rates · E29 The dollar and reserve currencies · E30 Bretton Woods, the IMF, the World Bank · E31 Development economics and foreign aid · E32 Sanctions and economic statecraft · E33 Energy and commodity geopolitics · E34 China's economic model · E35 The EU and the euro · E36 Supply chains and "de-risking" · E37 Consulting tools: market sizing, profit tree, unit economics · E38 Checkpoint

**Phase 4:** E39–E50 Current-events economics (analyse one real policy a week), FSOT economics drill sets, repair units

**Phase 5:** lighter (~20 min): one current policy a week, chosen to feed application essays and interviews

## P · Ideas: Philosophy, Political Theory, IR (Wed, Block A)
_Format: 2–6 lines of original text, a plain-English explanation, then 2 reading questions on the excerpt. At least one is a harder type (paragraph or sentence function, an inference with a too-strong distractor, a half-right distractor, or a GRE format such as select-all-that-apply), and he names the trap in each wrong answer. The P track also supplies examples for his essays (WR11 example bank)._

**Phase 1: the canon**
- P1 Socrates (*Apology*): the examined life and the method
- P2 Thucydides, the Melian Dialogue: "the strong do what they can…" (the birth of realism)
- P3 Plato, *Republic*: justice, the Cave
- P4 Aristotle: *Politics* (political animal, regime types) and *Ethics* (virtue, the mean)
- P5 Machiavelli, *The Prince*: better to be feared than loved?
- P6 Hobbes, *Leviathan*: state of nature, the social contract
- P7 Locke, *Second Treatise*: consent, rights, property
- P8 Montesquieu: separation of powers
- P9 Rousseau, *Social Contract*: the general will
- P10 *Federalist* 10 and 51: faction and ambition countering ambition
- P11 Burke, *Reflections*: the conservative disposition
- P12 Kant: the categorical imperative and *Perpetual Peace*

**Phase 2: modern thought**
- P13 Mill, *On Liberty*: the harm principle · P14 Utilitarianism vs. deontology · P15 Tocqueville, *Democracy in America* · P16 Marx and Engels, the *Manifesto* · P17 Weber, *Politics as a Vocation* (the state's monopoly on force; ethics of responsibility) · P18 Hayek, "The Use of Knowledge in Society" · P19 Berlin, *Two Concepts of Liberty* · P20 Arendt: totalitarianism and the banality of evil · P21 Rawls: the veil of ignorance · P22 Nozick: entitlement theory · P23 King, *Letter from Birmingham Jail* · P24 Knowledge: Hume's problem of induction, Popper's falsifiability · P25 Checkpoint

**Phase 3: IR and diplomacy**
- P26 Morgenthau: classical realism · P27 Waltz: structural realism and the security dilemma · P28 Keohane: liberal institutionalism · P29 The democratic peace · P30 Wendt: "anarchy is what states make of it" · P31 Kennan's Long Telegram and containment · P32 Nye: soft power and public diplomacy · P33 Fukuyama vs. Huntington · P34 Just war theory · P35 Sovereignty, Westphalia, R2P · P36 Mead's four traditions of US foreign policy (Hamiltonian, Wilsonian, Jeffersonian, Jacksonian) · P37 Diplomatic craft (Nicolson, Kissinger) · P38 Checkpoint

**Phase 4:** P39–P50 Philosophy of law (Hart vs. natural law), nationalism (Anderson), human rights (the UDHR), live debates (rules-based order, AI governance, climate justice), each run as a timed reading passage

**Phase 5:** lighter (~20 min): GRE-format reading passages on live policy debates; examples for the statements

## Q · Quant: Math & Statistics (Thu, Block A)
_Worked example, then a faded example, then one on his own. Mental math first, pen and paper, fractions before decimals. GRE algebra and geometry live in GQ (Tuesday Block B); this track covers numeracy, probability, statistics and data, now tilted toward GRE data interpretation and Quantitative Comparison formats where they fit._

**Phase 1: numeracy** (Q1–Q3 done; Q4 next)
- Q1 Fractions ↔ decimals ↔ percents; mental-math shortcuts
- Q2 Percent change; percentage points vs. percent
- Q3 Ratios and proportions
- Q4 Rates and averages (weighted averages)
- Q5 Exponents and growth: compounding, the rule of 72
- Q6 Linear equations and word problems (compress if GQ4 is already done)
- Q7 Reading charts and tables (FSOT and GRE data interpretation)
- Q8 Estimation and Fermi problems (consulting)
- Q9 Counting basics
- Q10 Probability rules: and / or, independence
- Q11 Conditional probability
- Q12 Bayes and the base-rate fallacy (links to L34)

**Phase 2: statistics**
- Q13 Mean, median, mode; when each misleads · Q14 Spread and standard deviation · Q15 Normal distribution, z-scores, percentiles · Q16 Sampling and survey bias · Q17 Correlation and regression intuition · Q18 Significance, p-values, confidence intervals (intuition only) · Q19 Expected value and decision trees · Q20 Statistical traps (Simpson's paradox, survivorship bias, regression to the mean) · Q21 Index numbers, real vs. nominal, per capita · Q22 Interpreting a study's claims (bridges to LR) · Q23–Q24 Mixed FSOT and GRE math sets · Q25 Checkpoint

**Phase 3: applied**
- Q26 CAGR and growth comparisons · Q27 Break-even, margins, unit economics · Q28 Data interpretation: multi-chart problems · Q29 Probability under time pressure · Q30–Q37 Speed drills rotating by weakest topic (FSOT math sets in the FSOT push) · Q38 Checkpoint

**Phase 4:** Q39–Q50 Timed GRE-style quant sections and FSOT-style math sets, repair units (Q trims to ~20 min on Thursdays in the LSAT peak)

**Phase 5:** Q51+ Timed GRE quant sections only, weakest topic first, until the GRE

## Maintenance threads (cards, drills and Friday B; no core time unless weak)
- **US government, history, society:** Constitution structure, branches, key amendments, landmark cases, major eras. A strength, so maintain only (ramped up in the FSOT push).
- **World history and geography:** regions, capitals and chokepoints, post-1945 order, decolonisation, Cold War, regional conflicts. Weighted toward political topics; also feeds the essay example bank.
- **English usage:** subject–verb agreement, modifiers, parallelism, pronoun reference, punctuation, concision. Serves the FSOT and essay style (WR9).
- **Vocabulary (V track):** 2–3 words per Mon–Thu lesson from Theo's benchmark list in `05-vocab.md`, then new words at the same level. Taught in context, used in the explain-back, reviewed as V cards in their own slot (max 3 per lesson; the cards live in the prep-srs repo). Monday GV items use these words.

## Adaptation rules
- A card missed twice becomes a 5-minute mini-lesson in the next core slot for that track. (V cards: a 30-second reteach with a new example instead.) `srs.py show` gives a card's full history.
- Two lessons in a row under 50% in a track or block: slow down and add a repair unit. Two in a row above 85%: compress and skip ahead.
- After every full practice test (LSAT or GRE): build the error log, compare against the previous test of that kind, and re-rank the units (L for the LSAT; GQ and GV for the GRE). A type that drops to 1 miss or fewer moves back to its normal place; a type that stays weak gets a second unit or a Friday A set of its own.
- After the GRE baseline: if quant is already strong (roughly 160+), compress GQ1–GQ8 into fewer weeks and spend the time on GQ9–GQ15; if weak, keep the order and add worked examples.
- LSAT LR practice items must be at real Level 3–4 difficulty. If he gets above 85% on them two weeks in a row, make them harder; below 50% two weeks in a row, add a worked example before the independent item.
- Essays: if a full essay scores 4 or below on the GRE scale twice in a row, the next two WR blocks repeat the weakest rubric area.
- **When a test date is booked or moves:** update its row in `07` (Due, Heads-up −14 d, Last call −2 d) and shift the matching phase window (FSOT push, LSAT peak, GRE peak) with it.
- **Gate 1 (Jan 15, 2027):** if law is dropped, keep the LSAT as the anchor score but skip the law personal statement (WR-A4) and JD rows in `07` (mark them "dropped"). **Gate 2 (Mar 31, 2027):** if the GRE is dropped, GQ/GV time goes to LSAT and FSOT work and the GRE rows in `07` are marked "dropped". If the FSOT is dropped, skip the FSOT push.
