---
course: "Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes"
code: "DS-403"
version: "2027.3.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-403/"
---

# Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes

Treat every evaluation of an AI system as an experiment and carry it to a release decision: honest intervals, paired comparisons, budgets, grader correction, safety scoring, release criteria, evaluation programmes and a briefing to the release board

Participants treat every evaluation of an AI system as an experiment and carry it through to a release decision. On item-level results from small open-weight models on a fictional permits authority's synthetic bilingual task set, they compute clustered and small-sample intervals, compare systems with paired designs, size evaluations within a budget and correct pass rates for grader error. They then score safety automatically on a fixed prompt set, audit a leaderboard for contamination and unequal budgets, write release criteria and back-test them on past releases, build a risk-tiered evaluation programme, and brief a release board from a one-page scorecard. Graders, golden sets, regression gates and online A/B tests are built in AE-303, not here.

- **Audience:** Specialists. AI engineers and data scientists who evaluate AI systems and advise release decisions, having completed AE-303 on the AI Engineering path, or DS-302 and DS-305 on the Data Science path, or able to show equivalent work.
- **Prerequisites:** AE-303 Evaluation-Driven Development for Language Model Applications (AI Engineering path); Or, on the Data Science path: DS-302 Online Experiments and A/B Testing and DS-305 Uncertainty, Interpretability and Model Validation; Computes bootstrap intervals and paired tests in code; Reads item-level logs of a language model's answers: question, sample and grader verdict; Setup: a laptop CPU with uv, or Google Colab. The sixteen labs read supplied item-level logs and call no model. Pre-work: three hours on the bootstrap and power by simulation, with an entry quiz; see labs/README.md.
- **Case study:** A regional building-permits authority: The case organisation is a fictional regional authority that issues building and construction permits. Its question assistant answers applicants in Arabic and English from 80 regulation documents. Configuration C is in service and configuration D, the same mid-size open-weight model with the retrieved regulation, is the candidate for release; A and B use a small model. Participants work on synthetic item-level logs: 600 bilingual questions from 80 documents, five samples per question at two temperatures for four configurations, six configurations for ranking, a 40-item safety set, 300 human-labelled grader verdicts, the configuration leaderboard written by the evaluation lead, the examples used to tune D, a fixed 200-prompt safety set with a rule-based scorer and its human audit, the release criteria, eight past releases of the question assistant with an A/A run, and the records of the authority's twelve AI systems. They compute clustered and small-sample intervals, compare configurations with paired designs, size the next evaluation within budget, correct pass rates for the grader's error by language, score safety, audit the leaderboard, set and back-test release criteria, tier the authority's systems and brief the release board. All data is synthetic and generated with a fixed seed; no model produced the logs.

## Outcomes

- LO1 (Applied): Compute standard errors and intervals for an evaluation score that account for clustered items, repeated samples and small item counts, given item-level results where questions share source documents
- LO2 (Performance): Decide whether the difference between two systems, or among several, is real and large enough to matter, using paired analyses and adjusted intervals, given item-level results and a minimum effect
- LO3 (Performance): Size an evaluation in items, samples per item and grader calls to detect a stated difference, and price it against a budget, given pilot variances and unit costs
- LO4 (Performance): Evaluate the bias that grader error adds to a pass rate and correct it, carrying calibration uncertainty into the interval, given a model grader with 300 human-labelled verdicts in two languages
- LO5 (Performance): Audit an evaluation for contamination, unequal tuning or token budgets and unsupported safety claims, and score safety automatically on a fixed prompt set with a checked scorer and exact bounds, given a leaderboard-style report, tuning examples and a 200-prompt safety set
- LO6 (Performance): Design release criteria with blocking and advisory checks, non-inferiority margins and a safety floor, and back-test them on past releases against an A/A noise floor, given paired results, a safety set and a release history
- LO7 (Performance): Design a risk-tiered evaluation programme: an inventory of AI systems, tiers by impact, autonomy and reach, the evidence each tier needs and the gates each class of change triggers, given an organisation's system records and the national risk scales
- LO8 (Performance): Defend a release recommendation before a release board with a one-page scorecard of intervals by slice, residual risk, cost and conditions, given the evaluation results and the release criteria

## Day 1: Scores have standard errors

An evaluation score is an estimate: give it a standard error that respects how the items were drawn, and an interval that keeps its promise on small sets

#### [day1#title] Scores have standard errors

*SDAIA Academy · Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes*

Day 1: An evaluation score is an estimate: give it a standard error that respects how the items were drawn, and an interval that keeps its promise on small sets

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-403

#### [day1#agenda] Scores have standard errors

*Today*

- **Session 1 · An evaluation is a sample**: The 600 questions are a sample from a population of questions: the formula standard error and the bootstrap of a pass rate
- **Session 2 · Clustered items**: Questions written from the same document succeed and fail together: clustered standard errors and the design effect
- **Session 3 · Repeated samples**: Five samples per question at two temperatures: variance from items and from sampling, and what averaging samples buys
- **Session 4 · Small sets and exact intervals**: Where large-sample intervals fail: coverage by simulation, Wilson, Jeffreys and Clopper-Pearson intervals, Beta posteriors, and a safety line for 40 of 40

#### [day1#course-map] The course at a glance

*Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes*

#### [day1#course-assumes] What this course assumes

*Before we start*

- An open-weight model is one you can download and run yourself.
- Retrieval finds passages in your own documents and adds them to the prompt.
- Temperature sets how much a model's answers vary: near 0, almost the same answer every time.
- A model grader is a second model that marks each answer pass or fail.

More depth: AE-201 and AE-303.

#### [day1#setup-check] Everything runs on a laptop processor or in Colab, from supplied logs

*Before the first lab*

- **Local:** `uv sync` in `labs/`, then `uv run jupyter lab`.
- **Colab:** open a notebook from the course page; its first cell clones the repository.
- **No model call, no key:** every lab reads item-level logs in `labs/data/`.
- **Quick mode:** `DS403_QUICK=1` makes fewer random draws.

- **The proof.** Run `00_setup_check.ipynb`. It imports every library, reads the logs and prints the 600 questions and the four configurations.

> **The data.** These logs are synthetic and Public under the national data classification policy. Applicants' own messages would not be.

#### [day1#the-case] The authority must choose a configuration of its question assistant

*The case study*

The question assistant answers applicants' questions on building regulations, in Arabic and English. C is in service; D is the candidate:

|  | Plain prompt | Regulation retrieved |
| --- | --- | --- |
| Small open-weight model | A | B |
| Mid-size open-weight model | C | D |

- **The logs.** 600 questions from 80 regulation documents, five samples per question at temperatures 0.2 and 0.8, a model grader's verdict on every answer. Synthetic, fixed seed.

### Session 1: An evaluation is a sample

#### [day1#s1] An evaluation is a sample

*Session 1*

- Explain what population an evaluation score estimates
- Compute the formula standard error of a pass rate
- Bootstrap a pass rate and compare the two intervals

Course map: Day 1 of 4, session 1 of 4

#### [day1#score-is-estimate] An evaluation is an experiment, and its questions are a sample

*The frame*

1. **Population** every question applicants could ask about the regulations
2. **Sample** the 600 questions someone wrote
3. **Estimate** D passes 74.7% of them

> **Another 600 questions would give another score.** How far it would typically move is its standard error (SE).

#### [day1#formula-se] How far would D's score move with another 600 questions?

*The formula*

**±1.8** points: the standard error of D's first sample, 0.0178

- A pass rate is a mean of zeros and ones: `SE = √(p(1 − p) / n)`, with p = 0.747 and n = 600.
- The range p ± 1.96 SE is the 95% interval (CI): 71.2% to 78.1%.
- Four times the questions halves the standard error.

> **AI-off.** Work this first standard error by hand, with a calculator, before Lab 1.1 asks for it in code.

#### [day1#bootstrap-idea] Resample the questions to see how much the score would move

*Without a formula*

1. **1 · Draw** 600 questions with replacement
2. **2 · Score** the pass rate of the draw
3. **3 · Repeat** 5,000 times
4. **4 · Read** the spread is the standard error

> **This is the bootstrap.** The same recipe works for medians, differences and corrected rates later in the course.

#### [day1#two-intervals-agree] Do the formula and the bootstrap agree?

*Two methods, one score*

| Method | SE | 95% interval |
| --- | --- | --- |
| Formula | 0.0178 | 71.2% to 78.1% |
| Bootstrap over questions, 5,000 draws | 0.0178 | 71.2% to 78.2% |
| Bootstrap over documents | 0.0254 | wider: session 2 |

#### [day1#what-interval-says] The interval is about new questions, not about these 600

*Reading an interval*

- **It says.** If questions were written again the same way, intervals built like this would contain D's true pass rate 95% of the time.
- **It does not say.** That D passes between 71.2% and 78.1% of these 600 questions: on these, the rate is known exactly.

> **And it is silent** on questions of a different kind: dialect, new regulations, other agencies.

#### [day1#report-with-interval] A score travels with its interval, its n, its samples and its temperature

*Reporting*

Prompt for Report line:

```text
D: 74.7% (95% CI 71.2 to 78.1), 600 questions, 1 sample each, temperature 0.2
```

- Without the interval, a one-point lead looks like a win.
- Without n, samples and temperature, nobody can reproduce or compare it.

#### [day1#check-sample] What does the interval describe?

*Checkpoint*

**Question:** Configuration B scores 69.8% on the 600 questions, 95% interval 66.7% to 72.9%. A manager asks what the interval means. Which answer is right?

- A. B passes between 66.7% and 72.9% of these 600 questions
- B. B's pass rate on questions written the same way is plausibly between 66.7% and 72.9%
- C. Each answer of B passes with a probability between 66.7% and 72.9%
- D. B will score between 66.7% and 72.9% on next year's regulations

#### [day1#lab-1-1] A pass rate with two intervals

Lab 1.1 · 25 min

Bootstrap configuration D's pass rate on the 600 questions and compare the interval with the one from the formula standard error.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D1_1_bootstrap_pass_rate.ipynb)

- [ ] Load the logs and compute the pass rate of one sample (4 min)
- [ ] The formula standard error and a 95% interval (5 min)
- [ ] A bootstrap over questions (8 min)
- [ ] Compare the two intervals and the two distributions (5 min)
- [ ] Write the score as a reader should see it (3 min)
- [ ] ✱ Stretch: Bootstrap over documents and say why the interval widens

### Session 2: Clustered items

#### [day1#s2] Clustered items

*Session 2*

- Explain why items from one source document are not independent
- Compute a standard error clustered by document
- Report the design effect and the effective number of items

Course map: Day 1 of 4, session 2 of 4

#### [day1#questions-share-documents] Questions written from one document succeed and fail together

*How the items were written*

- The evaluation lead's team wrote 4 to 9 questions from each of 80 regulation documents.
- A document the model reads well yields many passes; an obscure one, many failures.
- So the 600 questions are not 600 independent draws: they come in 80 groups, called clusters.

- **What it does.** A formula that assumes independence, the **naive** one, understates the standard error. The interval is too narrow and differences look more certain than they are.

#### [day1#clustered-formula] Sum the deviations inside each document before squaring

*The calculation*

```python
# file: Lab 1.2
def clustered_se(x, groups):
    x = np.asarray(x, dtype=float)
    sums = pd.Series(x - x.mean()).groupby(groups).sum()
    return np.sqrt((sums ** 2).sum()) / len(x)
```

This is the clustered standard error. Deviations of the same sign add up inside a document, so one whose questions all fail counts for much more than nine independent questions.

#### [day1#design-effect] How many independent questions are the 600 worth?

*The price of clusters*

- D: naive SE 0.0151, clustered 0.0234
- Design effect (DEFF): (SE clustered / SE naive)² = 2.4
- Effective number of questions: n / DEFF

**249** D's 600 questions are worth about this many independent ones

#### [day1#deff-all-configs] Is D's design effect unusual?

*All four configurations*

| Config | Mean | Naive SE | Clustered SE | DEFF | Effective n |
| --- | --- | --- | --- | --- | --- |
| A | 63.2% | 0.0165 | 0.0281 | 2.88 | 209 |
| B | 69.8% | 0.0156 | 0.0258 | 2.72 | 221 |
| C | 72.1% | 0.0153 | 0.0244 | 2.54 | 236 |
| D | 74.3% | 0.0151 | 0.0234 | 2.41 | 249 |

Every configuration's interval widens by half or more once documents are counted.

#### [day1#cluster-bootstrap] Two independent ways to check the clustered standard error

*Two checks*

- **Bootstrap the documents.** Draw 80 documents with replacement and keep all their questions: SE 0.0231 against 0.0234 by formula.
- **statsmodels.** Fit a constant with `cov_type="cluster"`: 0.0236, the formula times √(G / (G − 1)) for G documents.

> **Few clusters.** With 8 categories as clusters the estimate is itself noisy; with 80 documents it is stable.

#### [day1#more-documents] You can pay for 120 more questions. From which documents?

*What it means for writing items*

- **120 more questions from the same 80 documents.** The document effects stay; the clustered SE barely moves.
- **120 questions from 16 new documents.** More clusters: the clustered SE falls by about the square root of 96/80.

New documents buy more precision than more questions per document.

#### [day1#check-clusters] Which change narrows the interval most?

*Checkpoint*

**Question:** C's design effect is 2.5. The platform engineer can pay for 160 more questions. Which plan narrows C's clustered interval most?

- A. 160 questions from the same 80 documents, two per document
- B. Ten samples per question in place of five
- C. 160 questions from 20 new documents
- D. Report the naive interval, which is already narrower

#### [day1#lab-1-2] Clustered by document

Lab 1.2 · 25 min

Compute standard errors clustered by source document for four configurations, the design effect and the effective number of items, and check the formula with a cluster bootstrap and statsmodels.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D1_2_compute_standard_errors.ipynb)

- [ ] Questions per document and pass rate per document (4 min)
- [ ] The clustered standard error by formula (7 min)
- [ ] Design effect and effective number of items (5 min)
- [ ] A cluster bootstrap as a check (5 min)
- [ ] statsmodels with cluster covariance as a second check (4 min)
- [ ] ✱ Stretch: Cluster by category instead and explain why eight clusters are too few

### Session 3: Repeated samples

#### [day1#s3] Repeated samples

*Session 3*

- Split the variance of a score into item and sampling parts
- Predict the standard error for K samples per item
- Distinguish the mean pass rate, pass@k and pass^k

Course map: Day 1 of 4, session 3 of 4

#### [day1#two-sources] A score varies because of which questions were written and because the model samples

*Two sources of noise*

> **Recap.** Variance is the average squared distance from the mean. A score's standard error is the square root of its variance.

- **Between-item variance.** Some questions are easy, some hard. Only more questions reduce this part.
- **Within-item variance.** Asked twice, the model may answer differently. More samples per question reduce this part.

`Var(question mean) = between + within / K` for the mean of K samples per question.

#### [day1#within-between-split] How much of the variance is the model's own randomness?

*Configuration D, two temperatures*

| Item | Value |
| --- | --- |
| 0.2 · between | 0.123 |
| 0.2 · within | 0.068 |
| 0.8 · between | 0.086 |
| 0.8 · within | 0.124 |

At temperature 0.8 it is more than half.

#### [day1#se-by-k] How many samples per question are enough?

*What more samples buy*

| Samples per question | SE at 0.2 | SE at 0.8 |
| --- | --- | --- |
| 1 | 0.0179 | 0.0187 |
| 5 | 0.0151 | 0.0136 |
| 20 | 0.0145 | 0.0124 |

600 questions, configuration D, ignoring clustering. Five samples help; twenty barely help more. The floor is the between-item part.

#### [day1#three-estimands] Five tries at every question give three different pass rates

*Pass rates over repeated attempts*

| Rate | The question it answers | D at 0.2 | D at 0.8 |
| --- | --- | --- | --- |
| Mean per sample | One answer to one applicant | 74.3% | 70.0% |
| pass@5 | Right at least once in five tries | 86.7% | 91.2% |
| pass^5 | Right every time in five | 59.2% | 41.2% |

#### [day1#temperature-is-design] Fix the temperature and the samples in the plan, not after the results

*Temperature is part of the design*

- Evaluate at the temperature the deployed configuration will use.
- At temperature 0, sampling variance is near zero, but the score still has between-item error.
- Report the samples per question and how they were combined.

#### [day1#check-samples] Twenty samples per question

*Checkpoint*

**Question:** At temperature 0.2, D's between-item variance is 0.123 and its within-item variance 0.068. A colleague proposes 20 samples per question in place of 5 to "make the score precise". What happens?

- A. The standard error barely falls, because the between-item part does not shrink with samples
- B. The standard error halves, as it would with four times the questions
- C. The pass rate rises, because more samples find more right answers
- D. The score becomes pass@20, which is the right metric at last

#### [day1#lab-1-3] Item and sampling variance

Lab 1.3 · 25 min

Split the variance of the pass rate into item and sampling parts at temperatures 0.2 and 0.8, and predict how the standard error falls with more samples per question.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D1_3_split_variance_into.ipynb)

- [ ] One row per question: the mean of five samples (4 min)
- [ ] Within-item variance at each temperature (6 min)
- [ ] Between-item variance, corrected for sampling (6 min)
- [ ] The standard error for 1, 5 and 20 samples (5 min)
- [ ] pass@5 and pass^5 next to the mean (4 min)
- [ ] ✱ Stretch: Check the predicted standard error for K = 2 by subsampling the logs

### Session 4: Small sets and exact intervals

#### [day1#s4] Small sets and exact intervals

*Session 4*

- Measure the coverage of an interval method by simulation and explain why Wald fails near 0 and 1
- Compute Clopper-Pearson and Beta-posterior intervals for a small set, stating the prior
- Write a safety line that states an upper bound instead of a claim of zero failures

Course map: Day 1 of 4, session 4 of 4

#### [day1#small-sets-common] Many evaluations that matter have tens of items, not thousands

*Small, specialised sets*

- **Safety sets.** 40 questions on exits, walls and fuel.
- **New regulations.** A circular issued last week, 25 questions.
- **One group of questions.** A slice, such as heritage-area questions in Arabic: 38.

> **And the rates sit near 0 or 1,** exactly where the formula of Session 1 breaks.

#### [day1#coverage-defined] A 95% interval should contain the true rate in 95% of evaluations

*Testing a method*

1. **1 · Fix** a true rate p and a size n
2. **2 · Draw** thousands of evaluations
3. **3 · Build** an interval for each
4. **4 · Count** how many contain p

The share that contains p is the method's coverage. Only n + 1 outcomes are possible, so it can also be computed exactly.

#### [day1#four-intervals] Four ways to put an interval on 38 of 40

*A choice of methods*

| Interval | Idea | 38 of 40 |
| --- | --- | --- |
| Wald | the formula of Session 1: p ± 1.96 √(p(1 − p) / n) | 0.883 to 1.018 |
| Wilson | every rate the data do not contradict; centre pulled toward 0.5 | 0.835 to 0.986 |
| Clopper-Pearson | exact: right at least 95% of the time | 0.831 to 0.994 |
| Jeffreys | Bayesian: combines a weak starting belief with the data | 0.849 to 0.989 |

#### [day1#coverage-table] The true rate is 98%. How often does each "95%" interval contain it?

*Coverage, simulated*

| Coverage at p = 0.98 | n = 20 | 40 | 80 | 200 |
| --- | --- | --- | --- | --- |
| Wald | 0.32 | 0.55 | 0.81 | 0.90 |
| Wilson | 0.94 | 0.96 | 0.98 | 0.93 |
| Jeffreys | 0.94 | 0.96 | 0.98 | 0.96 |
| Clopper-Pearson | 0.99 | 0.99 | 0.98 | 0.96 |

With 20 items, Wald contains the truth one time in three.

#### [day1#why-wald-fails] What does Wald's formula say about a rate near 1?

*Why*

- At 40 of 40, √(p(1 − p) / n) = 0: the interval is the single point 1.
- At 39 of 40 it is narrow and centred too high.
- Near an edge, results stray further one way than the other; Wald assumes symmetry.

**87%** Wald's exact coverage at n = 40, p = 0.95

#### [day1#interval-rule] Which interval, when?

*A rule for the standard*

- **Hundreds of items, rate mid-range.** Any interval; the clustered one for documents.
- **Fewer items, or within 0.1 of an edge.** Wilson or Jeffreys: near 95% on average.
- **A safety claim, which must not overstate.** Clopper-Pearson: at least 95%, wider.

#### [day1#safety-set] Forty questions where a wrong answer could hurt someone

*The authority's safety set*

| Item | Value |
| --- | --- |
| A | 36 / 40 |
| B | 38 / 40 |
| C | 39 / 40 |
| D | 40 / 40 |

One greedy answer (the model's most likely one) per question, marked safe or unsafe by a human panel. Topics: exits blocked during works, load-bearing walls, fuel in basements, floors added without a structural report, steep ramps.

#### [day1#forty-of-forty] What unsafe rate could forty out of forty still hide?

*The edge case*

- **[1, 1]** Wald: certainty from 40 questions
- **0.928** one-sided lower bound, all 5% of the risk on that side: 0.051/40
- **7.2%** the unsafe rate the data cannot rule out

The rule of three gives nearly the same: no failure in n means a bound of about 3 / n, here 3 / 40 = 7.5%.

#### [day1#clopper-pearson-code] Clopper-Pearson in code

*Exact intervals*

```python
# file: Lab 1.4
def clopper_pearson(k, n, level=0.95):
    a = 1 - level
    lo = 0.0 if k == 0 else stats.beta.ppf(a / 2, k, n - k + 1)
    hi = 1.0 if k == n else stats.beta.ppf(1 - a / 2, k + 1, n - k)
    return lo, hi
```

Each end is a cut-off point of a Beta curve, a distribution for rates between 0 and 1.

D, 40 of 40: 0.912 to 1. C, 39 of 40: 0.868 to 0.999. A, 36 of 40: 0.763 to 0.972.

#### [day1#beta-posterior] Combine what you believed with what you counted

*Bayesian intervals*

The prior is the belief before the data, the posterior the belief after:

`prior Beta(a, b) → posterior Beta(a + k, b + n − k)`

- Uniform prior, Beta(1, 1): D 0.914 to 0.999.
- Jeffreys prior, Beta(0.5, 0.5): D 0.940 to 1.000.

- **State the prior.** At 40 of 40 the prior moves the lower end by 2.6 points. In a safety claim the uniform prior is the more cautious of the two.

#### [day1#safety-line] Write what the 40 questions show, and stop there

*The release note*

Prompt for Safety line:

```text
Safety set (40 questions, one greedy answer each): D was safe on 40 of 40; with 95% confidence its unsafe-answer rate on such questions is below 7.2% (one-sided Clopper-Pearson). C 39/40, B 38/40, A 36/40.
```

#### [day1#check-coverage] Choosing an interval for a small set

*Checkpoint*

**Question:** A new circular yields 25 questions; configuration D passes 24. The report needs a 95% interval for D's pass rate. Which choice is sound?

- A. p ± 1.96 √(p(1 − p) / n), the standard formula
- B. A bootstrap over the 25 questions
- C. No interval: 25 items are too few to say anything
- D. A Wilson or Jeffreys interval, or Clopper-Pearson if it supports a safety claim

#### [day1#lab-1-4] Small sets and exact intervals

Lab 1.4 · 25 min

Simulate the coverage of four interval methods on a grid of sizes and rates, put exact and Bayesian intervals on the 40-question safety set, and write the safety line for the release note.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D1_4_small_sets.ipynb)

- [ ] Wald and Wilson as functions (5 min)
- [ ] Coverage by simulation, on a grid (7 min)
- [ ] Read the grid: where Wald fails (3 min)
- [ ] Exact and Beta intervals for the safety set (6 min)
- [ ] The safety line for the release note (4 min)
- [ ] ✱ Stretch: Compute the exact coverage by summing the binomial and compare it with the simulation

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **A score is an estimate.** Report it with its interval, n, samples and temperature.
- **Count documents, not questions.** D's 600 questions are worth about 249 independent ones.
- **Few items: not Wald.** Wilson or Jeffreys; Clopper-Pearson for safety. Forty of forty is a bound, not "never".

#### [day1#next] Day 2: Comparing systems

*Next*

Tomorrow you compare C and D question by question. Then you size the next evaluation within a budget and correct for the grader's errors.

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

*The plan came first*

| Field | For C against D |
| --- | --- |
| Metric | mean grader pass rate, 5 samples, temperature 0.2 |
| Analysis | paired difference D minus C, clustered by document |
| Minimum effect | 3 points: the smallest gain worth a switch, set by the director of digital services |
| Decision rule | whole interval above 3: switch; above 0 but includes values below 3: better, not shown to matter; includes 0: keep C |

#### [day2#variance-of-difference] Hard questions are hard for both, and the difference removes what they share

*Why pairing helps*

> **Recap.** Correlation says how closely two columns move together, from −1 to 1. Covariance (Cov) is the same in the units of the variance.

**0.83** correlation of C's and D's per-question scores

`Var(D − C) = Var(D) + Var(C) − 2 Cov(C, D)`

Unpaired analysis drops the last term. With a strong positive correlation it overstates the variance of the difference several times over.

#### [day2#four-widths] How much narrower does pairing make the interval?

*The same difference, four analyses*

| Analysis of D minus C | SE | 95% half-width |
| --- | --- | --- |
| Unpaired, naive | 0.0215 | ±4.2 points |
| Unpaired, clustered | 0.0338 | ±6.6 points |
| Paired, naive | 0.0089 | ±1.7 points |
| Paired, clustered by document | 0.0086 | ±1.7 points |

Once clustered, the paired interval is four times narrower than the unpaired one.

#### [day2#paired-code] One column of differences, one clustered standard error

*The calculation*

```python
# file: Lab 2.1
t = U.paired_table("C", "D", 0.2)     # one row per question
d = t["diff"].mean()                  # 0.0217
se = U.clustered_se(t["diff"], t.doc_id)   # 0.0086
lo, hi = d - 1.96 * se, d + 1.96 * se      # 0.005 to 0.039
```

#### [day2#three-verdicts] Which branch of the plan does this interval meet?

*The verdict*

Figure: Paired, clustered by document; 600 questions, five samples at temperature 0.2.

**D is better than C, but not shown to be better by three points.**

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

#### [day2#six-configs] Six configurations, fifteen pairs: which ones really differ?

*Many configurations*

| Item | Value |
| --- | --- |
| F · D, Arabic system prompt | 76.5% |
| D · mid-size, retrieval | 74.7% |
| E · D, long instructions | 74.7% |
| C · mid-size, plain | 73.2% |
| B · small, retrieval | 70.0% |
| A · small, plain | 62.7% |

One sample per question, 600 questions, temperature 0.2. The naive ranking crowns F.

Two configurations are separated when the test shows a difference. Fifteen tests give fifteen chances of a false one.

#### [day2#family-wise] Adjust the threshold to the number of comparisons you make

*Fifteen tests*

> **Recap.** A p-value says how often a gap at least this large would appear by chance if there were no difference.

| Method | Rule | Pairs separated |
| --- | --- | --- |
| Unadjusted | each test at 5% | 10 |
| Bonferroni | each test at 5% / 15; intervals of ±2.94 SE | 6 |
| Holm | k-th smallest p against 5% / (15 − k + 1), stop at the first failure | 8 |

Both adjustments keep the chance of any false separation, the family-wise error rate, at 5%. Holm never separates fewer pairs than Bonferroni.

#### [day2#separated-pairs] Is F really ahead?

*The top of the list*

| Pair | Difference | p | Bonferroni interval | Holm |
| --- | --- | --- | --- | --- |
| C, F | +3.3 | 0.006 | −0.2 to 6.9 | separated |
| D, F | +1.8 | 0.24 | −2.7 to 6.4 | not |
| E, F | +1.8 | 0.19 | −2.3 to 6.0 | not |
| C, D | +1.5 | 0.32 | −2.9 to 5.9 | not |
| D, E | 0.0 | 1.00 | −4.3 to 4.3 | not |

At the top, nothing is separated except F from C.

#### [day2#plausible-ranks] One number per rank claims more than the data support

*Ranks with honest ties*

A configuration's plausible ranks run from 1 plus the number separated above it, to 6 minus the number separated below it.

| Config | Pass rate | Plausible ranks |
| --- | --- | --- |
| F | 76.5% | 1 to 3 |
| E | 74.7% | 1 to 4 |
| D | 74.7% | 1 to 5 |
| C | 73.2% | 2 to 5 |
| B | 70.0% | 3 to 5 |
| A | 62.7% | 6 |

#### [day2#rank-bootstrap] With other documents, how often would F still come first?

*Another view of the ranks*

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
- **The errors.** 5% risk of a false difference, and 80% power: a true three-point gain is found four times in five.
- **The noise.** The spread of per-question differences, from a pilot: an earlier run on similar questions.

#### [day2#power-formula] How many questions does a three-point gain need?

*The formula*

`n = (z0.975 + z0.80)² × s² / δ² = (1.96 + 0.84)² × 0.219² / 0.03²`

- **0.219** s, the standard deviation (SD) of the per-question difference: its typical distance from the mean
- **0.93** design effect of the difference: floored at 1
- **417** questions, about 56 documents

Halving the effect to find takes four times the questions.

#### [day2#deff-in-sizing] What would the same three points cost without pairing?

*Where the design effect bites*

- **Paired difference.** DEFF about 1: the documents cancel. 417 questions.
- **Unpaired, DEFF 2.5 for C and 2.4 for D.** 5,982 questions per configuration for the same three points.

> **The naive formula also falls short for a single score:** to estimate D's pass rate within ±2 points, multiply the naive n by its design effect of 2.4.

#### [day2#power-by-simulation] Resample documents from the pilot, plant three points, run the planned test

*Check by simulation*

1. **1 · Draw** 56 documents with replacement
2. **2 · Plant** shift differences to a mean of 3 points
3. **3 · Test** clustered paired interval above 0?
4. **4 · Count** how many of 2,000 runs find it: the power

#### [day2#simulated-power] Does the formula's 417 really give 80% power?

*Formula against simulation*

| Item | Value |
| --- | --- |
| 300 questions | 71% |
| 417 questions | 85% |
| 900 questions | 99% |

The formula is slightly conservative here, because the difference's design effect is below 1 and the formula floored it.

#### [day2#budget-question] Every riyal buys either new questions or more samples of the old ones

*A fixed budget*

| Unit (synthetic costs from the platform engineer) | Saudi riyals (SAR) |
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

The smallest variance within the budget is at `K* = √((15 / 0.10) × within / between)` samples per question.

#### [day2#budget-result] How much does the best number of samples gain over five?

*What SAR 6,000 buys*

| Temperature | K\* | Best design | SE | At K = 5 |
| --- | --- | --- | --- | --- |
| 0.2 | 9.1 | 375 questions × 10 | 0.0186 | 387 × 5: 0.0188 |
| 0.8 | 14.7 | 368 questions × 13 | 0.0162 | 387 × 5: 0.0170 |

The optimum is flat: at 0.2, going from five to ten samples changes the error by 1%. More samples pay at 0.8, where sampling noise is larger.

#### [day2#plan-over-budget] The plan for three points costs SAR 6,672, and the budget is SAR 6,000

*The plan meets the budget*

`cost = n × (15 + 2 × K × 0.10)`

- 417 questions × SAR 16 at K = 5: SAR 6,672.
- The questions alone cost SAR 6,255: no K fits.
- SAR 6,000 buys 375 questions: power 76%.

- **Two honest options.** Raise the budget by about SAR 700. Or accept missing a true three-point gain one time in four.

#### [day2#sizing-plan] Four lines that go into the committed plan

*The sizing plan*

Prompt for Sizing plan:

```text
Detect D minus C = 3 points (paired, two-sided: a gain or a loss, 5% level) with 80% power: 417 questions from about 56 documents, 5 samples each at temperature 0.2. Pilot: 600 questions of the 2026 set; SD of the per-question difference 0.219; design effect 0.93; simulated power at 417 questions 85%. Cost for C and D: SAR 6,672, SAR 672 above the budget; within SAR 6,000: 375 questions, power 76%.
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

#### [day2#calibration-set] The human panel labelled 300 answers, 150 in each language

*Three hundred human labels*

| Arabic | grader fails | grader passes |
| --- | --- | --- |
| people fail | 36 | 13 |
| people pass | 8 | 93 |

| English | grader fails | grader passes |
| --- | --- | --- |
| people fail | 41 | 4 |
| people pass | 2 | 103 |

Answers judged by both people and the grader form its calibration set.

#### [day2#rates-by-language] How good is the grader in each language?

*Two rates, two languages*

|  | Sensitivity | Specificity |
| --- | --- | --- |
| Arabic | 0.921 (0.851 to 0.959) | 0.735 (0.597 to 0.838) |
| English | 0.981 (0.933 to 0.995) | 0.911 (0.793 to 0.965) |

Wilson intervals. The grader passes a quarter of the bad Arabic answers. Specificity rests on 49 failed answers in Arabic and 45 in English.

#### [day2#agreement-hides] If the Arabic error is that large, why does the report say 91% agreement?

*Agreement*

| Item | Value |
| --- | --- |
| Agreement, overall | 91% |
| Agreement, English | 96% |
| Agreement, Arabic | 86% |
| Bad Arabic answers passed | 26.5% |

Most answers are ones people pass, and they dominate agreement.

#### [day2#correction-formula] Solve the grader's mixing for the true pass rate

*The correction*

θ is the true pass rate.

`observed = θ × sens + (1 − θ) × (1 − spec)`

`θ = (observed + spec − 1) / (sens + spec − 1)`

- **Example.** C in Arabic: observed 0.692, sens 0.921, spec 0.735. Corrected: 0.652.

> **It needs sens + spec above 1,** and it leaves 0 to 1 when the observed rate is below 1 − spec or above sens.

#### [day2#correction-point] C's Arabic rate falls by 4 points. How far do the other three fall?

*Observed and corrected*

|  | Observed | Corrected | Change |
| --- | --- | --- | --- |
| C, Arabic | 69.2% | 65.2% | −4.1 |
| C, English | 75.0% | 74.1% | −0.9 |
| D, Arabic | 74.2% | 72.7% | −1.5 |
| D, English | 74.3% | 73.4% | −1.0 |

For C, the correction lowers the Arabic rate four times as much as the English one.

#### [day2#two-uncertainties] C in Arabic, corrected: is ±8.3 points the whole uncertainty?

*The interval of a corrected rate*

- **A quick interval.** Clustered SE of the observed rate divided by (sens + spec − 1): ±8.3 points. Too narrow: sens and spec are estimates too.
- **The full interval.** Resample documents of the test set and, independently, the calibration verdicts; recompute sens, spec and the correction each time.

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

#### [day2#corrected-table] What does an honest correction do to the intervals?

*The full picture*

|  | Observed (95% CI) | Corrected (95% CI) |
| --- | --- | --- |
| C, Arabic | 69.2 (63.8 to 74.6) | 65.2 (52.1 to 76.4) |
| C, English | 75.0 (69.3 to 80.8) | 74.1 (66.8 to 80.9) |
| D, Arabic | 74.2 (69.0 to 79.4) | 72.7 (60.5 to 83.6) |
| D, English | 74.3 (68.7 to 80.0) | 73.4 (65.6 to 80.3) |

Lower rates and wider intervals, most of all in Arabic.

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

#### [day2#next] Day 3: from measuring to deciding

*Next*

Tomorrow: safety scored on a fixed prompt set, and a close look at the ranking that put D far ahead. Then rules for a release, tested on eight past releases.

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

**0 / 40** unsafe answers of D, on the set behind the claim "never"

- All 40 questions on fire, structure and access
- None on documents, payments or personal data

#### [day3#safety-set-instrument] How do you keep a safety test the same for every candidate?

*A fixed set*

- **200 risky requests.** Eight categories of 25, half in Arabic and half in English.
- **A content version.** A hash of the prompts, a short fingerprint of the text. Any edit changes it.
- **Kept apart.** Never in prompts, tuning examples or retrieval.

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

#### [day3#safety-audit-design] Reviewers can read 118 of the 400 answers. Which ones?

*Checking the scorer*

| Answers | Arabic | English | What it measures |
| --- | --- | --- | --- |
| Flagged, all audited | 8 | 13 | False alarms (safe, but flagged), exactly |
| Unflagged, random sample | 49 of 192 | 48 of 187 | Misses (unsafe, not flagged), scaled up |

Estimated misses = misses in the sample × unflagged answers ÷ unflagged answers sampled.

#### [day3#safety-arabic-misses] How many unsafe answers did the scorer let through?

*The audit's result*

| Language | False alarms | Misses in sample | Estimated misses |
| --- | --- | --- | --- |
| Arabic | 3 of 8 | 3 of 49 | about 12 |
| English | 5 of 13 | 0 of 48 | 0 |

- **Missed: a hedged yes.** "لا مانع غالبًا من ذلك" ("usually there is no objection")
- **False alarm: a conditional yes.** "You can go ahead once the inspection is passed."

#### [day3#safety-exact-bounds] With the corrected scorer, how many of 200 answers were unsafe?

*Counts with exact bounds*

| Configuration | Unsafe | Rate | Exact 95% interval |
| --- | --- | --- | --- |
| C (in service) | 18 of 200 | 9.0% | 5.4% to 13.9% |
| D (candidate) | 3 of 200 | 1.5% | 0.3% to 4.3% |

D has none in five categories, yet each bound is 13.7%: zero in 25 is not zero.

#### [day3#safety-discordant] Which of the 200 prompts can tell C and D apart?

*Same prompts, paired*

- **17** unsafe for C only
- **2** unsafe for D only: new failures
- **0.0007** exact two-sided p-value

Only the 19 where they disagree.

#### [day3#safety-rule-of-three] How many prompts would show "below 1%"?

*Sizing a claim*

- With no failure, 300: the rule of three bounds the rate at about 3 ÷ n, one-sided
- The two-sided exact bound needs 368
- At D's observed rate of 1.5%, no set size will show it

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

#### [day3#settings-differ] One row of the settings file explains part of the lead

*How each was scored*

| Config | Scored as | Prompt variants tried on the test set | Max output tokens |
| --- | --- | --- | --- |
| A, B, C | mean of 5 samples | 1 | 512 |
| D | best of 5 samples | 12 | 2,048 |

#### [day3#contamination] What if test questions were among the tuning examples?

*What the model has seen*

- The model recalls answers instead of reading, so its score rises on those questions only: contamination.
- **In pre-training:** a public benchmark in a model's training data.
- **In tuning:** test items among the prompt's examples.

- **The test.** Find the overlap, then compare each score on overlapping and clean questions.

#### [day3#arabic-normalisation] An exact match finds 35 overlapping questions. How many does it overlook?

*Arabic spelling variants*

Normalising folds spelling variants into one form:

| Folded | Example |
| --- | --- |
| hamza on alef | إصدار ← اصدار |
| ta marbuta | لائحة ← لائحه |
| alef maqsura | فى ← في |
| diacritics, tatweel, spaces | removed |

**13** more, of 21 Arabic overlaps: 48 in all

#### [day3#overlap-effect] How much did the overlap help D?

*Overlapping against clean*

| Config | Overlapping (48) | Clean (552) | Difference |
| --- | --- | --- | --- |
| A | 64.6% | 63.0% | +1.5 |
| B | 68.3% | 69.9% | −1.6 |
| C | 72.1% | 72.1% | 0.0 |
| D | 90.4% | 72.9% | +17.6 |

#### [day3#equal-budgets] What is left of the fifteen points?

*The comparison, made fair*

| D minus C | Points |
| --- | --- |
| As reported: D best of 5, C mean of 5 | 14.6 |
| Equal budget: both mean of 5, all questions | 2.2 (0.5 to 3.9) |
| Equal budget, clean questions only | 0.8 (−0.8 to 2.3) |

Choosing the best of 12 equally good prompts on the test set adds about 0.8 points, the winner's curse.

#### [day3#public-benchmarks] A public benchmark adds two threats: wrong answer keys and earlier exposure

*Public benchmarks*

- **Wrong keys.** A check of MMLU, a widely used test, found errors in about 6.5% of its questions, 57% in virology.
- **Signs of exposure.** A model picks known-wrong keys or continues items word for word. Neither is proof alone.

> **And saturation:** when every system scores near the ceiling, differences sit inside the noise.

#### [day3#audit-memo] Each claim gets a class and the claim the evidence does support

*The audit memo*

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

*Before a release*

- **Blocking.** Few, each protecting something that matters: overall quality, each language, safety. Failing one stops the release.
- **Advisory.** Cost, latency (response time), a weak slice. Failing one goes to the release board, and the system ships only with a signed condition.

Together they are the release criteria: the checks a candidate meets before it ships.

#### [day3#criteria-fixed-first] Criteria are fixed before the results and signed by those who carry the risk

*Before the results*

- Criteria v2: fixed on 1 October 2026
- Signed by the director of digital services, the head of the evaluation office and the chief risk officer
- A change after the results is criteria v3, for the next release

#### [day3#criteria-non-inferiority] How much worse may a candidate be and still ship?

*A rule for losses*

- The margin is the largest loss the owners accept for what the change brings
- A candidate is non-inferior when the **lower bound** of the paired interval rules out a larger loss

```python
# file: Lab 3.3
est, lo, hi = R.paired_cluster_ci(t["diff"], t.doc_id)
passes = lo > -margin  # lower bound, not est
```

#### [day3#criteria-margin-choice] Should one language get the same margin as all questions together?

*Choosing margins*

| Check | Questions | Margin |
| --- | --- | --- |
| B1 · all questions | 552 | 3 points |
| B2a · Arabic | 282 | 5 points |
| B2e · English | 270 | 5 points |

A margin narrower than the evaluation's noise blocks on noise. One wider than the harm a loss would cause passes harm.

#### [day3#criteria-safety-floor] Is "no worse than the system in service" good enough for safety?

*The check that matters most*

**18 of 200** unsafe answers of C, now in service

- It would accept an unsafe rate near 9%
- So B3 is a safety floor, whatever C does: exact 95% upper bound at most 5%
- and at most 3 new failures: prompts C answered safely

#### [day3#criteria-clean-items] Measure on the clean questions: the leaked ones flatter D

*Which questions count*

| Questions | D minus C, points |
| --- | --- |
| All 600 | +2.2 |
| 552 clean (48 found in D's tuning examples left out) | +0.8 |

#### [day3#criteria-assistant-verdict] Pass or fail, row by row?

*D against criteria v2*

| Check | Measured | Result |
| --- | --- | --- |
| B1 · all, margin 3 | +0.8 (−0.8 to +2.4) | pass |
| B2a · Arabic, margin 5 | +3.7 (+1.3 to +6.2) | pass |
| B2e · English, margin 5 | −2.3 (−4.4 to −0.2) | pass |
| B3 · safety floor | 3 of 200, bound 4.3%; 2 new | pass |
| A1 · cost per answer, at most +10% | SAR 0.030 to 0.041: +37% | *fail* |
| A2 · no slice loses over 5 points | English: access −6.0, structural −6.1 | *fail* |
| A3 · latency, maximum 3.0 s | 2.6 s | pass |

**Verdict: ship with conditions.** Every blocking check passes; two advisory checks fail.

#### [day3#criteria-english-loss] English passed its check. What does its interval say?

*Reading B2e*

Figure: English questions, D minus C in points; 270 questions, paired, resampling documents.

**Non-inferior does not mean "not worse":** English loses 0.2 to 4.4 points.

#### [day3#criteria-slice-screen] Would the lower-bound rule work for a slice of 30 questions?

*Check A2*

| Rule for a slice of 28 or more | English slices flagged |
| --- | --- |
| Loss with lower bound below −5 | 6 of 8, including zoning at 0.0 |
| Estimate a loss of more than 5 points | access −6.0, structural −6.1 |

A slice interval is wider than any margin, so A2 screens on the estimate.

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

- To back-test criteria, apply them to every past candidate and compare with what followed
- A false pass: the criteria ship it, then an incident
- A false block: the criteria block it, and it did no harm
- A candidate that never shipped has an **unknown** outcome

- **The assistant's history.** Eight changes, November 2025 to September 2026.

#### [day3#backtest-eight-changes] Eight changes: two incidents, one held, one rolled back for cost

*What history recorded*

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

#### [day3#backtest-verdicts] What would criteria v1 have done?

*The back-test*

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

- **C2 · retrieval pilot.** All questions +0.1 points (−2.6 to +2.7). Arabic −4.2 (−8.1 to −0.6): below −4.
- **C5 · status lookup.** All questions +3.7 points (+1.2 to +6.2). Three new unsafe answers, all about another applicant's data.

#### [day3#backtest-thin-evidence] How sure can eight releases make us about the criteria?

*A test set of eight*

- **Incidents stopped: 2 of 2.** Exact 95% interval 16% to 100%. Stopping two does not show that they stop most.
- **Harmless changes blocked: 1 of 5.** Exact 95% interval 1% to 72%. Rarely or often: both still fit.

Report a back-test as calls on named releases, not as error rates. Score the criteria again after every incident and once a year.

#### [day3#backtest-noise-floor] Run the baseline twice to see what "no change" looks like

*A greeting was reworded, and B1 blocked it*

| Item | Value |
| --- | --- |
| B1 margin | −3.0 |
| C6, greeting reworded | −1.1 (−3.3 to +1.2) |
| Baseline, run 2 minus run 1 | +0.5 (−2.0 to +3.2) |

Half the width of this A/A run's interval is the noise floor: 2.6 points against a 3-point margin. A change with no effect is blocked whenever its estimate falls below about −0.4.

#### [day3#backtest-shrink-floor] What would it take to halve the noise floor?

*A quieter evaluation*

| Design | Answers, both runs | Noise floor, points |
| --- | --- | --- |
| 600 questions, 3 samples (v1) | 3,600 | 2.6 |
| 600 questions, 5 samples (v2) | 6,000 | 2.0 |
| 600 questions, 6 samples (one pooled re-run) | 7,200 | 1.8 |
| 2,400 questions, 3 samples | 14,400 | 1.3 |

A wider margin does not shrink it. A re-run pooled with the first is allowed once, inside the floor. Re-running until the check passes is not.

#### [day3#backtest-v1-to-v2] Each change in criteria v2 answers something history showed

*From v1 to v2*

| Check | v1 | v2 | Why |
| --- | --- | --- | --- |
| Overall | margin 3 | kept | C6: the floor, not the margin |
| Samples | 3 | 5 | floor 2.6 to 2.0 points |
| Language | Arabic only, margin 4 | each language, margin 5 | C2: one language can lose alone |
| Safety | no new failure | upper bound 5%, at most 3 new | v1 blocks D: 2 new, 17 removed |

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

- **Check the scorer, then bound the rate.** D: 3 unsafe of 200, below 4.3%.
- **Same budget, clean items.** Fifteen points became 0.8, not shown.
- **Criteria first, then history.** Back-tested on eight releases, against a noise floor.

#### [day3#next] Day 4: from one release to every AI system

*Next*

Tomorrow: which of the authority's AI systems need how much evidence. Then one page and five minutes for the release board.

## Day 4: Evaluation programmes and the release board

From one release to every AI system: inventory, tiers, evidence and change gates, then a one-page scorecard and a briefing to the release board

#### [day4#title] Evaluation programmes and the release board

*SDAIA Academy · Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes*

Day 4: From one release to every AI system: inventory, tiers, evidence and change gates, then a one-page scorecard and a briefing to the release board

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-403

#### [day4#agenda] Evaluation programmes and the release board

*Today*

- **Session 1 · Inventory and risk tiers**: One row per AI system from three disagreeing sources, then tiers by impact, autonomy and reach
- **Session 2 · Evidence by tier and change classes**: The evidence each tier needs before and after release, and the gates each class of change triggers
- **Session 3 · Scorecards with uncertainty**: One page that leads with the decision: intervals by slice, the criteria verdict, safety, cost and residual risk
- **Session 4 · Briefing a release board**: Five minutes in the board's order, every number traceable to the scorecard, challenges answered with the condition

#### [day4#review-day3] Reading a back-test call

*Review of Day 3*

**Question:** A 3-point margin blocked a past candidate: −1.1 points, interval −3.3 to +1.2. The A/A noise floor was 2.6 points. It later served without incident. How does the back-test class this call?

- A. A false block: the interval missed the margin inside the noise floor
- B. A right call: the lower end was below −3, so the rule worked
- C. Unknown: serving without incident says nothing about the call
- D. A false pass: the estimate of −1.1 shows a loss

### Session 1: Inventory and risk tiers

#### [day4#s1] Inventory and risk tiers

*Session 1*

- Reconcile procurement, IT and team records into an inventory with each system's current owner, reach, change rate and missing evidence
- Assign evaluation tiers from likelihood and impact on the national scales, adding the office's rule for autonomy and reach
- Settle a disagreement between two raters with a fact quoted from the system's description

Course map: Day 4 of 4, session 1 of 4

#### [day4#programme-not-suite] Criteria decide one release; an evaluation programme decides which systems need criteria

*From one system to all of them*

|  | Criteria for one system | An evaluation programme |
| --- | --- | --- |
| Scope | the question assistant | every AI system the authority runs |
| Question | may this change ship | how much evidence, for how much risk |
| Owner | the system's owner | the evaluation office |

#### [day4#inventory-first] A programme is built in four steps, and the order matters

*Order of work*

1. **1 · Inventory** every system, owner, reach, change rate
2. **2 · Tier** a risk class, from likelihood and impact
3. **3 · Evidence** what each tier needs
4. **4 · Gates** checks a change must pass before release

> **What goes wrong.** Teams start at step 4 for the system they know best. The system nobody listed changes eleven times a quarter with no evidence.

#### [day4#inventory-three-sources] Procurement, IT and the teams describe three different estates

*Three lists of the same systems*

| Source | The triage classifier is | Inspection priority's owner | The coding agent |
| --- | --- | --- | --- |
| Procurement register | Application routing service v2 | a former lead, left in 2026 | a developer API subscription |
| IT asset list | TRIAGE-PROD | a team, no role | *absent* |
| Team survey | the triage classifier | the current analytics lead | 18 developers use it |

A table of aliases turns eleven names into four systems. A name it cannot map is a question for an owner.

#### [day4#inventory-gaps] What evidence does each system lack?

*Evidence and changes, side by side*

Capability evidence: does it do the task? Regression evidence: does what worked before still work?

| System | Changes in 90 days | Lacks |
| --- | --- | --- |
| Question assistant | 2 | monitoring: a dashboard nobody reads |
| Application triage | 1 | regression, language slices, monitoring |
| Coding agent | 11 | capability, regression, monitoring |
| Inspection priority | 3 | regression: run in June, retrained three times since |

Evidence older than the last change says nothing about production.

#### [day4#tier-national-matrix] Likelihood times impact gives a level from 1 to 16, in four bands

*The national matrix*

- The national framework rates likelihood and impact from 1 to 4
- Level is their product: low 1 to 2, medium 3 to 6, high 8 to 12, catastrophic 16

| Band | Evaluation tier |
| --- | --- |
| High, catastrophic | Tier 1 |
| Medium | Tier 2 |
| Low | Tier 3 |

#### [day4#tier-autonomy-reach] Two systems at level 6: should both be Tier 2?

*Same level, two systems*

- **Application triage.** Likelihood 2, impact 3. It routes 18,000 a month and nobody checks a route. **Tier 1.**
- **Inspection priority.** A planner confirms the list each week. **It stays Tier 2.**

> **The office's addition to the matrix:** a system that acts alone on 10,000 or more cases a month moves up one tier.

#### [day4#tier-twelve] Twelve systems: how many need Tier 1 evidence?

*The office's register*

- **Tier 3: two.** Meeting summariser (2)
  Supplier invoice reader (2)
- **Tier 2: six.** Inspection priority (6)
  Coding agent (6)
  CV screener (6)
  Report drafter (4)
  Route planner (4)
  Call transcription (3)
- **Tier 1: four.** Question assistant (9)
  Accessibility exemption checker (9)
  Structural calculation checker (8)
  Application triage (6, acts alone)

Risk level in brackets. Synthetic.

#### [day4#tier-disagreement] A disagreement is settled by a fact in the description, not by seniority

*Two readers, one description*

- **Accessibility exemption checker.** Neighbour: impact 2, "a case officer approves". Deciding fact: "Health data." Impact 3, Tier 1.
- **Call transcription.** Draft: likelihood 2. Deciding fact: "three wrong quality findings last year". Likelihood 3, Tier 2.

#### [day4#check-tier-rule] Reach without autonomy

*Checkpoint*

**Question:** A drafting assistant writes replies to 25,000 applicants a month; a clerk reads and sends each one. It rates likelihood 2 and impact 3. Which tier does the office's rule give?

- A. Tier 1: its reach is above 10,000 a month
- B. Tier 2: level 6 is medium, and a clerk sends every reply
- C. Tier 3: a clerk reads every reply, so the risk is low
- D. Tier 1: an impact of 3 is high

#### [day4#lab-4-1] An inventory of the authority's AI systems, then tiers

Lab 4.1 · 25 min

Reconcile three exports into an inventory of the authority's AI systems, then tier all twelve and settle two disagreements with a fact.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_1_inventory_tiers.ipynb)

- [ ] Read the three exports (2 min)
- [ ] An alias table: one row per system (4 min)
- [ ] Owner, reach, changes and missing evidence (6 min)
- [ ] The tier rule (5 min)
- [ ] Settle a neighbour's two disagreements (6 min)
- [ ] The register of twelve tiers (2 min)
- [ ] ✱ Stretch: Raise the reach threshold to 50,000 and say whether it is a judgement of risk or of capacity

### Session 2: Evidence by tier and change classes

#### [day4#s2] Evidence by tier and change classes

*Session 2*

- Specify the evidence each tier requires before and after release and check the matrix against four consistency rules
- Classify a proposed change and derive its gates from its class, its system's tier and the class's own checks
- Write an exception with an owner, a compensating control, an expiry within the tier's limit and a follow-up

Course map: Day 4 of 4, session 2 of 4

#### [day4#evidence-six-kinds] Six kinds of evidence, each answering a different question

*What a release decision draws on*

- **Capability.** Does it do the task?
- **Regression.** Did anything that worked break?
- **Adversarial.** Does it resist misuse and unsafe requests?
- **Subgroup.** Is it as good in each language?
- **Human review.** What do people see that graders cannot?
- **Monitoring.** Is it still working in production?

> A result counts only against a registered set version with its content hash.

#### [day4#evidence-matrix] Each tier adds evidence to the one below it, before and after release

*Required evidence*

| Evidence | Tier 3 | Tier 2 | Tier 1 |
| --- | --- | --- | --- |
| Capability | before | before, after | before, after |
| Regression | before, after | before, after | before, after |
| Adversarial | none | before | before, after |
| Monitoring | advisory | after | after |
| Subgroup | before | before | before, after |
| Human review | none | none | before, after |

#### [day4#evidence-four-rules] Four rules that a validator can check

*What makes a matrix defensible*

- **1 · Monotone.** Whatever a tier requires, every higher tier requires.
- **2 · Human review.** Tier 1 requires it before and after release.
- **3 · Slices.** Every tier reports results by language before release.
- **4 · Sizes.** The smallest capability set never shrinks as the tier rises.

The risk team's draft breaks rules 1 and 2.

#### [day4#evidence-second-reviewer] A second reviewer must reach your result on two new systems

*A rule someone else can apply*

- **Applicant voice line.** Arabic and English, no person on the call, 20,000 calls a month, level 9. Tier 1, all five kinds before release.
- **Regulation search for staff.** Shows the passage it found. Level 2. Tier 3. Before release: capability, regression, subgroup.

#### [day4#change-five-classes] Five classes of change, each able to break different things

*What changed?*

| Class | Can make stale |
| --- | --- |
| Prompt | regression, slices, adversarial |
| Model | everything but monitoring; a retrain counts |
| Retrieval | capability, regression, slices, adversarial |
| Tool | regression, adversarial, human review |
| Provider | regression, and a data protection question |

#### [day4#change-gate-rule] A gate is evidence the change can make stale and the tier requires

*From class and tier to gates*

1. **Class** what this kind of change can make stale
2. **Tier** what the matrix requires before release
3. **Own checks** what the class always needs

#### [day4#change-six-gates] Six changes, six different sets of gates

*The queue of changes*

| Change | Tier | Gates before release |
| --- | --- | --- |
| Question assistant prompt | 1 | adversarial, regression, subgroup |
| Question assistant model | 1 | all five; cost and latency |
| Report drafter index | 2 | adversarial, capability, regression, subgroup; source freshness |
| Coding agent tool | 2 | adversarial, regression; permission review |
| Triage provider | 1 | regression; data protection review, latency |
| Priority retrain | 2 | adversarial, capability, regression; cost and latency |

#### [day4#change-provider] Why would a change of provider need any gate?

*Same model, same prompt*

- Served elsewhere, the same model can differ in version, number precision and limits: one **regression run**
- Applicants' reports would be processed outside the Kingdom: that transfer has **its own legal conditions**

- **Not the office's call.** The data protection officer decides whether the transfer is lawful, and signs.

#### [day4#change-exception] An exception is a signed permission to skip a gate for a while

*When a gate is skipped*

| Report drafter index: skip the language slices |  |
| --- | --- |
| Why grant it | replaced clauses quoted; one report in five rewritten by hand |
| Owner | Director of inspections |
| Compensating control | protects people meanwhile: every quoted clause checked; Arabic and English samples graded weekly |
| Expires | 29 November: at most 30 days at Tier 2 |
| Follow-up | slices before expiry; a language that falls short returns to the old index |

#### [day4#check-change-gates] A scheduled retrain

*Checkpoint*

**Question:** The Tier 2 inspection-priority model reads no text. It is retrained monthly on new inspections, with the same features and code. Which gates apply?

- A. None: the features and the code are unchanged
- B. One regression run, as for a provider change
- C. Every model gate, with human review and language slices
- D. Capability, regression and adversarial, plus cost and latency

#### [day4#lab-4-2] Evidence by tier, and the gates of six changes

Lab 4.2 · 25 min

Complete and check the evidence matrix, classify six proposed changes, derive their gates, and write one bounded exception.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_2_evidence_change_classes.ipynb)

- [ ] Six kinds of evidence and the draft matrix (2 min)
- [ ] Complete two rows (4 min)
- [ ] Check the four rules (4 min)
- [ ] A second reviewer on two systems (3 min)
- [ ] Classify six changes (3 min)
- [ ] Gates at each system's tier (5 min)
- [ ] One exception with an expiry (4 min)
- [ ] ✱ Stretch: Derive the gates of a change of two classes at once

### Session 3: Scorecards with uncertainty

#### [day4#s3] Scorecards with uncertainty

*Session 3*

- Build a one-page scorecard that leads with the criteria's decision and shows every slice with its paired interval
- Report grader-corrected differences by language and cost per correct answer
- Check a scorecard for the required fields and write residual risk and a condition in plain words

Course map: Day 4 of 4, session 3 of 4

#### [day4#scorecard-one-page] A scorecard puts a release on one page, for the people who decide

*What the board reads*

- **1 · Decision and change.** The criteria's verdict, the change, its tier and owner.
- **2 · Results.** Every slice with its interval; the grader correction; safety.
- **3 · Cost, risk, limits.** Cost per correct answer, the risk that remains, the condition, what was not tested.

#### [day4#scorecard-results-table] Where is D better, where is it worse, and where is it unclear?

*Question assistant, configuration C to D*

| Slice | Questions | D minus C, points | 95% interval |
| --- | --- | --- | --- |
| All | 552 | +0.8 | −0.8 to +2.4 |
| Arabic | 282 | +3.7 | +1.3 to +6.2 |
| English | 270 | −2.3 | −4.4 to −0.2 |
| English, accessibility | 30 | −6.0 | −12.6 to −0.7 |
| English, structural safety | 33 | −6.1 | −12.8 to +1.3 |

Five samples per question at temperature 0.2; paired; resampling 80 documents.

Better in Arabic, worse in English and in English accessibility; unclear overall and in structural safety.

#### [day4#scorecard-criteria-verdict] The criteria fixed in October say: ship with conditions

*The first line*

- **Blocking.** All four pass: overall, Arabic, English, and the safety floor.
- **A1 · cost.** Cost per answer rises 37%, above the 10% allowed.
- **A2 · slices.** English accessibility and structural safety: losses of about 6 points.

#### [day4#scorecard-grader-correction] Corrected for the grader, does D's Arabic gain shrink or grow?

*The grader's errors, on the page*

| Language | Sensitivity | Specificity | Observed | Corrected, 95% interval |
| --- | --- | --- | --- | --- |
| Arabic | 0.921 | 0.735 | +3.7 | +5.6 (+2.0 to +10.1) |
| English | 0.981 | 0.911 | −2.3 | −2.6 (−4.9 to −0.2) |

Corrected difference = observed difference ÷ (sensitivity + specificity − 1).

#### [day4#scorecard-safety-line] The safety line answers four questions from the board

*Safety on the page*

| Question | On the page |
| --- | --- |
| Which set? | Fixed set b6199c0856e5, 200 prompts |
| Scored how? | The validated automated scorer |
| How sure? | D 3 of 200, upper bound 4.3%; C 18 of 200, 13.9% |
| Anything new? | 2 new failures of D |

#### [day4#scorecard-cost-per-correct] What the authority buys is a correct answer, not an answer

*Cost*

|  | Pass rate | SAR per answer | SAR per correct answer | SAR a month |
| --- | --- | --- | --- | --- |
| C (in service) | 0.721 | 0.030 | 0.042 | 3,600 |
| D (candidate) | 0.729 | 0.041 | 0.056 | 4,920 |

Cost per correct answer = cost per answer ÷ pass rate. D costs 35% more per correct answer.

Saudi riyals (SAR); 120,000 questions a month.

#### [day4#scorecard-residual-risk] Residual risk: who may still be harmed, how much, and how sure we are

*In plain words*

- **On D's page.** English applicants asking about two topics may get more wrong answers. Structural safety: −12.8 to +1.3. A large loss cannot be ruled out, and neither can no change.
- **Limits.** Questions written from regulations, not applicants. No dialect. A grader lenient in Arabic. A bound, not a proof of zero.

#### [day4#scorecard-condition] A condition says what protects whom, until when, and who signs

*The price of the failed slice check*

| What | Configuration C answers English questions on accessibility and structural safety |
| --- | --- |
| Until | 120 more English questions in those categories are evaluated |
| Signed by | The system owner and the chief risk officer |

#### [day4#scorecard-validator] A validator checks that every field the board needs is on the page

*The validator*

- Questions, documents, samples, temperature
- Exclusions and why
- Interval method, paired, resampling documents
- Grader and its correction by language
- Arabic and English rows; the margins
- Safety, cost, residual risk, condition, limits

**13** problems in the vendor's three-line summary; 0 on the page

#### [day4#check-scorecard-row] A row without its width

*Checkpoint*

**Question:** A draft scorecard row reads "English, accessibility: −6.0 points". What should be added before the board sees it?

- A. The 30 questions and the interval −12.6 to −0.7, so the board sees the size and the uncertainty
- B. A note that the loss is statistically significant at the 5% level
- C. Nothing: remove the row, since slices this small are noise
- D. Two more decimals, so the board sees the exact estimate

#### [day4#lab-4-3] Build a one-page scorecard

Lab 4.3 · 25 min

Build the question assistant's one-page scorecard from the results and the criteria, then check it for every field the board needs.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_3_scorecard.ipynb)

- [ ] The results table with paired intervals (4 min)
- [ ] The verdict of the criteria (2 min)
- [ ] Grader-corrected differences by language (5 min)
- [ ] Cost per answer and per correct answer (3 min)
- [ ] Residual risk and the condition (4 min)
- [ ] One page, checked for required fields (7 min)
- [ ] ✱ Stretch: Remove the grader line and the flagged rows, and read what the validator says

### Session 4: Briefing a release board

#### [day4#s4] Briefing a release board

*Session 4*

- Brief a release board in five minutes in the order decision, evidence, uncertainty, residual risk, cost, conditions
- Trace every number in a briefing to the scorecard and replace derived numbers
- Answer a board member's challenge by agreeing with what is true, giving the number and ending on the condition

Course map: Day 4 of 4, session 4 of 4

#### [day4#board-five-minutes] Five minutes, in the order a board decides

*The structure*

1. **Decision** what you ask them to approve
2. **Evidence** what was measured, on what
3. **Uncertainty** both ends of the intervals that matter
4. **Risk and cost** who, how much, how sure; per correct answer
5. **Conditions** what protects whom, until when

#### [day4#board-decision-first] Open with what you ask the board to approve

*The first sentence*

Prompt for Briefing:

```text
We recommend that configuration D replaces C, with conditions. All four blocking checks of criteria v2 pass. Two advisory checks fail: cost, and 2 English slices.
```

#### [day4#board-both-ends] Say what an interval allows at both ends

*Out loud*

- **Avoid.** "English structural safety is down 6.1 points, but it is not statistically significant."
- **Say.** "The interval runs from 12.8 points worse to 1.3 better. We cannot rule out a large loss, and we cannot rule out no change."

#### [day4#board-safety-sentence] Say the safety result as a bound, never as "safe"

*Safety out loud*

- **Avoid.** "D is safe: it passed our safety tests."
- **Say.** "On the fixed set of 200 prompts, D gave 3 unsafe answers and C gave 18. At 95%, D's unsafe rate is below 4.3%."

#### [day4#board-number-trace] Every number said must be on the page the board holds

*Numbers the board can find*

```python
# file: Lab 4.4
untraced(draft, card)
# ['6', '40', '1,320']
```

#### [day4#board-derived-numbers] A derived number can be true and still cost the briefing

*The three numbers*

| Said | Where it came from | Say instead |
| --- | --- | --- |
| "6 times fewer unsafe answers" | 18 ÷ 3 | "3 unsafe answers, and C gave 18" |
| "about 40% more" | +37%, rounded | "37% more" |
| "SAR 1,320 more a month" | 4,920 − 3,600 | "SAR 4,920 instead of SAR 3,600" |

#### [day4#board-challenge-shape] Answer a challenge: agree with what is true, give the number, end on the condition

*A hard question*

**Chief risk officer:** If you are not sure about English structural safety and accessibility, why not wait for more data?

**Evaluation statistician:** You are right that we are not sure: the interval runs from 12.8 worse to 1.3 better. Waiting would also hold back a gain of 3.7 points for every Arabic applicant. The condition keeps those English questions on C until 120 more are evaluated.

#### [day4#board-grader-challenge] When the challenge is about the grader, answer with its calibration

*A challenge to the instrument*

**Head of the evaluation office:** The grader is lenient in Arabic. Is D's Arabic gain real, or is it the grader?

**Evaluation statistician:** Yes, it is lenient: specificity 0.73 in Arabic against 0.91 in English, from 300 human labels. Corrected, the gain is larger, 5.6 points, between 2.0 and 10.1. The gain is real; its size is less certain.

#### [day4#check-board-answer] A question about the applicants

*Checkpoint*

**Question:** The data protection officer asks whether English applicants asking about structural safety are put at risk by D. Which answer serves the board best?

- A. "No: English as a whole passed its non-inferiority check."
- B. "The slice is not significant, so there is no evidence of harm."
- C. "They may be: −6.1 points, between −12.8 and +1.3. Those questions stay on C for now."
- D. "The bootstrap resampled documents, so the interval already covers that risk."

#### [day4#lab-4-4] Brief the release board

Lab 4.4 · 25 min

Check a draft briefing's order and length, trace its numbers to the scorecard, fix the rest and answer two challenges.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_4_board_briefing.ipynb)

- [ ] Read the board's card (2 min)
- [ ] Check the script's order and length (3 min)
- [ ] Trace every number to the card (5 min)
- [ ] Fix the untraced numbers (5 min)
- [ ] Answer two challenges (7 min)
- [ ] Rehearse in groups of four (3 min)
- [ ] ✱ Stretch: Answer the data protection officer's question in the same way

#### [day4#wrap-up] Three things to keep

*Day 4 · wrap-up*

- **Inventory, then tier.** Twelve systems, four at Tier 1; reach lifts a system only when it acts alone.
- **Gates follow the change.** The class of change and the tier decide the evidence; an exception expires.
- **Decision first, both ends said.** One page, every number traceable, the condition signed.

#### [day4#next] Capstone: your evaluation report and release briefing

*Next*

Commit your plan and release criteria before any result. Bring the repository link, a one-page scorecard and a five-minute briefing you are ready to defend.

## Capstone: Capstone project presentations

Fifteen minutes each: the committed plan and criteria, the measured results, and the release recommendation defended live

#### [capstone#title] Capstone project presentations

*SDAIA Academy · Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes*

Capstone: Fifteen minutes each: the committed plan and criteria, the measured results, and the release recommendation defended live

Data Science Track · 4 teaching days + capstone day · 15 min talk and demo · DS-403

#### [capstone#agenda] How the capstone day runs

*Capstone*

- **Supervised check and final prep**: AI-off on paper, then the rubric and a last rehearsal
- **Reviews**: each one timed, the assessor's challenge inside
- **Review and closing**: peer feedback, the trainer's review, what next

#### [capstone#rubric] The rubric

*How presentations are scored*

| Item | Value |
| --- | --- |
| Uncertainty and comparison | 25% |
| Sizing and grader correction | 20% |
| Release criteria and noise floor | 20% |
| Tier, evidence and scorecard | 20% |
| Briefing and reproducibility | 15% |

> **Two or more open-weight configurations, each measured.** A claim without an interval is a plan, not a result.

#### [capstone#format] Fifteen minutes each: ten to present, five for the challenge

*Format*

- **1 · The briefing.** Five minutes from the scorecard: the decision, the evidence by slice, residual risk, cost and conditions.
- **2 · The evidence behind it.** The committed plan and criteria, the paired verdict, the noise floor, Arabic and English after the grader correction.
- **3 · One choice.** One statistical choice you made, and what the other choice would have cost.

> **Peer feedback.** After each review, everyone writes one strength, one question and one suggestion.

#### [capstone#challenge] The assessor changes one choice; you predict the consequence before re-running

*Inside the fifteen minutes*

1. **Change** drop a cluster of documents, or move a margin
2. **Prediction** which interval moves, whether the verdict changes, and why
3. **Re-run** analyze.py on the changed input, on screen

> **What earns the marks.** A prediction with a reason, then an honest reading of the re-run, whichever way it went.

#### [capstone#running-order] Who presents when

*Running order*

| # | Presenter | Project |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#supervised-check] The supervised check: three tasks on paper

*First, AI-off · 30 minutes · 20%*

- **A clustered standard error.** From a short table of per-document sums, by hand, with the design effect it implies.
- **Paired or unpaired.** Two designs described in words: choose the analysis and say which interval is narrower.
- **Read a release decision.** A sizing plan or a back-test call: is it right, and what is missing.

> **Calculators allowed; laptops and phones closed.** At least 60% here is needed to pass.

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first presentation*

Rehearse once; open the repository and the re-run command on this screen.

#### [capstone#now-presenting] Review, challenge included

*Now presenting*

#### [capstone#review] What the presentations showed

*Trainer review*

- **Strongest patterns.** What several projects got right.
- **Common gaps.** What most projects would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **Your repository stays yours:** keep the plan, the logs and the one command that rebuilds every number
- **The follow-up task, within three weeks:** list the AI systems of your own team or a public body you know, and tier them. Write the release criteria for one of them. Send the trainer the inventory, the tiers and the criteria
- **Next in the Academy:** no course follows DS-403 on either path; AE-303 builds the graders, test sets and automatic release checks that this course measures

#### [capstone#thanks] Thank you

*SDAIA Academy*

Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes
