---
course: "Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes"
code: "DS-403"
version: "2027.4.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-403/slides/day1.html"
---

# Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes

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
- **One group of questions.** A slice, such as heritage-area questions in Arabic: 37.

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
