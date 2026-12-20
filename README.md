<!-- academy:title -->
# Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes

تقييم أنظمة الذكاء الاصطناعي: الإحصاء ومعايير الإطلاق وبرامج التقييم

Data Science Track · SDAIA Academy · DS-403 · Level 400

Treat every evaluation of an AI system as an experiment and carry it to a release decision: honest intervals, paired comparisons, budgets, grader correction, safety scoring, release criteria, evaluation programmes and a briefing to the release board

Participants treat every evaluation of an AI system as an experiment and carry it through to a release decision. On item-level results from small open-weight models on a fictional permits authority's synthetic bilingual task set, they compute clustered and small-sample intervals, compare systems with paired designs, size evaluations within a budget and correct pass rates for grader error. They then score safety automatically on a fixed prompt set, audit a leaderboard for contamination and unequal budgets, write release criteria and back-test them on past releases, build a risk-tiered evaluation programme, and brief a release board from a one-page scorecard. Graders, golden sets, regression gates and online A/B tests are built in AE-303, not here.

**Format:** Intensive: 4 teaching days of four sessions and a capstone day, with a short revision list before Day 1 and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/ds-403/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Compute standard errors and intervals for an evaluation score that account for clustered items, repeated samples and small item counts, given item-level results where questions share source documents | Applied | naive, clustered and small-sample intervals with design effects |
| LO2 | Decide whether the difference between two systems, or among several, is real and large enough to matter, using paired analyses and adjusted intervals, given item-level results and a minimum effect | Performance | a decision note with the paired difference, its interval and a verdict |
| LO3 | Size an evaluation in items, samples per item and grader calls to detect a stated difference, and price it against a budget, given pilot variances and unit costs | Performance | a sizing plan with power by formula, checked by simulation, and its cost |
| LO4 | Evaluate the bias that grader error adds to a pass rate and correct it, carrying calibration uncertainty into the interval, given a model grader with 300 human-labelled verdicts in two languages | Performance | corrected and uncorrected pass rates with intervals, by language |
| LO5 | Audit an evaluation for contamination, unequal tuning or token budgets and unsupported safety claims, and score safety automatically on a fixed prompt set with a checked scorer and exact bounds, given a leaderboard-style report, tuning examples and a 200-prompt safety set | Performance | an audit memo classing each claim, and unsafe rates with exact bounds by configuration |
| LO6 | Design release criteria with blocking and advisory checks, non-inferiority margins and a safety floor, and back-test them on past releases against an A/A noise floor, given paired results, a safety set and a release history | Performance | a criteria file applied to a candidate, and a back-test table of right calls, false blocks and false passes |
| LO7 | Design a risk-tiered evaluation programme: an inventory of AI systems, tiers by impact, autonomy and reach, the evidence each tier needs and the gates each class of change triggers, given an organisation's system records and the national risk scales | Performance | an inventory with tiers, an evidence matrix and the gates of proposed changes |
| LO8 | Defend a release recommendation before a release board with a one-page scorecard of intervals by slice, residual risk, cost and conditions, given the evaluation results and the release criteria | Performance | a validated one-page scorecard and a five-minute briefing |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Scores have standard errors | An evaluation is a sample; Clustered items; Repeated samples; Small sets and exact intervals | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Comparing systems | Paired designs; Many configurations; Sizing an evaluation within a budget; Correcting for grader error | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Safety, contamination and release criteria | Safety scoring on a fixed prompt set; Contamination and unequal budgets; Release criteria; Back-testing release criteria | [`slides/day3.html`](slides/day3.html) |
| Day 4 | Evaluation programmes and the release board | Inventory and risk tiers; Evidence by tier and change classes; Scorecards with uncertainty; Briefing a release board | [`slides/day4.html`](slides/day4.html) |
| Capstone | Capstone project presentations |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**The case organisation** is a fictional regional authority that issues building and construction permits. Its question assistant answers applicants in Arabic and English from 80 regulation documents. Configuration C is in service and configuration D, the same mid-size open-weight model with the retrieved regulation, is the candidate for release; A and B use a small model.

Every lab works on synthetic data generated with fixed seeds by three scripts. `labs/prepare_data.py` writes the item-level logs: 600 bilingual questions from 80 documents, five samples per question at temperatures 0.2 and 0.8 for the four configurations, six configurations for ranking, a 40-item safety set, 300 human-labelled verdicts of the model grader, the configuration leaderboard written by the evaluation lead, and the examples used to tune D. `labs/prepare_release.py` writes a fixed 200-prompt safety set with a rule-based scorer and its human audit, the release criteria and the release board's material. `labs/prepare_programme.py` writes eight past releases of the question assistant with an A/A run, and the records of the authority's twelve AI systems. No model produced these data: they are drawn from a stated statistical model so that every planted problem has a known answer. The labs call no model and run on a laptop processor or in Google Colab.

| Role in the case (fictional) | What the role does |
|---|---|
| Director of digital services | Decides which configuration is released |
| Evaluation lead | Wrote the leaderboard audited on Day 3 |
| Labelling panel lead | Leads the bilingual human-labelling panel |
| Platform engineer | Owns serving and the grader budget |
| Data protection officer | Rules on the use of applicants' questions |
| Chief risk officer | Chairs the release board |
| Head of the evaluation office | Owns the evaluation programme of the authority's AI systems |
| Evaluation statistician | The participant's role |

<!-- academy:labs -->
## Labs

Every lab is a notebook in `labs/`. Open it in Google Colab from the course page, or run it locally with `uv`. Exercises raise `NotImplementedError` until they are done; the reference versions are in `labs/solutions/`.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | A pass rate with two intervals | [`D1_1_bootstrap_pass_rate.ipynb`](labs/D1_1_bootstrap_pass_rate.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D1_1_bootstrap_pass_rate.ipynb) |
| 1.2 | Day 1 · Session 2 | Clustered by document | [`D1_2_compute_standard_errors.ipynb`](labs/D1_2_compute_standard_errors.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D1_2_compute_standard_errors.ipynb) |
| 1.3 | Day 1 · Session 3 | Item and sampling variance | [`D1_3_split_variance_into.ipynb`](labs/D1_3_split_variance_into.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D1_3_split_variance_into.ipynb) |
| 1.4 | Day 1 · Session 4 | Small sets and exact intervals | [`D1_4_small_sets.ipynb`](labs/D1_4_small_sets.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D1_4_small_sets.ipynb) |
| 2.1 | Day 2 · Session 1 | Paired against unpaired | [`D2_1_compare_paired_unpaired.ipynb`](labs/D2_1_compare_paired_unpaired.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D2_1_compare_paired_unpaired.ipynb) |
| 2.2 | Day 2 · Session 2 | Six configurations ranked | [`D2_2_rank_six_configurations.ipynb`](labs/D2_2_rank_six_configurations.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D2_2_rank_six_configurations.ipynb) |
| 2.3 | Day 2 · Session 3 | Sizing for three points within the budget | [`D2_3_size_within_budget.ipynb`](labs/D2_3_size_within_budget.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D2_3_size_within_budget.ipynb) |
| 2.4 | Day 2 · Session 4 | Correcting the pass rate for grader error | [`D2_4_correct_grader_error.ipynb`](labs/D2_4_correct_grader_error.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D2_4_correct_grader_error.ipynb) |
| 3.1 | Day 3 · Session 1 | Score safety on a fixed prompt set | [`D3_1_safety_prompt_set.ipynb`](labs/D3_1_safety_prompt_set.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D3_1_safety_prompt_set.ipynb) |
| 3.2 | Day 3 · Session 2 | Overlap and unequal budgets | [`D3_2_contamination_budgets.ipynb`](labs/D3_2_contamination_budgets.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D3_2_contamination_budgets.ipynb) |
| 3.3 | Day 3 · Session 3 | Apply release criteria fixed in advance | [`D3_3_release_criteria.ipynb`](labs/D3_3_release_criteria.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D3_3_release_criteria.ipynb) |
| 3.4 | Day 3 · Session 4 | Back-test release criteria on eight past releases | [`D3_4_backtest.ipynb`](labs/D3_4_backtest.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D3_4_backtest.ipynb) |
| 4.1 | Day 4 · Session 1 | An inventory of the authority's AI systems, then tiers | [`D4_1_inventory_tiers.ipynb`](labs/D4_1_inventory_tiers.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_1_inventory_tiers.ipynb) |
| 4.2 | Day 4 · Session 2 | Evidence by tier, and the gates of six changes | [`D4_2_evidence_change_classes.ipynb`](labs/D4_2_evidence_change_classes.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_2_evidence_change_classes.ipynb) |
| 4.3 | Day 4 · Session 3 | Build a one-page scorecard | [`D4_3_scorecard.ipynb`](labs/D4_3_scorecard.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_3_scorecard.ipynb) |
| 4.4 | Day 4 · Session 4 | Brief the release board | [`D4_4_board_briefing.ipynb`](labs/D4_4_board_briefing.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_4_board_briefing.ipynb) |
<!-- /academy:labs -->

## Capstone

An evaluation report and release recommendation on two or more open-weight configurations: a committed plan and release criteria, clustered and paired analysis, sizing, grader correction, results by language, an A/A noise floor, a one-page scorecard and a five-minute briefing, in a public repository whose README reports measured results; 15-minute review

**Submission:** a public GitHub repository link. The repository holds the analysis plan and the release criteria, committed before any result exists; the item-level logs of two or more open-weight configurations and of an A/A run of the baseline; the analysis (clustered and paired intervals, the sizing and its cost, the grader correction and the results by language); the criteria applied with the noise floor; the system's tier with the evidence it requires; a one-page scorecard; and a README that reports the measured results, with a verification note on any AI output relied on. Then a 15-minute review: a five-minute briefing of the recommendation, after which the assessor drops a cluster or changes a margin and the participant predicts the consequence before re-running.

The starter is in `labs/capstone/`. The rubric: uncertainty and comparison 25, sizing and grader correction 20, release criteria and noise floor 20, tier, evidence and scorecard 20, briefing and reproducibility 15.

**Assessment.** The capstone repository (75%). The live review: the briefing, then a challenge to one statistical choice (25%). Passing: 70% overall, with at least 60% on the capstone rubric.

**AI use.** AI-off for the first standard error, done by hand. In labs an AI tutor may give hints, not finished code. In the capstone AI assistance is allowed, and every output relied on is checked in a verification note.

## Before Day 1

Revise four topics the course assumes: bootstrap intervals, paired tests, power by simulation, and reading item-level logs of a language model's answers. Run `labs/00_setup_check.ipynb` once. Then try some questions on the [practice page](https://sdaiaacademy.github.io/ds-403/practice.html) as a self-check: no marks.

## Prerequisites

- AE-303 Evaluation-Driven Development for Language Model Applications (AI Engineering path)
- Or, on the Data Science path: DS-302 Online Experiments and A/B Testing and DS-305 Uncertainty, Interpretability and Model Validation
- Computes bootstrap intervals and paired tests in code
- Reads item-level logs of a language model's answers: question, sample and grader verdict

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Open-weight model serving (capstone only):** llama.cpp or Ollama on a laptop, vLLM on a free notebook GPU
- **Evaluation harness with item-level logs:** Inspect AI, lm-evaluation-harness, promptfoo
- **Statistics and simulation:** SciPy, statsmodels, PyMC
- **Analysis environment:** Python through uv with Jupyter or marimo, Quarto
<!-- /academy:tools -->

<!-- academy:sources -->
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
<!-- /academy:sources -->

### National references

- National AI Risk Management Framework (SDAIA), English executive summary: https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/ExecutiveSummaryEn.pdf
- SDAIA AI Ethics Principles: https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf
- SDAIA AI Bias Reference Guide: https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/EN-AI-BIAS.pdf
- NDMO Data Classification Policy: https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf
