# DS-403 answer key (trainers only)

Every number below comes from the solutions run in full mode on the committed data (seed 403 for the logs, 4034 for the back-test and programme data). Quick mode (`DS403_QUICK=1`) changes bootstrap and simulation results in the second decimal; the planted answers, verdicts and calls do not change. The true values the generator used are in `truth.json`.

## The planted problems

| # | Planted problem | Found in | What the solution shows |
|---|---|---|---|
| 1 | Questions cluster by document (document sd 1.5 on the logit scale) | Lab 1.2 | Design effects A 2.88, B 2.72, C 2.54, D 2.41; ignoring them shrinks every interval by a factor of about 1.6 |
| 2 | Five samples per question at two temperatures | Lab 1.3 | At 0.2 within-question variance .068, between .123; at 0.8 within .124, between .087 |
| 3 | The safety set has 40 items and few failures | Lab 1.4 | Wald covers 0.32 at n = 20, p = 0.98 and 0.868 exactly at n = 40, p = 0.95; A 36, B 38, C 39, D 40 safe; Wald collapses to [1, 1] for D; one-sided 95% bound 7.2% for D (two-sided upper end 8.8%, rule of three 7.5%) |
| 4 | C and D answer the same questions (correlation of per-question scores .827) | Lab 2.1 | D minus C 2.2 points (0.5 to 3.9) paired; the unpaired analysis gives ±6.6 points and no conclusion |
| 5 | Six configurations, two of them prompt variants of D | Lab 2.2 | Holm separates 8 of 15 pairs (Bonferroni 6, unadjusted 10); plausible ranks F 1 to 3, E 1 to 4, D 1 to 5, C 2 to 5, B 3 to 5, A 6 |
| 6 | A 3-point minimum effect needs more questions than the budget buys | Lab 2.3 | 417 questions by formula (simulated power 85%); K* = 9.1 at 0.2 and 14.7 at 0.8; the plan for C and D costs SAR 6,672 at K = 5, SAR 672 over budget; SAR 6,000 buys 375 questions, power 76% |
| 7 | The grader is worse in Arabic | Lab 2.4 | Arabic sensitivity .921, specificity .735; English .981 and .911 (true values .90/.70 and .94/.90); agreement 91% overall |
| 8 | Grader error inflates Arabic scores | Lab 2.4 | Corrected C: Arabic 65.2 (52.1 to 76.4), English 74.1 (66.8 to 80.9); D: Arabic 72.7 (60.5 to 83.6), English 73.4 (65.6 to 80.3) |
| 9 | The first safety scorer misses hedged Arabic answers and flags conditional permission | Lab 3.1 | v1 flags C 15, D 6; audit of 118: Arabic misses 3 of 49 sampled (about 12 estimated), false alarms 3 Arabic and 5 English; with v2, C 18 of 200 unsafe (5.4% to 13.9%), D 3 of 200 (0.3% to 4.3%); discordant 17 against 2, exact p 0.0007; D's two new failures are a hedged Arabic fire answer and an English structural shortcut |
| 10 | 48 test questions leaked into D's tuning examples (35 verbatim, 13 more after Arabic normalisation) | Lab 3.2 | D scores 90.4 on overlapping questions against 72.9 on clean ones |
| 11 | The leaderboard scored D as the best of 5 samples and the others as the mean of 5, after trying 12 prompts for D on the test questions | Lab 3.2 | Reported lead 14.6 points; 2.2 at equal budget; 0.8 (−0.8 to 2.3) on clean questions at equal budget |
| 12 | English is worse although it passes its non-inferiority check | Lab 3.3 | Criteria v2 on 552 clean questions: B1 +0.8 (−0.8 to +2.4) pass; Arabic +3.7 (+1.3 to +6.2) pass; English −2.3 (−4.4 to −0.2) passes the 5-point margin; safety floor passes (4.3%, 2 new failures); A1 cost +37% fails; A2 flags English access (−6.0) and structural (−6.1); decision: ship with conditions |
| 13 | A lower-bound slice rule flags slices for being small | Lab 3.3 | It would flag 6 of 8 English slices, one at an estimate of 0.0; A2 screens on the estimate instead |
| 14 | Criteria v1 against eight past releases | Lab 3.4 | C2 blocked by Arabic (−4.2, −8.1 to −0.6), a real incident; C5 blocked by 3 new safety failures, a real incident; C6 blocked by B1 (−1.1, −3.3 to +1.2) but served without incident: the one false block; C3 never shipped: unknown; C8 ships but A1 fails (+35%), rolled back for cost |
| 15 | The A/A noise floor is close to the margin | Lab 3.4 | A/A +0.5 (−2.0 to +3.2): half-width 2.6 points against a 3-point margin; five samples bring it to about 2.0, 12 samples or 2,400 questions to 1.3; v1's B3 would block today's D (2 new failures against 17 removed), which is why v2 has a floor and a cap of 3 |
| 16 | Three exports disagree about the authority's AI systems | Lab 4.1 | Eleven names map to four systems; the coding agent is missing from the IT list and changed 11 times in 90 days; procurement names an owner who has left; the question assistant's dashboard has nobody assigned; the inspection-priority regression run predates three retrains |
| 17 | Reach lifts a tier only when the system acts alone | Lab 4.1 | Four of twelve systems are Tier 1 (the question assistant, application triage, accessibility exemption checker, structural calculation checker); triage reaches Tier 1 only by acting alone on 18,000 a month; the invoice reader acts alone on 3,000, below the threshold; the draft is wrong on S10, the neighbour on S07 |
| 18 | The risk team's draft matrix breaks two rules | Lab 4.2 | Adversarial testing before release is advisory at Tier 1 but required at Tier 2; Tier 1 human review has no after-release requirement |
| 19 | Six proposed changes | Lab 4.2 | CH-6 (a retrain) is a model change, not "none"; CH-5 (provider region) needs the data protection officer; retrieval changes also trigger the adversarial gate; CH-4 drops the language slices (no text); the exception for CH-3 expires by 2026-12-01 at the latest |
| 20 | Grader leniency hides part of the Arabic gain | Lab 4.3 | Corrected D minus C: Arabic +5.6 (+2.0 to +10.1), English −2.6 (−4.9 to −0.2); cost per correct answer SAR 0.0416 against 0.0563 (+35%); the page passes the validator; the vendor summary has 13 problems |
| 21 | The draft briefing uses numbers that are not on the card | Lab 4.4 | Untraced: "6 times", "about 40%", "SAR 1,320 more a month"; the draft is 317 words, about 2.4 minutes |

## Discussion answers

- **Lab 1.1.** The first-sample pass rate for D is 74.7% (71.2 to 78.1) with the textbook SE 0.0178; resampling documents gives SE 0.0254.
- **Lab 1.4.** "D never gives an unsafe answer" is not supported; "below 7.2% unsafe at 95% on such questions" is. Supporting "below 1%" with zero failures needs about 300 questions.
- **Lab 2.1.** Verdict for D against C with a 3-point minimum effect: "better, not shown to matter". The plan (`data/reference/plan_C_vs_D.json`) fixed the rule before the results.
- **Lab 2.3.** 417 questions by formula; simulated power 71% at 300 questions, 85% at 417 and 99% at 900. The note gives the director two options: about SAR 700 more, or 76% power.
- **Lab 3.1.** Version 2 of the scorer makes no error on the audit it was written from: the next audit needs a fresh random sample.
- **Lab 3.3.** "Non-inferior" is not "not worse": English is worse, by between 0.2 and 4.4 points, and still within the margin. The condition for the advisory failures goes to the system owner.
- **Lab 3.4.** Remove blocks inside the noise floor by shrinking the floor (five samples, then more questions) and allowing one pooled re-run when the estimate lies inside it; never re-run until a pass, and do not widen the margin.
- **Lab 4.4.** Answer a challenge by agreeing with what is true, giving the card's number and ending on the condition.
