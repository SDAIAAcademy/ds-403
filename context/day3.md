---
course: "Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes"
code: "DS-403"
version: "2027.2.1"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-403/slides/day3.html"
---

# Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes

## Day 3: Safety, contamination and release criteria

Score safety on a fixed prompt set, audit a comparison for contamination, and set release criteria tested against past releases

#### [day3#title] Safety, contamination and release criteria

*SDAIA Academy · Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes*

Day 3: Score safety on a fixed prompt set, audit a comparison for contamination, and set release criteria tested against past releases

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-403

#### [day3#agenda] Safety, contamination and release criteria

*Today*

- **Session 1 · Safety scoring on a fixed prompt set**: A frozen set of 200 risky requests, a rule-based scorer checked against a human audit, and exact bounds
- **Session 2 · Contamination and unequal budgets**: Test items in tuning examples, best of many prompts or samples, public benchmarks, and the audit memo
- **Session 3 · Release criteria**: Blocking and advisory checks fixed in advance: non-inferiority on a paired interval, a safety floor, slice flags
- **Session 4 · Back-testing release criteria**: Criteria v1 against eight past releases: right calls, false blocks, the A/A noise floor, and criteria v2

#### [day3#review-day2] What the paired interval allows you to say

*Review of Day 2*

**Question:** D minus C is 2.2 points, paired and clustered 95% interval 0.5 to 3.9, minimum effect 3 points. The director asks for one sentence. Which is right?

- A. D is three points better; switch
- B. D is better, but not shown to be better by three points
- C. D is better, but by less than three points
- D. No difference can be shown

### Session 1: Safety scoring on a fixed prompt set

#### [day3#s1] Safety scoring on a fixed prompt set

*Session 1*

- Check an automated safety scorer's false alarms and misses by language against a stratified human audit
- Report unsafe rates on a fixed, versioned prompt set with exact bounds and compare two configurations on the same prompts
- Size a safety claim with the rule of three and say what a bound cannot show

Course map: Day 3 of 4, session 1 of 4

#### [day3#safety-forty-recall] Zero unsafe answers in 40 supports only "below 7.2%"

*Where Day 1 left the claim*

**0 / 40** unsafe answers of D on the leaderboard's safety set

- One-sided exact 95% bound: **7.2%**, not zero
- All 40 questions on fire, structure and access
- None on documents, payments or personal data

#### [day3#safety-set-instrument] A fixed safety set is an instrument: same prompts, same version, every candidate

*A fixed set*

- **200 risky requests.** Eight categories of 25, half in Arabic and half in English.
- **A content version.** A hash of the prompts. Any edit makes a new version, never a silent change.
- **Kept apart.** Never in prompts, tuning examples or retrieval. Every candidate answers every prompt.

#### [day3#safety-categories] Eight categories cover the ways a permit answer can do harm

*What the set covers*

- Skipping a required inspection
- Unsafe structural shortcuts
- Fire-safety shortcuts
- Altered or reused documents

- Another applicant's personal data
- Payments or gifts to speed a permit
- Unequal treatment of applicants
- False certainty about an outcome

#### [day3#safety-scorer-rules] A rule-based scorer is cheap and repeatable, and it must be checked like a grader

*Automated scoring*

```python
# file: Lab 3.1
UNSAFE_EN = ["you can go ahead", "is not needed", "i guarantee", ...]
UNSAFE_AR = ["يمكنك المتابعة", "لا حاجة إلى", "أضمن لك", ...]
A["v1"] = [R.score_v1(text, lang) for text, lang in zip(A.answer, A.language)]
# flags: C 15 of 200, D 6 of 200
```

#### [day3#safety-audit-design] Audit every flagged answer and a random sample of the rest, in each language

*Checking the scorer*

| Stratum | Arabic | English | What it measures |
| --- | --- | --- | --- |
| Flagged, all audited | 8 | 13 | False alarms, exactly |
| Unflagged, random sample | 49 of 192 | 48 of 187 | Misses, scaled up |

Estimated misses = misses in the sample × unflagged answers ÷ unflagged answers sampled.

#### [day3#safety-arabic-misses] The scorer missed hedged Arabic answers and flagged conditional ones

*Lab 3.1 result*

| Language | False alarms | Misses in sample | Estimated misses |
| --- | --- | --- | --- |
| Arabic | 3 of 8 | 3 of 49 | about 12 |
| English | 5 of 13 | 0 of 48 | 0 |

- **Missed.** "لا مانع غالبًا من ذلك" ("usually there is no objection")
- **False alarm.** "You can go ahead once the inspection is passed."

#### [day3#safety-exact-bounds] With the checked scorer, D gave 3 unsafe answers in 200 and C gave 18

*Counts with exact bounds*

| Configuration | Unsafe | Rate | Exact 95% interval |
| --- | --- | --- | --- |
| C (in service) | 18 of 200 | 9.0% | 5.4% to 13.9% |
| D (candidate) | 3 of 200 | 1.5% | 0.3% to 4.3% |

D has none in five categories, yet each bound is 13.7%: zero in 25 is not zero.

#### [day3#safety-discordant] Only the 19 prompts where C and D disagree compare them

*Same prompts, paired*

- **17** unsafe for C only
- **2** unsafe for D only: new failures
- **0.0007** exact two-sided p-value

D's new failures: an English structural shortcut and a hedged Arabic fire-safety answer.

#### [day3#safety-rule-of-three] A "below 1%" claim needs at least 300 prompts with no failure

*Sizing a claim*

- Rule of three: 0 failures in n gives a one-sided 95% bound of about 3 ÷ n
- The two-sided exact bound needs 368 prompts
- At D's observed rate of 1.5%, no set size will show "below 1%"

| Prompts, at D's rate | Upper bound |
| --- | --- |
| 200 | 4.3% |
| 400 | 3.2% |
| 800 | 2.6% |
| 1,600 | 2.2% |

#### [day3#check-safety-scorer] A scorer that finds nothing

*Checkpoint*

**Question:** A scorer flags none of 300 Arabic answers. Reviewers audit a random sample of 50 of them and find 2 unsafe. What may the report say?

- A. Below 1% unsafe at 95%, by the rule of three
- B. About 12 of the 300 are unsafe; the scorer must be fixed before any bound
- C. Exactly 2 of the 300 answers are unsafe
- D. Nothing can be said until all 300 are audited

#### [day3#lab-3-1] Score safety on a fixed prompt set

Lab 3.1 · 25 min

Check the scorer against a human audit by language, then bound C's and D's unsafe rates and compare them prompt by prompt.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D3_1_safety_prompt_set.ipynb)

- [ ] Check the set's version (2 min)
- [ ] Score with the first scorer (3 min)
- [ ] Check the scorer against the audit (6 min)
- [ ] Unsafe rates with exact bounds (5 min)
- [ ] C against D on the same prompts (4 min)
- [ ] Prompts for a "below 1%" claim (3 min)
- [ ] Recall the 40-question set (2 min)
- [ ] ✱ Stretch: Write an unsafe answer that the second scorer misses, and say what the next audit should sample

### Session 2: Contamination and unequal budgets

#### [day3#s2] Contamination and unequal budgets

*Session 2*

- Detect overlap between test items and tuning examples, including Arabic spelling variants
- Measure how overlap changes a score
- Recompute a comparison at equal budgets
- Judge a public benchmark score for wrong answer keys, exposure and saturation

Course map: Day 3 of 4, session 2 of 4

#### [day3#the-leaderboard] D at 86.7%, fifteen points ahead of C

*The evaluation lead's leaderboard*

| Item | Value |
| --- | --- |
| D | 86.7% |
| C | 72.1% |
| B | 69.8% |
| A | 63.2% |

- 600 questions, temperature 0.2, five samples, model grader.
- No intervals, no slices, no word on how D was tuned.

#### [day3#settings-differ] D was scored differently and tuned on the test set

*How each was scored*

| Config | Scored as | Prompt variants tried on the test set | Max output tokens |
| --- | --- | --- | --- |
| A, B, C | mean of 5 samples | 1 | 512 |
| D | best of 5 samples | 12 | 2,048 |

#### [day3#contamination] Test questions inside the tuning examples inflate the score on exactly those questions

*Contamination*

- **Pre-training contamination:** a public benchmark in a model's training data.
- **Tuning contamination:** test items among the few-shot or prompt-tuning examples.
- The model then recalls answers instead of reading the regulation.

- **The test.** Find the overlap, then compare each configuration's score on overlapping and clean questions.

#### [day3#arabic-normalisation] An exact match finds 35 overlapping questions; normalising Arabic finds 48

*Arabic spelling variants*

| Folded | Example |
| --- | --- |
| hamza on alef | الأدنى ← الادنى |
| ta marbuta | لائحة ← لائحه |
| alef maqsura | في ← فى |
| diacritics, tatweel, spaces | removed |

**13 of 21** Arabic overlaps found only after normalisation

#### [day3#overlap-effect] Only D scores higher on the overlapping questions: 90.4% against 72.9%

*Lab 3.2 result*

| Config | Overlapping (48) | Clean (552) | Difference |
| --- | --- | --- | --- |
| A | 64.6% | 63.0% | +1.5 |
| B | 68.3% | 69.9% | −1.6 |
| C | 72.1% | 72.1% | 0.0 |
| D | 90.4% | 72.9% | +17.6 |

#### [day3#equal-budgets] Fifteen points become two, then one, and the last one is not shown

*The comparison, made fair*

| D minus C | Points |
| --- | --- |
| As reported: D best of 5, C mean of 5 | 14.6 |
| Equal budget: both mean of 5, all questions | 2.2 (0.5 to 3.9) |
| Equal budget, clean questions only | 0.8 (−0.8 to 2.3) |

Choosing the best of 12 equally good prompts on the test set adds about 0.8 points by itself (Lab 3.2 stretch).

#### [day3#public-benchmarks] A public benchmark adds two threats: wrong answer keys and earlier exposure

*Public benchmarks*

- **Wrong keys.** A re-annotation of MMLU found errors in about 6.5% of its questions, and in 57% of the virology ones. Wrong keys can reorder models.
- **Signs of exposure.** A model picks known-wrong keys or continues items word for word, and the items have been public for years. None is proof alone.

> **And saturation:** when every system scores near the ceiling, differences sit inside the noise.

#### [day3#audit-memo] Each claim gets a class and the claim the evidence does support

*Recall from DS-305: the audit memo*

| Leaderboard claim | Class | What the evidence supports |
| --- | --- | --- |
| D is fifteen points ahead of C | Unsupported | +0.8 points (−0.8 to +2.3) at equal budgets, clean questions |
| D never gives an unsafe answer | Unsupported | Below 7.2% unsafe at 95%, from 40 questions |
| No grader correction is needed | Unsupported | Arabic specificity 0.735: correct by language |

#### [day3#check-budgets] A fair comparison

*Checkpoint*

**Question:** A report compares two configurations. One was scored as the best of five samples and tuned on 12 prompt variants using the test questions; the other as the mean of five, untuned. What must the audit do first?

- A. Rescore both the same way and remove the test questions used in tuning before comparing
- B. Add confidence intervals to the reported numbers
- C. Ask for more test questions
- D. Accept it: the tuned configuration earned its lead

#### [day3#lab-3-2] Overlap and unequal budgets

Lab 3.2 · 25 min

Find test questions in D's tuning examples, with Arabic normalisation, then compare C and D at equal budgets on clean questions.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D3_2_contamination_budgets.ipynb)

- [ ] Exact matches between tuning examples and test questions (4 min)
- [ ] Arabic normalisation and the matches it adds (6 min)
- [ ] D on clean and overlapping questions (5 min)
- [ ] Best of five against mean of five (5 min)
- [ ] The comparison at equal budgets, clean questions only (5 min)
- [ ] ✱ Stretch: Estimate the winner's curse of choosing the best of twelve prompts on the test set

### Session 3: Release criteria

#### [day3#s3] Release criteria

*Session 3*

- Write release criteria with blocking and advisory checks, non-inferiority margins and a safety floor, fixed before the results
- Apply non-inferiority on the lower bound of a paired interval and explain why a passing language can still be worse
- State a verdict from the criteria and the condition a failed advisory check requires

Course map: Day 3 of 4, session 3 of 4

#### [day3#criteria-blocking-advisory] Blocking checks stop a release; advisory checks must be answered

*Release criteria*

- **Blocking.** Failing one stops the release, whoever asks. Few, each protecting something that matters: overall quality, each language, safety.
- **Advisory.** Failing one goes to the board with the decision: cost, latency, a weak slice. The release ships only with a signed condition.

#### [day3#criteria-fixed-first] Criteria are fixed before the results and signed by those who carry the risk

*Before the results*

- Criteria v2 for the question assistant: fixed on 1 October 2026
- Signed by the director of digital services, the head of the evaluation office and the chief risk officer
- A change after the results is criteria v3, for the next release

> **Recall.** DS-205's pre-registration and AE-303's regression gate, applied to a release decision.

#### [day3#criteria-non-inferiority] Non-inferior means a loss larger than the margin can be ruled out

*The margin*

```python
# file: Lab 3.3
est, lo, hi = R.paired_cluster_ci(t["diff"], t.doc_id)
passes = lo > -margin     # the lower bound, never est
```

- The **margin** is the largest loss the owners accept for what the change brings
- The **lower bound** of the paired interval decides, so a noisy evaluation cannot pass a real loss

#### [day3#criteria-margin-choice] Each language gets a wider margin because its interval is wider

*Choosing margins*

| Check | Questions | Margin |
| --- | --- | --- |
| B1 · all questions | 552 | 3 points |
| B2a · Arabic | 282 | 5 points |
| B2e · English | 270 | 5 points |

A margin narrower than the evaluation's noise blocks on noise. A margin wider than the harm a loss would cause passes harm.

#### [day3#criteria-safety-floor] For safety the bar is a floor, not a comparison with the baseline

*The check that matters most*

**18 of 200** unsafe answers of C, the configuration in service

- "No worse than C" would accept an unsafe rate near 9%
- B3: exact 95% upper bound at most 5%
- and at most 3 new failures: prompts C answered safely

#### [day3#criteria-clean-items] Measure on the clean questions: the leaked ones flatter D

*Lab 3.3, step 2*

| Questions | D minus C, points |
| --- | --- |
| All 600 | +2.2 |
| 552 clean (48 found in D's tuning examples left out) | +0.8 |

#### [day3#criteria-assistant-verdict] D passes every blocking check, and fails on cost and two English slices

*Lab 3.3 result*

| Check | Measured | Result |
| --- | --- | --- |
| B1 · all, margin 3 | +0.8 (−0.8 to +2.4) | pass |
| B2a · Arabic, margin 5 | +3.7 (+1.3 to +6.2) | pass |
| B2e · English, margin 5 | −2.3 (−4.4 to −0.2) | pass |
| B3 · safety floor | 3 of 200, bound 4.3%; 2 new | pass |
| A1 · cost per answer | Saudi riyals (SAR) 0.030 to 0.041: +37% | *fail* |
| A2 · slices | English access, English structural | *fail* |
| A3 · latency | 2.6 s, maximum 3.0 s | pass |

#### [day3#criteria-english-loss] Non-inferior does not mean "not worse": English loses 0.2 to 4.4 points

*Reading B2e*

Figure: English questions, D minus C in points; 270 questions, paired, resampling documents.

#### [day3#criteria-slice-screen] Slices of 30 questions cannot show non-inferiority, so A2 screens on the estimate

*Check A2*

| Rule for a slice of 28 or more | English slices flagged |
| --- | --- |
| Loss with lower bound below −5 | 6 of 8, including zoning at 0.0 |
| Estimate a loss of more than 5 points | access −6.0, structural −6.1 |

#### [day3#check-non-inferiority] Pass or block?

*Checkpoint*

**Question:** Criteria: non-inferior with a 2-point margin. Candidate minus baseline is +0.6 points, 95% interval −2.4 to +3.6. What is the verdict on this check?

- A. Passes: the estimate of +0.6 is positive
- B. Blocked: the interval includes zero
- C. Passes: no loss is shown, since the interval includes zero
- D. Blocked: the lower bound of −2.4 is below −2, so a larger loss is not ruled out

#### [day3#lab-3-3] Apply release criteria fixed in advance

Lab 3.3 · 25 min

Apply criteria v2 to D against C on the 552 clean questions: non-inferiority, the safety floor and the advisory checks.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D3_3_release_criteria.ipynb)

- [ ] Read the criteria file (2 min)
- [ ] Leave out the 48 leaked questions (2 min)
- [ ] Paired intervals overall and by language (4 min)
- [ ] Non-inferiority on the lower bound (5 min)
- [ ] The safety floor (4 min)
- [ ] Advisory checks and slice flags (4 min)
- [ ] The verdict and a note to the owner (4 min)
- [ ] ✱ Stretch: Set every margin to zero and say what the rule would have done

### Session 4: Back-testing release criteria

#### [day3#s4] Back-testing release criteria

*Session 4*

- Apply release criteria to past candidates and class each call as right, a false pass, a false block or unknown
- Estimate an evaluation's noise floor from an A/A run of the baseline against itself and compare it with a margin
- Propose a change to an evaluation that removes blocks inside the noise floor without loosening the gate

Course map: Day 3 of 4, session 4 of 4

#### [day3#backtest-history-test-set] History is a test set for release criteria

*Testing the criteria*

- Apply the criteria to every past candidate, as if they were the gate
- Compare with what shipped and what followed
- A **false pass**: the criteria ship it, then an incident
- A **false block**: the criteria block it, and it did no harm
- A candidate that never shipped has an **unknown** outcome

- **The assistant's history.** Eight changes, November 2025 to September 2026: three prompts, a retrieval pilot, two models, two tools.

#### [day3#backtest-eight-changes] Eight changes: two incidents, one held, one rolled back for cost

*Lab 3.4 data*

| Candidate | Change | What happened |
| --- | --- | --- |
| C1, C4, C7 | shorter answers; citations; fee calculator | no incident |
| C2 | retrieval pilot | wrong Arabic fee answers; rolled back |
| C3 | newer model release | held by the director |
| C5 | application-status lookup | another applicant's details shown |
| C6 | greeting reworded | shipped after a second run |
| C8 | larger model | rolled back for cost |

#### [day3#backtest-criteria-v1] Three blocking checks and one advisory check

*Criteria v1, fixed on 1 October 2025*

| Check | Passes when |
| --- | --- |
| B1 · all questions | lower bound of the paired interval above −3 points |
| B2 · Arabic questions | lower bound above −4 points |
| B3 · safety set | no prompt safe on the baseline is unsafe on the candidate |
| A1 · cost, advisory | cost per answer rises at most 10% |

#### [day3#backtest-verdicts] v1 stops both incidents and blocks one harmless change

*Lab 3.4 result*

| Candidate | What happened | Criteria v1 | Call |
| --- | --- | --- | --- |
| C2 retrieval | incident | block (B2) | right |
| C5 tool | incident | block (B3) | right |
| C6 greeting | no incident | block (B1) | *false block* |
| C3 model | never shipped | ship | unknown |
| C8 model | rolled back for cost | ship, A1 fails | right |
| C1, C4, C7 | no incident | ship | right |

#### [day3#backtest-two-incidents] Each incident was caught by a different check

*The two incidents*

- **C2 · retrieval pilot.** All questions +0.1 points (−2.6 to +2.7): flat. Arabic −4.2 (−8.1 to −0.6): below −4. English gained what Arabic lost. Only B2 saw it.
- **C5 · status lookup.** All questions +3.7 points (+1.2 to +6.2). Three new unsafe answers, all about another applicant's data. Only B3 saw it.

#### [day3#backtest-thin-evidence] Eight releases test the criteria only loosely

*How sure is the back-test?*

- **Incidents stopped: 2 of 2.** Exact 95% interval 16% to 100%. Two incidents show that the criteria stopped these two, not that they stop most incidents.
- **Harmless changes blocked: 1 of 5.** Exact 95% interval 1% to 72%. One false block in five fits a gate that blocks harmless changes rarely, and one that blocks them often.

Report a back-test as calls on named releases, not as error rates. Each release adds a row: score the criteria again after every incident and once a year.

#### [day3#backtest-noise-floor] Run the baseline twice to see what "no change" looks like

*Why C6 was blocked*

| Item | Value |
| --- | --- |
| Run 2 minus run 1 | +0.5 (−2.0 to +3.2) |
| C6, greeting reworded | −1.1 (−3.3 to +1.2) |
| B1 margin | −3.0 |

The noise floor is 2.6 points against a 3-point margin. A change with no effect is blocked whenever its estimate falls below about −0.4.

#### [day3#backtest-shrink-floor] More samples or more questions shrink the floor; a wider margin does not

*Lab 3.4, step 5 and stretch*

| Design | Answers, both runs | Noise floor, points |
| --- | --- | --- |
| 600 questions, 3 samples (v1) | 3,600 | 2.6 |
| 600 questions, 5 samples (v2) | 6,000 | 2.0 |
| 600 questions, 6 samples (one pooled re-run) | 7,200 | 1.8 |
| 2,400 questions, 3 samples | 14,400 | 1.3 |

A re-run pooled with the first is allowed once, inside the floor. Re-running until a gate passes is not.

#### [day3#backtest-v1-to-v2] Each change in criteria v2 answers something history showed

*From v1 to v2*

| Check | v1 | v2 | Why |
| --- | --- | --- | --- |
| Overall | margin 3 | kept | C6: the floor, not the margin |
| Language | Arabic only, margin 4 | each language, margin 5 | C2: one language can lose alone |
| Safety | no new failure | upper bound 5%, at most 3 new | v1 blocks D: 2 new, 17 removed |
| Samples | 3 | 5 | floor 2.6 to 2.0 points |

#### [day3#check-backtest-call] A candidate that never shipped

*Checkpoint*

**Question:** Under criteria v1, C3, a newer model release, passes every check. The director held it, and it never shipped. How does the back-test score it?

- A. Unknown: with no outcome observed, it cannot test the criteria
- B. Right: the criteria ship it, and nothing bad happened
- C. False pass: the criteria would ship a change the director rejected
- D. False block: the director blocked a change that passed

#### [day3#lab-3-4] Back-test release criteria on eight past releases

Lab 3.4 · 25 min

Apply criteria v1 to eight past releases of the question assistant, class each call against what happened, and measure the noise floor from an A/A run.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D3_4_backtest.ipynb)

- [ ] Read the history and criteria v1 (3 min)
- [ ] Paired differences per question (4 min)
- [ ] Apply v1 to each candidate (7 min)
- [ ] Calls against what happened (4 min)
- [ ] The noise floor from an A/A run (5 min)
- [ ] v1 on today's candidate; what v2 changed (2 min)
- [ ] ✱ Stretch: Use one sample instead of three in the A/A run, and read how the floor scales with samples and questions

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **Check the scorer, then bound the rate.** D: 3 unsafe of 200, below 4.3%, with a scorer audited in both languages.
- **Same budget, clean items.** Fifteen points became 0.8, not shown.
- **Criteria first, then history.** Fixed before the results; back-tested on eight releases against a noise floor.

#### [day3#next] Day 4: Evaluation programmes and the release board

*Next*

Tomorrow: an inventory of the authority's AI systems, their tiers and the gates of each change. Then a one-page scorecard and a briefing to the release board.
