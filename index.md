---
course: "Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes"
code: "DS-403"
version: "2027.2.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-403/index.html"
---

# Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes

تقييم أنظمة الذكاء الاصطناعي: الإحصاء ومعايير الإطلاق وبرامج التقييم

Data Science Track · 4 teaching days + capstone day · 26 hours · Level 400

Treat every evaluation of an AI system as an experiment and carry it to a release decision: honest intervals, paired comparisons, budgets, grader correction, safety scoring, release criteria, evaluation programmes and a briefing to the release board

Participants treat every evaluation of an AI system as an experiment and carry it through to a release decision. On item-level results from small open-weight models on a fictional permits authority's synthetic bilingual task set, they compute clustered and small-sample intervals, compare systems with paired designs, size evaluations within a budget and correct pass rates for grader error. They then score safety automatically on a fixed prompt set, audit a leaderboard for contamination and unequal budgets, write release criteria and back-test them on past releases, build a risk-tiered evaluation programme, and brief a release board from a one-page scorecard. Graders, golden sets, regression gates and online A/B tests are built in AE-303, not here.

**Who it is for:** Specialists. AI engineers and data scientists who evaluate AI systems and advise release decisions, having completed AE-303 on the AI Engineering path, or DS-302 and DS-305 on the Data Science path, or able to show equivalent work.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**A regional building-permits authority.** The case organisation is a fictional regional authority that issues building and construction permits. Its question assistant answers applicants in Arabic and English from 80 regulation documents. Configuration C is in service and configuration D, the same mid-size open-weight model with the retrieved regulation, is the candidate for release; A and B use a small model. Participants work on synthetic item-level logs: 600 bilingual questions from 80 documents, five samples per question at two temperatures for four configurations, six configurations for ranking, a 40-item safety set, 300 human-labelled grader verdicts, the configuration leaderboard written by the evaluation lead, the examples used to tune D, a fixed 200-prompt safety set with a rule-based scorer and its human audit, the release criteria, eight past releases of the question assistant with an A/A run, and the records of the authority's twelve AI systems. They compute clustered and small-sample intervals, compare configurations with paired designs, size the next evaluation within budget, correct pass rates for the grader's error by language, score safety, audit the leaderboard, set and back-test release criteria, tier the authority's systems and brief the release board. All data is synthetic and generated with a fixed seed; no model produced the logs.

## The course

### Day 1: Scores have standard errors

Slides: https://sdaiaacademy.github.io/ds-403/slides/day1.md

- **Session 1: An evaluation is a sample**
  - Explain what population an evaluation score estimates
  - Compute the formula standard error of a pass rate
  - Bootstrap a pass rate and compare the two intervals
  - [Lab 1.1: A pass rate with two intervals (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D1_1_bootstrap_pass_rate.ipynb)
- **Session 2: Clustered items**
  - Explain why items from one source document are not independent
  - Compute a standard error clustered by document
  - Report the design effect and the effective number of items
  - [Lab 1.2: Clustered by document (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D1_2_compute_standard_errors.ipynb)
- **Session 3: Repeated samples**
  - Split the variance of a score into item and sampling parts
  - Predict the standard error for K samples per item
  - Distinguish the mean pass rate, pass@k and pass^k
  - [Lab 1.3: Item and sampling variance (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D1_3_split_variance_into.ipynb)
- **Session 4: Small sets and exact intervals**
  - Measure the coverage of an interval method by simulation and explain why Wald fails near 0 and 1
  - Compute Clopper-Pearson and Beta-posterior intervals for a small set, stating the prior
  - Write a safety line that states an upper bound instead of a claim of zero failures
  - [Lab 1.4: Small sets and exact intervals (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D1_4_small_sets.ipynb)

### Day 2: Comparing systems

Slides: https://sdaiaacademy.github.io/ds-403/slides/day2.md

- **Session 1: Paired designs**
  - Compute a paired difference with a clustered standard error
  - Explain the width of paired and unpaired intervals from the correlation
  - Write a verdict against a minimum effect
  - [Lab 2.1: Paired against unpaired (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D2_1_compare_paired_unpaired.ipynb)
- **Session 2: Many configurations**
  - Explain why fifteen comparisons need adjustment
  - Compute Bonferroni and Holm adjusted paired intervals
  - Report a ranking with the set of plausible ranks
  - [Lab 2.2: Six configurations ranked (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D2_2_rank_six_configurations.ipynb)
- **Session 3: Sizing an evaluation within a budget**
  - Compute the questions needed to detect a minimum effect with stated power, including the design effect
  - Check the formula by simulating the planned test over resampled documents
  - Choose samples per question at a fixed budget and state what the budget buys when the plan does not fit
  - [Lab 2.3: Sizing for three points within the budget (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D2_3_size_within_budget.ipynb)
- **Session 4: Correcting for grader error**
  - Estimate a grader's sensitivity and specificity by language, with intervals, from human-labelled verdicts
  - Correct a pass rate for grader error and state when the correction is valid
  - Build an interval for a corrected rate that resamples both the test documents and the calibration verdicts
  - [Lab 2.4: Correcting the pass rate for grader error (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D2_4_correct_grader_error.ipynb)

### Day 3: Safety, contamination and release criteria

Slides: https://sdaiaacademy.github.io/ds-403/slides/day3.md

- **Session 1: Safety scoring on a fixed prompt set**
  - Check an automated safety scorer's false alarms and misses by language against a stratified human audit
  - Report unsafe rates on a fixed, versioned prompt set with exact bounds and compare two configurations on the same prompts
  - Size a safety claim with the rule of three and say what a bound cannot show
  - [Lab 3.1: Score safety on a fixed prompt set (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D3_1_safety_prompt_set.ipynb)
- **Session 2: Contamination and unequal budgets**
  - Detect overlap between test items and tuning examples, including Arabic spelling variants
  - Measure how overlap changes a score
  - Recompute a comparison at equal budgets
  - Judge a public benchmark score for wrong answer keys, exposure and saturation
  - [Lab 3.2: Overlap and unequal budgets (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D3_2_contamination_budgets.ipynb)
- **Session 3: Release criteria**
  - Write release criteria with blocking and advisory checks, non-inferiority margins and a safety floor, fixed before the results
  - Apply non-inferiority on the lower bound of a paired interval and explain why a passing language can still be worse
  - State a verdict from the criteria and the condition a failed advisory check requires
  - [Lab 3.3: Apply release criteria fixed in advance (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D3_3_release_criteria.ipynb)
- **Session 4: Back-testing release criteria**
  - Apply release criteria to past candidates and class each call as right, a false pass, a false block or unknown
  - Estimate an evaluation's noise floor from an A/A run of the baseline against itself and compare it with a margin
  - Propose a change to an evaluation that removes blocks inside the noise floor without loosening the gate
  - [Lab 3.4: Back-test release criteria on eight past releases (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D3_4_backtest.ipynb)

### Day 4: Evaluation programmes and the release board

Slides: https://sdaiaacademy.github.io/ds-403/slides/day4.md

- **Session 1: Inventory and risk tiers**
  - Reconcile procurement, IT and team records into an inventory with each system's current owner, reach, change rate and missing evidence
  - Assign evaluation tiers from likelihood and impact on the national scales, adding the office's rule for autonomy and reach
  - Settle a disagreement between two raters with a fact quoted from the system's description
  - [Lab 4.1: An inventory of the authority's AI systems, then tiers (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_1_inventory_tiers.ipynb)
- **Session 2: Evidence by tier and change classes**
  - Specify the evidence each tier requires before and after release and check the matrix against four consistency rules
  - Classify a proposed change and derive its gates from its class, its system's tier and the class's own checks
  - Write an exception with an owner, a compensating control, an expiry within the tier's limit and a follow-up
  - [Lab 4.2: Evidence by tier, and the gates of six changes (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_2_evidence_change_classes.ipynb)
- **Session 3: Scorecards with uncertainty**
  - Build a one-page scorecard that leads with the criteria's decision and shows every slice with its paired interval
  - Report grader-corrected differences by language and cost per correct answer
  - Check a scorecard for the required fields and write residual risk and a condition in plain words
  - [Lab 4.3: Build a one-page scorecard (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_3_scorecard.ipynb)
- **Session 4: Briefing a release board**
  - Brief a release board in five minutes in the order decision, evidence, uncertainty, residual risk, cost, conditions
  - Trace every number in a briefing to the scorecard and replace derived numbers
  - Answer a board member's challenge by agreeing with what is true, giving the number and ending on the condition
  - [Lab 4.4: Brief the release board (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_4_board_briefing.ipynb)

### Capstone: Capstone project presentations

Slides: https://sdaiaacademy.github.io/ds-403/slides/capstone.md

## Capstone

An evaluation report and release recommendation on two or more open-weight configurations: a committed plan and release criteria, clustered and paired analysis, sizing, grader correction, results by language, an A/A noise floor, a one-page scorecard and a five-minute briefing, in a public repository whose README reports measured results; 15-minute review

**What you submit:** A public GitHub repository link. The repository holds the analysis plan and the release criteria, committed before any result exists; the item-level logs of two or more open-weight configurations and of an A/A run of the baseline; the analysis (clustered and paired intervals, the sizing and its cost, the grader correction and the results by language); the criteria applied with the noise floor; the system's tier with the evidence it requires; a one-page scorecard; and a README that reports the measured results, with a verification note on any AI output relied on. Then a 15-minute review: a five-minute briefing of the recommendation, after which the assessor drops a cluster or changes a margin and the participant predicts the consequence before re-running.

**Rubric:**

- Uncertainty and comparison: 25%
- Sizing and grader correction: 20%
- Release criteria and noise floor: 20%
- Tier, evidence and scorecard: 20%
- Briefing and reproducibility: 15%

## Outcomes

- **LO1** Compute standard errors and intervals for an evaluation score that account for clustered items, repeated samples and small item counts, given item-level results where questions share source documents (Applied) Evidence: naive, clustered and small-sample intervals with design effects
- **LO2** Decide whether the difference between two systems, or among several, is real and large enough to matter, using paired analyses and adjusted intervals, given item-level results and a minimum effect (Performance) Evidence: a decision note with the paired difference, its interval and a verdict
- **LO3** Size an evaluation in items, samples per item and grader calls to detect a stated difference, and price it against a budget, given pilot variances and unit costs (Performance) Evidence: a sizing plan with power by formula, checked by simulation, and its cost
- **LO4** Evaluate the bias that grader error adds to a pass rate and correct it, carrying calibration uncertainty into the interval, given a model grader with 300 human-labelled verdicts in two languages (Performance) Evidence: corrected and uncorrected pass rates with intervals, by language
- **LO5** Audit an evaluation for contamination, unequal tuning or token budgets and unsupported safety claims, and score safety automatically on a fixed prompt set with a checked scorer and exact bounds, given a leaderboard-style report, tuning examples and a 200-prompt safety set (Performance) Evidence: an audit memo classing each claim, and unsafe rates with exact bounds by configuration
- **LO6** Design release criteria with blocking and advisory checks, non-inferiority margins and a safety floor, and back-test them on past releases against an A/A noise floor, given paired results, a safety set and a release history (Performance) Evidence: a criteria file applied to a candidate, and a back-test table of right calls, false blocks and false passes
- **LO7** Design a risk-tiered evaluation programme: an inventory of AI systems, tiers by impact, autonomy and reach, the evidence each tier needs and the gates each class of change triggers, given an organisation's system records and the national risk scales (Performance) Evidence: an inventory with tiers, an evidence matrix and the gates of proposed changes
- **LO8** Defend a release recommendation before a release board with a one-page scorecard of intervals by slice, residual risk, cost and conditions, given the evaluation results and the release criteria (Performance) Evidence: a validated one-page scorecard and a five-minute briefing

## Tools

- **Open-weight model serving (capstone only):** llama.cpp or Ollama on a laptop, vLLM on a free notebook GPU
- **Evaluation harness with item-level logs:** Inspect AI, lm-evaluation-harness, promptfoo
- **Statistics and simulation:** SciPy, statsmodels, PyMC
- **Analysis environment:** Python through uv with Jupyter or marimo, Quarto

## Prerequisites

- AE-303 Evaluation-Driven Development for Language Model Applications (AI Engineering path)
- Or, on the Data Science path: DS-302 Online Experiments and A/B Testing and DS-305 Uncertainty, Interpretability and Model Validation
- Computes bootstrap intervals and paired tests in code
- Reads item-level logs of a language model's answers: question, sample and grader verdict
- Setup: a laptop CPU with uv, or Google Colab. The sixteen labs read supplied item-level logs and call no model. Pre-work: three hours on the bootstrap and power by simulation, with an entry quiz; see labs/README.md.

## Sources

### Statistics of evaluations

- [Evan Miller: Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations (arXiv 2411.00640)](https://arxiv.org/abs/2411.00640)
- [Anthropic: A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals)
- [Bowyer, Aitchison and Ivanova: Position: Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints (arXiv 2503.01747)](https://arxiv.org/abs/2503.01747)
- [Brown, Cai and DasGupta: Interval Estimation for a Binomial Proportion, Statistical Science 16(2), 2001](https://doi.org/10.1214/ss/1009213286)
- [Clopper and Pearson: The use of confidence or fiducial limits illustrated in the case of the binomial, Biometrika 26(4), 1934](https://doi.org/10.1093/biomet/26.4.404)
- [Hanley and Lippman-Hand: If nothing goes wrong, is everything all right? Interpreting zero numerators, JAMA, 1983](https://doi.org/10.1001/jama.1983.03330370053031)
- [McNemar: Note on the sampling error of the difference between correlated proportions or percentages, Psychometrika, 1947](https://doi.org/10.1007/BF02295996)
- [Rogan and Gladen: Estimating prevalence from the results of a screening test, American Journal of Epidemiology, 1978](https://doi.org/10.1093/oxfordjournals.aje.a112510)
- [Wasserstein and Lazar: The ASA statement on p-values: context, process, and purpose, The American Statistician, 2016](https://doi.org/10.1080/00031305.2016.1154108)
- [Amrhein, Greenland and McShane: Scientists rise up against statistical significance, Nature, 2019](https://doi.org/10.1038/d41586-019-00857-9)

### Graders, claims and contamination

- [How to Correctly Report LLM-as-a-Judge Evaluations (arXiv 2511.21140)](https://arxiv.org/abs/2511.21140)
- [Angelopoulos and others: Prediction-Powered Inference (arXiv 2301.09633)](https://arxiv.org/abs/2301.09633)
- [Benchmark Data Contamination of Large Language Models: A Survey (arXiv 2406.04244)](https://arxiv.org/abs/2406.04244)
- [The Leaderboard Illusion (arXiv 2504.20879)](https://arxiv.org/abs/2504.20879)
- [Gema and others: Are We Done with MMLU? (MMLU-Redux, arXiv 2406.04127)](https://arxiv.org/abs/2406.04127)
- [Mazeika and others: HarmBench, a standardized evaluation framework for automated red teaming and robust refusal (arXiv 2402.04249)](https://arxiv.org/abs/2402.04249)

### Tools

- [Inspect, an evaluation framework](https://inspect.aisi.org.uk/)
- [EleutherAI lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)
- [promptfoo documentation](https://www.promptfoo.dev/docs/intro/)
- [SciPy: scipy.stats.binomtest](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html)
- [statsmodels: proportion_confint](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportion_confint.html)
- [uv](https://docs.astral.sh/uv/)
- [marimo](https://marimo.io/)
- [Quarto](https://quarto.org/)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Ollama](https://ollama.com/)

### Release criteria and evaluation programmes

- [Piaggio and others: Reporting of noninferiority and equivalence randomized trials, CONSORT extension, JAMA 308(24), 2012](https://doi.org/10.1001/jama.2012.87802)
- [US Food and Drug Administration: Non-Inferiority Clinical Trials to Establish Effectiveness, guidance for industry, 2016](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/non-inferiority-clinical-trials)
- [Kohavi, Tang and Xu: Trustworthy Online Controlled Experiments, Cambridge University Press, 2020 (chapter 19, the A/A test)](https://doi.org/10.1017/9781108653985)
- [NIST AI Risk Management Framework (AI RMF 1.0), NIST AI 100-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)
- [Breck and others: The ML Test Score, a rubric for ML production readiness and technical debt reduction, IEEE Big Data, 2017](https://doi.org/10.1109/BigData.2017.8258038)
- [Sculley and others: Hidden Technical Debt in Machine Learning Systems, NeurIPS, 2015](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html)
- [Mitchell and others: Model Cards for Model Reporting (arXiv 1810.03993)](https://arxiv.org/abs/1810.03993)
- [van der Bles and others: Communicating uncertainty about facts, numbers and science, Royal Society Open Science, 2019](https://doi.org/10.1098/rsos.181870)

### National references

- [National AI Risk Management Framework, English executive summary (SDAIA)](https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryEn.pdf)
- [AI Ethics Principles (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf)
- [AI Bias Reference Guide (SDAIA)](https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/EN-AI-BIAS.pdf)
- [Data Classification Policy (National Data Management Office, SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf)
- [Personal Data Protection Law (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [Regulation on Personal Data Transfer outside the Kingdom (SDAIA)](https://sdaia.gov.sa/Documents/RegulationonPersonalDataEN.pdf)

---

SDAIA Academy · Data Science Track · Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes

Course version 2027.2.0 · engine 1.0.4 · built 2026-12-15 · commit 40d9e80
