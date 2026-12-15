# [Your title]: an evaluation of [configurations] and a release recommendation

## The recommendation

One sentence: what was compared, on which population, the criteria's decision and any condition. Link to `scorecard.md`.

## Plan and release criteria

Link to `plan.json` and the commit that added it. The blocking and advisory checks, their margins and the safety floor. Amendments, each with its date and reason.

## Population and items

What the questions represent; how many; from how many source documents; languages; any exclusions.

## Configurations and budgets

| Configuration | Model | Prompt | Serving | Samples per question | Temperature | Max output tokens | Prompt variants tried |
|---|---|---|---|---|---|---|---|

Overlap check between your test questions and anything a configuration saw (few-shot examples, tuning data), with Arabic normalisation.

## Results

| Configuration | Score | 95% CI (clustered) | Design effect |
|---|---|---|---|

Paired difference, its interval and the verdict against the minimum effect. Adjusted intervals if more than two configurations.

## Sizing

The questions needed for the minimum effect at 80% power, by formula and by simulation, and what the next evaluation should change.

## Grader and correction

The grader, its sensitivity and specificity per language from your human labels, with intervals; corrected and uncorrected scores by language, with intervals that carry the calibration's uncertainty.

## By language

| Configuration | Arabic (95% CI) | English (95% CI) | Gap (95% CI) | Gap after correction |
|---|---|---|---|---|

## Criteria applied

| Check | Kind | Measured (95% CI) | Margin or floor | Result |
|---|---|---|---|---|

The A/A noise floor (half-width of the baseline against itself) next to each margin, and what you would change if a margin sits inside it.

## Tier and evidence

The system's impact, autonomy and reach, its tier, the evidence that tier requires before and after release, and which of it this evaluation provides.

## Small sets

Any slice or safety set under a few hundred items, with Wilson, Jeffreys or Clopper-Pearson intervals.

## What is untestable here

Claims these data cannot decide, and the evaluation that would.

## Reproduce

The commands that rebuild every number from `logs/`.

## Verification note

The AI outputs you relied on (code, text, analysis), and how you checked each one.
