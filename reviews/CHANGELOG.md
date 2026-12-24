# Changes

## 2027.5.1 (2026-12-24)

No slide, lab, data, outcome or question changed.

- The audience line now opens with "Practitioners", the word the Academy uses for people who do, or are training to do, the hands-on work of a field. It said "Specialists". Who the course is for has not changed.

## 2027.5.0 (2026-12-22)

No outcome, slide id, checkpoint key, practice question, lab result or figure changed.

- Day 4: results of Labs 4.1 and 4.2 now come after the lab. `tier-twelve` and `tier-disagreement` follow Lab 4.1, and `change-six-gates` follows Lab 4.2. `evidence-matrix` shows the office's draft with its last two rows open; the completed rows are on the new slide `evidence-matrix-complete`, after Lab 4.2. `evidence-four-rules` no longer says which rules the risk team's draft breaks, because Lab 4.2 asks for it. The notes of these slides and of `change-provider` follow the new order.
- All four days: other slides that gave the finished answer to a lab task now follow their lab, in the same order as before.
  - Day 1: `two-intervals-agree`, `report-with-interval` (Lab 1.1); `deff-all-configs` (1.2); `within-between-split`, `se-by-k` (1.3); `safety-line` (1.4).
  - Day 2: `four-widths`, `three-verdicts`, `decision-note` (2.1); `separated-pairs`, `plausible-ranks`, `rank-bootstrap` (2.2); `simulated-power`, `budget-result`, `plan-over-budget`, `sizing-plan` (2.3); `correction-point`, `corrected-table` (2.4). `paired-code` no longer prints its results.
  - Day 3: `safety-arabic-misses`, `safety-exact-bounds`, `safety-discordant`, `safety-rule-of-three` (3.1); `overlap-effect`, `equal-budgets`, `audit-memo` (3.2); `criteria-assistant-verdict`, `criteria-english-loss`, `criteria-slice-screen` (3.3); `backtest-verdicts`, `backtest-two-incidents`, `backtest-thin-evidence`, `backtest-v1-to-v2` (3.4).
  - Day 4: `inventory-gaps` (4.1); `evidence-second-reviewer`, `change-exception` (4.2); `scorecard-grader-correction`, `scorecard-cost-per-correct` (4.3); `board-derived-numbers`, `board-grader-challenge` (4.4). `board-number-trace` no longer prints its result. The terms these slides defined are now defined before the lab: capability and regression evidence on `inventory-first`, exception and compensating control on `change-gate-rule`.
  - Slides that teach a term, a formula or a rule the lab uses stay before it. The notes follow the new order.
- Two methods that had moved behind their lab are taught before it again, each on a short new slide with an invented example: `rank-rule` (Day 2, the plausible ranks of Lab 2.2) and `safety-same-prompts` (Day 3, McNemar's exact test of Lab 3.1). The slides after the lab keep the results.
- Lab 1.4 gives Wilson's formula, which its first exercise asks for. The exercise, its answer and every result are the same.
- Notes: the trainer keeps five to ten minutes of each session for the slides after the lab. Pairs write a safety sentence after Lab 3.1 and swap sizing plans after Lab 2.3. Before a lab, `safety-scorer-rules`, `check-backtest-call` and `change-provider` no longer give a result of it. A few captions are shorter, to keep each day within its length.
- `labs/prepare_release.py`: two equal numbers, "2" and "2.0", could change places in `data/reference/d4_4.json` from one build to the next. The order is now fixed and is the one already published, so no file changes.

## 2027.4.0 (2026-12-20)

The course promises only what it has. No topic, lab, data, outcome or answer changes.

- Removed: the supervised check, which had no paper in the course, and its slide `supervised-check` in the capstone deck. Its 20% of the marks goes to the other two parts in proportion: the capstone repository is now 75% (was 60%) and the live review 25% (was 20%). The points inside the rubric are unchanged.
- Changed: passing is 70% overall and at least 60% on the capstone rubric. The second floor, 60% on the supervised check, goes with the check. AI stays off for the first standard error, done by hand.
- Changed: the half hour of the check on the capstone day goes to questions on the rubric and the challenge.
- Replaced: "guided pre-work" and its entry quiz, which had no file, with a short list in the README of what to revise before Day 1.

## 2027.3.1 (2026-12-20)

Corrections after a check of the course's figures against full runs of the labs. No key, score or lab computation changed.

- Day 1: heritage-area questions in Arabic are 37 (was 38). The simulated Wald coverage in the notes is 87.1% (was 86.5%). The standard error from documents is about 43% larger (was 40%). Lab 1.2 has four to nine questions per document (was four to eleven). In Lab 1.4 the two priors move the lower end by 1 to 3 points (was "only in the third decimal").
- Day 2: for C, the grader correction lowers the Arabic rate more than four times as much as the English one (was "four times"). The worked plan for C against D is dated 1 October 2026, before the results (was 15 November). Option D of the checkpoint `check-paired` is reworded so that only the key can be defended.
- Day 3: Lab 3.3 names four blocking checks (was three).
- Day 4: the inspection-priority model was retrained four times since its June regression run (was three). The notes of `review-day3` no longer say that a wider margin would have passed the two incidents.
- Practice bank: option C of the cost-per-correct-answer item is reworded so that only the key can be defended. Three notes on wrong options, in the standard error and Holm items, now describe the mistake that leads to each option.
- The lab README says that the data generators write the same values on every run, not the same bytes: the order of two equal numbers in one reference file can change.

## 2027.3.0 (2026-12-20)

The slides are easier to follow in the room. Day 1 opens with a course map and a one-slide refresher. Every new term is defined in one line before a slide uses it, short recaps sit just before they are needed, and most content slides build in steps so that the room can answer before the slide does. The notes say what each press shows and what to ask. The checkpoints, the practice bank, the lab code and the measured numbers are unchanged. One derived figure is corrected: without pairing, the three-point gain needs 5,982 questions per configuration (was 5,826), using each score's own design effect. Also, four text passages in Labs 3.3, 3.4 and 4.4 no longer assume another course.

## 2027.2.0 (2026-12-15)

DS-403 becomes one shared course on the AI Engineering and Data Science paths. It keeps the statistics of evaluations and adds what a release decision needs: automated safety scoring, release criteria and their back-test, evaluation programmes, scorecards and the briefing of a release board.

- Case names: the case organisation is described instead of named ("a regional building-permits authority", short form "the authority"), and its assistant is "the question assistant" («المساعد» in the Arabic safety questions; "Question assistant" in the programme records, `ASSISTANT-WEB` in the IT asset list). The lab helper module is now `labs/permits.py`; the slide `criteria-watad-verdict` is now `criteria-assistant-verdict`. Data regenerated with the same seeds: only these strings changed.
- Title: "Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes" («تقييم أنظمة الذكاء الاصطناعي: الإحصاء ومعايير الإطلاق وبرامج التقييم»). Badge name "AI Engineering and Data Science", level Expert; the track stays Data Science.
- Prerequisites: AE-303 on the AI Engineering path, or DS-302 and DS-305 on the Data Science path. The audience names both AI engineers and data scientists.
- Day 1, session 4: "Plan before results" becomes "Small sets and exact intervals" (the slides of the former Day 3, sessions 1 and 2: coverage by simulation, Wilson, Jeffreys and Clopper-Pearson intervals, Beta posteriors, the safety line). Pre-registration is taught in DS-205; its one remaining slide is `plan-recall` in Day 2, session 1. Removed `forking-paths`, `false-wins-simulated`, `what-plan-fixes`, `minimum-effect`, `decision-rule`, `commit-plan`, `check-plan`; removed `compare-small`. Lab 1.4 replaced: `D1_4_small_sets` (coverage grid and the safety set).
- Day 2, session 3: "Sizing an evaluation" and "Spending the budget" merge into "Sizing an evaluation within a budget". New slide `plan-over-budget`: the plan for three points costs SAR 6,672 against SAR 6,000. Removed `grader-in-budget`, `clusters-in-budget`, `check-budget`. Lab 2.3 replaced: `D2_3_size_within_budget`.
- Day 2, session 4: "Correcting for grader error" (the former Day 3, sessions 3 and 4, merged). Removed `unequal-error`, `more-labels`, `check-grader` (their points moved into speaker notes). Lab 2.4 replaced: `D2_4_correct_grader_error`.
- Day 3 is now "Safety, contamination and release criteria":
  - session 1, new: "Safety scoring on a fixed prompt set" (a frozen 200-prompt set, a rule-based scorer checked against a human audit by language, exact bounds, a paired comparison of C and D). Lab 3.1 `D3_1_safety_prompt_set`.
  - session 2: "Contamination and unequal budgets" moves from Day 4 and gains `public-benchmarks` (wrong keys, exposure, saturation) and `audit-memo` (a recall of DS-305's claim classes). Removed `saturation`. Lab 4.1 becomes Lab 3.2, `D3_2_contamination_budgets`.
  - session 3, new: "Release criteria" (blocking and advisory checks, non-inferiority on a paired interval, a safety floor, slice flags). Lab 3.3 `D3_3_release_criteria`.
  - session 4, new: "Back-testing release criteria" (criteria v1 on eight past releases, an A/A noise floor, criteria v2). Lab 3.4 `D3_4_backtest`.
- Day 4 is now "Evaluation programmes and the release board": "Inventory and risk tiers", "Evidence by tier and change classes", "Scorecards with uncertainty" and "Briefing a release board", with Labs `D4_1_inventory_tiers`, `D4_2_evidence_change_classes`, `D4_3_scorecard` and `D4_4_board_briefing`. The national likelihood and impact scales are recalled from FN-106. Removed the sessions "Auditing a report" (classing claims is taught in DS-305), "Slicing by language" and "A reporting standard" (both folded into the scorecard).
- Outcomes: LO2 and LO3 widened (many configurations; the plan's cost); LO5 adds safety scoring on a fixed prompt set; LO6 is now release criteria and their back-test; new LO7 (a risk-tiered evaluation programme) and LO8 (a scorecard and a briefing to the release board).
- Labs: two new generators, `prepare_release.py` and `prepare_programme.py`, and two helper modules, `release.py` and `programme.py`. `_tools/make_reference.py` now writes only the references of Labs 1.1 to 2.4 and 3.2; the other references come from the two generators. Earlier data are unchanged. The worked plan `data/reference/plan_C_vs_D.json` states the decision rule the slides use.
- Practice bank: 36 items, 27 of them exam-length. 14 added for the new sessions (two "choose TWO"); 13 rewritten at exam length; 11 removed (pre-registration, the claim classes, the language gap and the reporting standard); the rest re-tagged to their new sessions.
- Capstone: an evaluation report and a release recommendation. The plan carries the release criteria, the logs include an A/A run of the baseline, and the repository adds the tier, the evidence it requires and a one-page scorecard; the review opens with a five-minute briefing. New rubric: uncertainty and comparison 25, sizing and grader correction 20, release criteria and noise floor 20, tier, evidence and scorecard 20, briefing and reproducibility 15.
- Sources: added the references of the new sessions (non-inferiority trials, the A/A test, the NIST AI RMF, the ML Test Score, hidden technical debt, HarmBench, MMLU-Redux, zero numerators, McNemar, Clopper and Pearson, Rogan and Gladen, the personal data law and its transfer regulation).
- Independent review fixes: Day 3, session 4 gains `backtest-thin-evidence` (exact intervals for what eight releases can show about the criteria: 2 of 2 incidents stopped, 16% to 100%; 1 of 5 harmless changes blocked, 1% to 72%). The transfer regulation is cited as version 2.0, August 2024. The entry skill "has logged a language model's outputs through an API" becomes "reads item-level logs of a language model's answers", since the labs call no model. Eleven practice items reworded after blind solving: the coverage item's reason fits all four figures; the tool-change item states the gate rule; the exception item's key names an owner; the briefing item says the board checks each number against the card; the safety-floor key no longer repeats the new-failure cap of the safety item; "separated" becomes "significantly different"; the zero-failure item asks for a one-sided bound; the false-block item states how the office scores a block; the pooled re-run is pre-registered. No key changed.
