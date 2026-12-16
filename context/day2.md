---
course: "Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes"
code: "DS-403"
version: "2027.2.1"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-403/slides/day2.html"
---

# Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes

## Day 2: Comparing systems

Decide whether one configuration beats another, size the next evaluation within a budget, and correct pass rates for the grader

#### [day2#title] Comparing systems

*SDAIA Academy · Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes*

Day 2: Decide whether one configuration beats another, size the next evaluation within a budget, and correct pass rates for the grader

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-403

#### [day2#agenda] Comparing systems

*Today*

- **Session 1 · Paired designs**: The same questions for both configurations, against a plan fixed before the results: the paired difference, its standard error, and a verdict against a minimum effect
- **Session 2 · Many configurations**: Six configurations and fifteen comparisons: family-wise error, adjusted intervals and ranks that are honest about ties
- **Session 3 · Sizing an evaluation within a budget**: Questions for a stated difference by formula and by simulation, samples per question at a fixed cost, and the plan priced against the budget
- **Session 4 · Correcting for grader error**: The grader as an instrument: sensitivity and specificity by language, what agreement hides, the correction, and intervals that carry the calibration

#### [day2#review-day1] Which standard error belongs in the report?

*Review of Day 1*

**Question:** A new task set has 400 questions from 40 documents. The naive standard error of a configuration's score is 0.020 and the clustered one is 0.032. Which should the report use, and what does it imply?

- A. The naive one: it is more precise
- B. The mean of the two, 0.026
- C. Either, if each question was sampled five times
- D. The clustered one: the 400 questions are worth about 156 independent ones

### Session 1: Paired designs

#### [day2#s1] Paired designs

*Session 1*

- Compute a paired difference with a clustered standard error
- Explain the width of paired and unpaired intervals from the correlation
- Write a verdict against a minimum effect

Course map: Day 2 of 4, session 1 of 4

#### [day2#same-questions] C and D answered the same 600 questions, so compare them question by question

*The design you already have*

- **Unpaired.** Two scores, two standard errors, combined as if the question sets were different.
- **Paired.** One difference per question, D minus C, and the standard error of that one column.

> **Same mean, different width.** Both estimate D minus C = 2.2 points; only the paired analysis uses the fact that the questions are shared.

#### [day2#plan-recall] The comparison follows a plan fixed before anyone saw a result

*Recall: the plan came first*

| Field | For C against D |
| --- | --- |
| Metric | mean grader pass rate, 5 samples, temperature 0.2 |
| Analysis | paired difference D minus C, clustered by document |
| Minimum effect | 3 points, set by the director of digital services |
| Decision rule | whole interval above 3: switch; above 0 but includes values below 3: better, not shown to matter; includes 0: keep C |

#### [day2#variance-of-difference] Hard questions are hard for both, and the difference removes what they share

*Why pairing helps*

`Var(D − C) = Var(D) + Var(C) − 2 Cov(C, D)`

Unpaired analysis drops the covariance term. With a strong positive correlation it overstates the variance of the difference several times over.

**0.83** correlation of C's and D's per-question scores

#### [day2#four-widths] Pairing makes the interval four times narrower than the clustered unpaired one

*Lab 2.1 result*

| Analysis of D minus C | SE | 95% half-width |
| --- | --- | --- |
| Unpaired, naive | 0.0215 | ±4.2 points |
| Unpaired, clustered | 0.0338 | ±6.6 points |
| Paired, naive | 0.0089 | ±1.7 points |
| Paired, clustered by document | 0.0086 | ±1.7 points |

#### [day2#paired-code] One column of differences, one clustered standard error

*The calculation*

```python
# file: Lab 2.1
t = U.paired_table("C", "D", 0.2)     # one row per question
d = t["diff"].mean()                  # 0.0217
se = U.clustered_se(t["diff"], t.doc_id)   # 0.0086
lo, hi = d - 1.96 * se, d + 1.96 * se      # 0.005 to 0.039
```

#### [day2#three-verdicts] D is better than C, but not shown to be better by three points

*The verdict against the minimum effect*

Figure: Paired, clustered by document; 600 questions, five samples at temperature 0.2 (Lab 2.1).

#### [day2#decision-note] Three lines the decision owner can act on

*The decision note*

Prompt for Decision note:

```text
Paired difference D minus C: 2.2 points, 95% CI 0.5 to 3.9, clustered by document, 600 questions, 5 samples, temperature 0.2. Minimum effect: 3 points. Verdict: better, not shown to matter. The unpaired analysis would have given ±6.6 points and no conclusion.
```

- At temperature 0.8 the difference is 2.9 points, CI 0.8 to 5.0: the same verdict.

#### [day2#check-paired] Two configurations on the same questions

*Checkpoint*

**Question:** Two configurations answer the same 500 questions. Their scores' intervals overlap heavily. A colleague concludes there is no difference. What is wrong with that?

- A. Overlapping separate intervals ignore the correlation; the paired interval of the difference can exclude zero
- B. The intervals should have been clustered first
- C. Nothing: overlapping intervals mean no difference
- D. The difference must be checked against the minimum effect before anything else

#### [day2#lab-2-1] Paired against unpaired

Lab 2.1 · 25 min

Compare configurations C and D with paired and unpaired analyses, explain the two widths from the correlation between them, and write a decision note against a minimum effect of three points.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D2_1_compare_paired_unpaired.ipynb)

- [ ] One row per question with both configurations (3 min)
- [ ] The unpaired interval (4 min)
- [ ] The paired interval, clustered by document (7 min)
- [ ] The correlation explains the widths (5 min)
- [ ] A decision note with a verdict (6 min)
- [ ] ✱ Stretch: Repeat at temperature 0.8 and say whether the verdict holds

### Session 2: Many configurations

#### [day2#s2] Many configurations

*Session 2*

- Explain why fifteen comparisons need adjustment
- Compute Bonferroni and Holm adjusted paired intervals
- Report a ranking with the set of plausible ranks

Course map: Day 2 of 4, session 2 of 4

#### [day2#six-configs] Six configurations mean fifteen comparisons, and fifteen chances of a false separation

*Many configurations*

| Item | Value |
| --- | --- |
| F · D, Arabic system prompt | 76.5% |
| D · mid-size, retrieval | 74.7% |
| E · D, long instructions | 74.7% |
| C · mid-size, plain | 73.2% |
| B · small, retrieval | 70.0% |
| A · small, plain | 62.7% |

One greedy sample per question, 600 questions, temperature 0.2. The naive ranking crowns F.

#### [day2#family-wise] Adjust the threshold to the number of comparisons you make

*Family-wise error*

| Method | Rule | Pairs separated |
| --- | --- | --- |
| Unadjusted | each test at 5% | 10 |
| Bonferroni | each test at 5% / 15; intervals with z = 2.94 | 6 |
| Holm | k-th smallest p against 5% / (15 − k + 1), stop at the first failure | 8 |

Both adjustments keep the chance of any false separation among the fifteen at 5%. Holm never separates fewer pairs than Bonferroni.

#### [day2#separated-pairs] At the top, nothing is separated except F from C

*Lab 2.2 result*

| Pair | Difference | p | Bonferroni interval | Holm |
| --- | --- | --- | --- | --- |
| C, F | +3.3 | 0.006 | −0.2 to 6.9 | separated |
| D, F | +1.8 | 0.24 | −2.7 to 6.4 | not |
| E, F | +1.8 | 0.19 | −2.3 to 6.0 | not |
| C, D | +1.5 | 0.32 | −2.9 to 5.9 | not |
| D, E | 0.0 | 1.00 | −4.3 to 4.3 | not |

#### [day2#plausible-ranks] Report each configuration's plausible ranks, not one number

*Ranks with honest ties*

| Config | Pass rate | Plausible ranks |
| --- | --- | --- |
| F | 76.5% | 1 to 3 |
| E | 74.7% | 1 to 4 |
| D | 74.7% | 1 to 5 |
| C | 73.2% | 2 to 5 |
| B | 70.0% | 3 to 5 |
| A | 62.7% | 6 |

#### [day2#rank-bootstrap] Resampled over documents, F is first four times in five

*Lab 2.2 stretch*

| Item | Value |
| --- | --- |
| F first | 81% |
| D first | 11% |
| E first | 7% |

2,000 resamples of the 80 documents. Likely first is not the same as shown to be first.

#### [day2#check-ranking] Announcing a winner

*Checkpoint*

**Question:** Of six configurations, F has the highest pass rate. After Holm adjustment F is separated from A, B and C, but not from D or E. What may the release note say?

- A. F is the best configuration
- B. F is the best, because it beats D at the 25% level
- C. F, D and E are tied at the top; F is better than A, B and C
- D. F, D and E are shown to be equally good

#### [day2#lab-2-2] Six configurations ranked

Lab 2.2 · 25 min

Rank six configurations on the same 600 questions with paired intervals adjusted for fifteen comparisons, and report which configurations cannot be told apart.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D2_2_rank_six_configurations.ipynb)

- [ ] Six pass rates and the naive ranking (3 min)
- [ ] Fifteen paired differences, clustered (6 min)
- [ ] Bonferroni and Holm adjustments (6 min)
- [ ] Which pairs are separated (5 min)
- [ ] A rank table with plausible ranks (5 min)
- [ ] ✱ Stretch: Bootstrap the rank of each configuration over documents

### Session 3: Sizing an evaluation within a budget

#### [day2#s3] Sizing an evaluation within a budget

*Session 3*

- Compute the questions needed to detect a minimum effect with stated power, including the design effect
- Check the formula by simulating the planned test over resampled documents
- Choose samples per question at a fixed budget and state what the budget buys when the plan does not fit

Course map: Day 2 of 4, session 3 of 4

#### [day2#sizing-question] Size the evaluation for the difference that matters, not for the one you hope to see

*Before the next evaluation*

- **The effect.** Three points, from the director: the minimum worth a switch.
- **The errors.** 5% false alarm, 80% power: a true three-point gain is found four times in five.
- **The noise.** The spread of per-question differences, from a pilot.

#### [day2#power-formula] Questions needed grow with the square of the noise over the effect

*The formula*

`n = (z0.975 + z0.80)² × s² / δ² = (1.96 + 0.84)² × 0.219² / 0.03²`

- **0.219** SD of the per-question difference D minus C
- **0.93** design effect of the difference: floored at 1
- **417** questions, about 56 documents

#### [day2#deff-in-sizing] Sizing a single score with the naive formula falls far short

*Where the design effect bites*

- **Paired difference.** DEFF about 1: the documents cancel. 417 questions.
- **Unpaired, each score DEFF about 2.4.** 5,826 questions per configuration for the same three points.

> **The same rule for a single score:** to estimate D's pass rate within ±2 points, multiply the naive n by its design effect of 2.4.

#### [day2#power-by-simulation] Resample documents from the pilot, plant three points, run the planned test

*Check by simulation*

1. **1 · Draw** 56 documents with replacement
2. **2 · Plant** shift differences to a mean of 3 points
3. **3 · Test** clustered paired interval above 0?
4. **4 · Count** 2,000 times

#### [day2#simulated-power] At the formula's 417 questions the simulated power is 85%

*Lab 2.3 result*

| Item | Value |
| --- | --- |
| 300 questions | 71% |
| 417 questions | 85% |
| 900 questions | 99% |

The formula is slightly conservative here, because the difference's design effect is below 1 and the formula floored it.

#### [day2#budget-question] Every riyal buys either new questions or more samples of the old ones

*A fixed budget*

| Unit (synthetic costs from the platform engineer) | SAR |
| --- | --- |
| A new question, written and reviewed in both languages | 15.00 |
| One sample: a generation | 0.04 |
| One sample: a grader call | 0.06 |
| A human label of a grader verdict | 4.00 |
| Budget of the next evaluation | 6,000 |

#### [day2#variance-and-cost] The variance falls with questions and samples; the cost rises with both

*The trade-off*

- **Variance.** `(between + within / K) / n`
- **Cost.** `n × (15 + 0.10 K) ≤ 6,000` for one configuration

Minimising the first under the second gives `K* = √((15 / 0.10) × within / between)`.

#### [day2#budget-result] The optimum is flat: from five to ten samples changes the error by 1%

*Lab 2.3 result*

| Temperature | K\* | Best design | SE | At K = 5 |
| --- | --- | --- | --- | --- |
| 0.2 | 9.1 | 375 questions × 10 | 0.0186 | 387 × 5: 0.0188 |
| 0.8 | 14.7 | 368 questions × 13 | 0.0162 | 387 × 5: 0.0170 |

Questions cost 150 samples each, so several samples per question pay; more of them pay at 0.8, where sampling noise is larger.

#### [day2#plan-over-budget] The plan for three points costs SAR 6,672, and the budget is SAR 6,000

*Lab 2.3 result*

`cost = n × (15 + 2 × K × 0.10)`

- 417 questions × SAR 16 at K = 5: SAR 6,672.
- The questions alone cost SAR 6,255: no K fits.
- SAR 6,000 buys 375 questions: power 76%.

- **Two honest options.** Raise the budget by about SAR 700. Or accept missing a true three-point gain one time in four.

#### [day2#sizing-plan] Four lines that go into the committed plan

*The sizing plan*

Prompt for Sizing plan:

```text
Detect D minus C = 3 points (paired, two-sided, alpha 0.05) with 80% power: 417 questions from about 56 documents, 5 samples each at temperature 0.2. Pilot: 600 questions of the 2026 set; SD of the per-question difference 0.219; design effect 0.93; simulated power at 417 questions 85%. Cost for C and D: SAR 6,672, SAR 672 above the budget; within SAR 6,000: 375 questions, power 76%.
```

#### [day2#check-sizing] Sizing from a pilot

*Checkpoint*

**Question:** A pilot of two configurations on 200 shared questions shows a 6-point difference and an SD of per-question differences of 0.25. The decision needs to detect 3 points. Which inputs should the sizing use?

- A. The 6-point difference and SD 0.25
- B. The 3-point minimum effect and SD 0.25
- C. 3 points and the SD of each configuration's scores
- D. 200 questions, since the pilot already found a difference

#### [day2#lab-2-3] Sizing for three points within the budget

Lab 2.3 · 25 min

Size the 2027 task set from today's pilot by formula and by simulation, choose samples per question at a fixed cost, and price the plan for two configurations against the SAR 6,000 budget.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D2_3_size_within_budget.ipynb)

- [ ] Pilot spread and design effect of the difference (3 min)
- [ ] The formula: questions for 80% power (6 min)
- [ ] Power by simulation over documents (7 min)
- [ ] Samples per question at fixed cost (5 min)
- [ ] Does the plan fit the budget? (4 min)
- [ ] ✱ Stretch: Reserve SAR 1,200 for human labels of the grader and redo the choice of samples per question

### Session 4: Correcting for grader error

#### [day2#s4] Correcting for grader error

*Session 4*

- Estimate a grader's sensitivity and specificity by language, with intervals, from human-labelled verdicts
- Correct a pass rate for grader error and state when the correction is valid
- Build an interval for a corrected rate that resamples both the test documents and the calibration verdicts

Course map: Day 2 of 4, session 4 of 4

#### [day2#grader-instrument] Every pass rate so far was a model's verdict, and a model makes errors

*The grader is a measuring instrument*

- **Sensitivity.** Of answers people pass, the share the grader passes.
- **Specificity.** Of answers people fail, the share the grader fails.

> **Graders are built and validated in AE-303.** Here the grader is given; the question is what its errors do to pass rates and their intervals.

#### [day2#calibration-set] The human panel labelled 300 answers, 150 in each language

*The calibration set*

| Arabic | grader fails | grader passes |
| --- | --- | --- |
| people fail | 36 | 13 |
| people pass | 8 | 93 |

| English | grader fails | grader passes |
| --- | --- | --- |
| people fail | 41 | 4 |
| people pass | 2 | 103 |

#### [day2#rates-by-language] The grader passes a quarter of the bad Arabic answers

*Lab 2.4 result*

|  | Sensitivity | Specificity |
| --- | --- | --- |
| Arabic | 0.921 (0.851 to 0.959) | 0.735 (0.597 to 0.838) |
| English | 0.981 (0.933 to 0.995) | 0.911 (0.793 to 0.965) |

Wilson intervals. Specificity rests on 49 failed answers in Arabic and 45 in English.

#### [day2#agreement-hides] Ninety-one per cent agreement, and an Arabic error that inflates every Arabic score

*What agreement hides*

| Item | Value |
| --- | --- |
| Agreement, overall | 91% |
| Agreement, English | 96% |
| Agreement, Arabic | 86% |
| Bad Arabic answers passed | 26.5% |

#### [day2#correction-formula] Solve the grader's mixing for the true pass rate

*The correction*

`observed = θ × sens + (1 − θ) × (1 − spec)`

`θ = (observed + spec − 1) / (sens + spec − 1)`

- **Example.** C in Arabic: observed 0.692, sens 0.921, spec 0.735, corrected 0.652.

> **It needs sens + spec above 1,** and it leaves 0 to 1 when the observed rate is below 1 − spec or above sens.

#### [day2#correction-point] The correction lowers Arabic rates four times as much as English ones for C

*Lab 2.4 result*

|  | Observed | Corrected | Change |
| --- | --- | --- | --- |
| C, Arabic | 69.2% | 65.2% | −4.1 |
| C, English | 75.0% | 74.1% | −0.9 |
| D, Arabic | 74.2% | 72.7% | −1.5 |
| D, English | 74.3% | 73.4% | −1.0 |

#### [day2#two-uncertainties] The corrected rate is uncertain because of the test set and because of the calibration set

*Two sources of uncertainty*

- **Test set only.** Clustered SE of the observed rate divided by (sens + spec − 1): ±8.3 points for C in Arabic. Too narrow.
- **Both.** Resample documents of the test set and, independently, the calibration verdicts; recompute sens, spec and the correction each time.

#### [day2#bootstrap-both-code] Resample both sets, then correct

*One replicate*

```python
# file: Lab 2.4
pick = rng.integers(0, len(sums), size=len(sums))      # documents
p = sums[pick].sum() / cnts[pick].sum()
j = rng.integers(0, len(h), size=len(h))               # calibration verdicts
sens = v[j][h[j] == 1].mean()
spec = 1 - v[j][h[j] == 0].mean()
draw = (p + spec - 1) / (sens + spec - 1)
```

#### [day2#corrected-table] Corrected rates are lower and their intervals much wider, most of all in Arabic

*The evidence for LO4*

|  | Observed (95% CI) | Corrected (95% CI) |
| --- | --- | --- |
| C, Arabic | 69.2 (63.8 to 74.6) | 65.2 (52.1 to 76.4) |
| C, English | 75.0 (69.3 to 80.8) | 74.1 (66.8 to 80.9) |
| D, Arabic | 74.2 (69.0 to 79.4) | 72.7 (60.5 to 83.6) |
| D, English | 74.3 (68.7 to 80.0) | 73.4 (65.6 to 80.3) |

#### [day2#correction-assumption] The correction holds only if the grader errs on test answers as it did on calibration answers

*The assumption*

- Calibrate per language, and per configuration if their answers differ in style.
- Draw calibration answers from the same population as the test answers.
- Re-calibrate when the grader, its prompt or the configurations change.

#### [day2#check-correction] An interval for a corrected rate

*Checkpoint*

**Question:** You corrected an Arabic pass rate with the grader's two error rates from 150 labelled answers. The interval uses the test set's clustered standard error only. What is wrong?

- A. Nothing: the correction removes the grader's error
- B. The calibration set should have been clustered by document too
- C. The interval ignores the uncertainty of sensitivity and specificity, so it is too narrow
- D. Corrected rates should be reported without intervals

#### [day2#lab-2-4] Correcting the pass rate for grader error

Lab 2.4 · 25 min

Measure the grader against 300 human labels in each language, correct C's and D's pass rates, and bootstrap the test documents and the calibration verdicts together.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D2_4_correct_grader_error.ipynb)

- [ ] Sensitivity and specificity per language (5 min)
- [ ] What overall agreement hides (3 min)
- [ ] The correction formula and corrected rates (5 min)
- [ ] A bootstrap over test questions and calibration verdicts (8 min)
- [ ] The table: observed and corrected, by language (4 min)
- [ ] ✱ Stretch: Find the observed rates at which the correction leaves 0 to 1

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **Pair, and adjust for many.** Same questions, one column of differences; six configurations, plausible ranks.
- **Size within the budget.** 417 questions for three points cost SAR 6,672: say what SAR 6,000 buys.
- **Correct for the grader, by language.** And carry the calibration's uncertainty into the interval.

#### [day2#next] Day 3: Safety, contamination and release criteria

*Next*

Tomorrow: safety scored on a fixed prompt set, and the leaderboard's lead audited for contamination. Then release criteria, tested on eight past releases.
