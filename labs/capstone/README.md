# Capstone starter: an evaluation report and release recommendation

The capstone of DS-403 is a statistical evaluation of **two or more open-weight configurations** that you run yourself, carried to a release recommendation in a **public GitHub repository**, then a 15-minute review that opens with a five-minute briefing.

## What the repository must hold

1. `plan.json` with the release criteria, **committed before any result exists**: the metric, the minimum effect, the clustering unit, the test, and the blocking and advisory checks with their margins and safety floor. `../data/reference/plan_C_vs_D.json` and `../data/release/criteria_v2.json` are worked examples. The commit date is checked. An amendment is a new dated commit with its reason.
2. The item-level logs of every run (`logs/*.csv`), one row per question, configuration and sample, including an **A/A run**: the baseline run twice, as two configurations.
3. The analysis: scores with clustered intervals and design effects, the paired comparison against your minimum effect, a sizing plan checked by simulation with its cost, the grader correction by language with intervals that carry the calibration's uncertainty, the slices by language, and the criteria applied as written with the A/A noise floor next to each margin.
4. The system's tier (impact, autonomy and reach, as in Lab 4.1) and the evidence that tier requires, with what your evaluation covers and what it leaves out.
5. `scorecard.md`: one page that leads with the decision, as in Lab 4.3; the briefing in the review follows it.
6. A README in the shape of `TEMPLATE_README.md`, reporting the measured results, with a verification note on any AI output you relied on.
7. The command that rebuilds every number from the logs.

## Serving the models

This course allows model serving in the capstone only; every lab before it reads supplied logs. Choose one; the runner speaks the same API (OpenAI-compatible chat completions) to all of them:

- **A laptop:** llama.cpp's `llama-server` or Ollama with a small open-weight instruct model. This downloads the model's weights to your machine: check its licence and size first.
- **A free notebook GPU:** vLLM in a free Colab or Kaggle GPU session.
- **No local resources:** a free hosted endpoint that serves open-weight models; put its key in an environment variable and its name in `api_key_env`.

## The starter

| File | What it does |
|---|---|
| `configs.example.json` | Two configurations of one model: a plain prompt and the retrieved regulation in the prompt. Copy it and fill in your endpoints and models |
| `run_eval.py` | Runs every configuration over the 600 questions of the case organisation, a regional building-permits authority, (`../data/items.csv`, `../data/documents.jsonl`), five samples each, and scores each answer by code (the first number must equal the reference). `--limit 20` for a smoke run; `--stub` runs a scripted stand-in model with no endpoint, to check your pipeline |
| `analyze.py` | Reads the logs and writes `results.md`: scores, paired comparison and verdict, sizing, slices by language and, with `--labels`, the grader correction |

```bash
uv run run_eval.py --config configs.json --out logs/run.csv --samples 5 --temperature 0.2
uv run analyze.py logs/run.csv --a baseline --b variant --min-effect 0.03 --labels labels.csv
uv run analyze.py logs/aa.csv --a baseline --b baseline_again --min-effect 0.03   # the A/A noise floor
```

For the A/A run, copy the baseline's entry in `configs.json` under a second name and run both: the half-width of their paired interval is the noise floor your margins must clear.

## The grader and the human labels

Scoring by code is exact for the authority's numeric questions. The rubric's grader criterion asks for a **model grader** as well, corrected with **your own human labels**: grade each answer with a second open-weight model (a binary pass or fail prompt), add its verdict to the logs as a 0/1 column `grader_pass` (when that column exists, `analyze.py` scores and corrects it instead of `correct`; without it the correction section is meaningless), label at least 100 answers per language yourself, and pass them to `analyze.py --labels` in the columns `language`, `human_pass`, `grader_pass`. On the authority's numeric questions your human label can be the code score: then the correction measures the model grader against it.

## Your own task set

You may use a task set of your own instead of the authority's, if its licence allows publishing the logs. It needs a cluster column (`doc_id`: the source the question was written from) and a `language` column. Real personal data never goes into the repository; apply the NDMO classification to anything you log.

## The review

Fifteen minutes. You brief the recommendation in five minutes from the scorecard, then show the evidence behind it and one statistical choice. The assessor then drops a cluster or moves a margin, and you predict the consequence before re-running.
