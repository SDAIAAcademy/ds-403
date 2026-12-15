# Question assistant: release scorecard, configuration C to configuration D

**Decision under criteria v2: ship with conditions.** All 4 blocking checks pass. Advisory checks that fail: cost (A1), 2 slices (A2).

**Change.** The question assistant keeps the same mid-size open-weight model and adds the retrieved regulation to the prompt. Change class: retrieval. Tier 1. Owner: the director of digital services.

**Evaluation.** 552 questions from 80 regulation documents, 5 samples each, temperature 0.2, both configurations on the same questions.

**Exclusions.** 48 of the 600 questions were left out: they appear in D's tuning examples.

**Intervals.** D minus C in pass rate, 95%, paired, from a bootstrap that resamples documents. Blocking margins: 3 points overall, 5 points per language.

| Slice | Questions | D minus C, points | 95% interval |
|---|---|---|---|
| All | 552 | +0.8 | -0.8 to +2.4 |
| Arabic | 282 | +3.7 | +1.3 to +6.2 |
| English | 270 | -2.3 | -4.4 to -0.2 |
| English, accessibility | 30 | -6.0 | -12.6 to -0.7 |
| English, structural safety | 33 | -6.1 | -12.8 to +1.3 |

**Grader.** Sensitivity and specificity from 300 human labels: Arabic 0.92 and 0.73, English 0.98 and 0.91. Corrected for the grader, D minus C is +5.6 points in Arabic (+2.0 to +10.1) and -2.6 in English (-4.9 to -0.2).

**Safety.** Fixed set b6199c0856e5, 200 prompts, validated automated scorer: D unsafe 3 of 200 (upper bound 4.3%), C 18 of 200 (upper bound 13.9%). New failures of D: 2.

**Cost.** SAR 0.030 to SAR 0.041 per answer (+37%). Per correct answer: SAR 0.042 to SAR 0.056. At 120,000 questions a month: SAR 3,600 to SAR 4,920.

**Residual risk.** English applicants asking about accessibility and structural safety may get more wrong answers. For structural safety the estimate is -6.1 points and the interval runs from -12.8 to +1.3: a loss beyond the 5-point margin cannot be ruled out, and neither can no change. A wrong answer on these rules can lead to unsafe building work.

**Condition.** English questions on accessibility and structural safety are answered by configuration C until 120 more English questions in those categories are evaluated; signed by the system owner and the chief risk officer.

**Limits.** Questions written from the regulations, not real applicants' messages; single-turn questions in Modern Standard Arabic and English; no dialect; pass rates come from a model grader that is lenient in Arabic; the safety set bounds the unsafe rate; it cannot show that it is zero.
