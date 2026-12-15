# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14", "matplotlib>=3.9"]
# ///

# %% [markdown]
# # Lab 2.4 · Correcting the pass rate for grader error
#
# Day 2 · Session 4 (Correcting for grader error) · 25 min.
#
# Every pass rate so far came from a model grader. The bilingual human-labelling panel labelled 300 of the answers by hand (150 Arabic, 150 English). You measure the grader as an instrument in each language, correct configurations C's and D's pass rates for its error, and build intervals that resample both the test questions (by document) and the 300 human-labelled verdicts, so the uncertainty of the calibration reaches the interval.
#
# **Tasks**
# - [ ] Sensitivity and specificity per language · 5 min
# - [ ] What overall agreement hides · 3 min
# - [ ] The correction formula and corrected rates · 5 min
# - [ ] A bootstrap over test questions and calibration verdicts · 8 min
# - [ ] The table: observed and corrected, by language · 4 min
# - [ ] ✱ Stretch · Find the observed rates at which the correction leaves 0 to 1

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-403.git"
    if not Path("/content/ds-403").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-403"], check=True)
    os.chdir("/content/ds-403/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("_tools").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import numpy as np
import pandas as pd
import permits as U

REF = U.reference("d2_4")

# %% [markdown]
# ## 1 · Sensitivity and specificity per language
#
# Sensitivity = P(grader passes | people pass); specificity = P(grader fails | people fail). Each is a proportion in its own column of the confusion table, so each gets a Wilson interval on its own count (Lab 1.4).
#
# ✏️ **Exercise** · Return a dict with `sens`, `sens_lo`, `sens_hi`, `spec`, `spec_lo`, `spec_hi`, `n_pos`, `n_neg` for one language.

# %%
calib = U.load("grader_calibration")


def grader_rates(g: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    pos, neg = g[g.human_pass == 1], g[g.human_pass == 0]
    tp, tn = int(pos.grader_pass.sum()), int((neg.grader_pass == 0).sum())
    s_lo, s_hi = U.wilson(tp, len(pos))
    c_lo, c_hi = U.wilson(tn, len(neg))
    return {"sens": tp / len(pos), "sens_lo": s_lo, "sens_hi": s_hi,
            "spec": tn / len(neg), "spec_lo": c_lo, "spec_hi": c_hi, "n_pos": len(pos), "n_neg": len(neg)}
    # END SOLUTION


# %%
rates = {}
for lang, g in calib.groupby("language"):
    try:
        rates[lang] = grader_rates(g)
    except NotImplementedError:
        rates[lang] = REF["grader"][lang]
    U.check(f"specificity in {lang}", rates[lang]["spec"], REF["grader"][lang]["spec"], 1e-9)
print(pd.DataFrame(rates).T.round(3).to_string())

# %% [markdown]
# ## 2 · What overall agreement hides
#
# The evaluation lead's report says the grader "agrees with the human panel on most verdicts". Agreement is dominated by the larger class (answers people pass), so it can be high while the grader passes a quarter of the bad Arabic answers.

# %%
agree = (calib.human_pass == calib.grader_pass)
print(f"overall agreement {agree.mean():.3f}; Arabic {agree[calib.language == 'ar'].mean():.3f}; English {agree[calib.language == 'en'].mean():.3f}")
print(f"share of bad Arabic answers the grader passes: {1 - rates['ar']['spec']:.1%}; English: {1 - rates['en']['spec']:.1%}")

# %% [markdown]
# ## 3 · The correction formula and corrected rates
#
# If the true pass rate is $\theta$, the grader passes a share $p = \theta\cdot sens + (1-\theta)(1-spec)$ of answers. Solve for $\theta$:
#
# $$\hat\theta = \frac{p + spec - 1}{sens + spec - 1}$$
#
# (Rogan and Gladen's estimator.) It needs $sens + spec > 1$: a grader no better than chance cannot be corrected.
#
# ✏️ **Exercise** · Write it.

# %%
def corrected(p: float, sens: float, spec: float) -> float:
    # BEGIN SOLUTION
    return (p + spec - 1) / (sens + spec - 1)
    # END SOLUTION


# %%
try:
    U.check("correction of 0.70 with sens 0.9, spec 0.7", corrected(0.70, 0.9, 0.7), 0.4 / 0.6, 1e-12)
    correct = corrected
except NotImplementedError:
    correct = U.corrected_rate
scores = {c: U.item_means(c, 0.2) for c in ("C", "D")}
rows = []
for c, t in scores.items():
    for lang in ("ar", "en"):
        p = t[t.language == lang].score.mean()
        r = rates[lang]
        rows.append({"config": c, "language": lang, "observed": p, "corrected": correct(p, r["sens"], r["spec"])})
point = pd.DataFrame(rows)
U.check("corrected Arabic rate of C", point.query("config == 'C' and language == 'ar'").corrected.iloc[0], REF["point"]["C_ar"], 1e-9)
print(point.round(4).to_string(index=False))

# %% [markdown]
# **Look at** the Arabic rows: the correction lowers them more, because the grader is more lenient in Arabic.
#
# ## 4 · A bootstrap over test questions and calibration verdicts
#
# Treating sens and spec as exact gives an interval that is too narrow: the Arabic specificity rests on fewer than 50 failed answers. Each replicate below resamples **documents** of the test set and, independently, the **calibration verdicts** of that language; recomputes sens, spec and the observed rate; and corrects. The spread carries both sources of uncertainty.
#
# ✏️ **Exercise** · Return an array of `B` corrected rates for one configuration and language.

# %%
def bootstrap_corrected(t: pd.DataFrame, lang: str, B: int, rng: np.random.Generator) -> np.ndarray:
    g = t[t.language == lang]
    by_doc = g.groupby("doc_id").score.agg(["sum", "count"])
    sums, cnts = by_doc["sum"].to_numpy(), by_doc["count"].to_numpy()
    cal = calib[calib.language == lang]
    h, v = cal.human_pass.to_numpy(), cal.grader_pass.to_numpy()
    out = np.empty(B)
    for b in range(B):
        # BEGIN SOLUTION
        pick = rng.integers(0, len(sums), size=len(sums))
        p = sums[pick].sum() / cnts[pick].sum()
        j = rng.integers(0, len(h), size=len(h))
        hb, vb = h[j], v[j]
        sens = vb[hb == 1].mean()
        spec = 1 - vb[hb == 0].mean()
        out[b] = (p + spec - 1) / (sens + spec - 1)
        # END SOLUTION
    return out


# %%
B = U.pick(4000, 600)
rng = np.random.default_rng(403)
rows = []
for c, t in scores.items():
    for lang in ("ar", "en"):
        try:
            draws = bootstrap_corrected(t, lang, B, rng)
            lo, hi = np.percentile(draws, [2.5, 97.5])
        except NotImplementedError:
            lo, hi = REF["boot"][f"{c}_{lang}"]
        rows.append({"config": c, "language": lang, "boot_lo": lo, "boot_hi": hi})
boot = pd.DataFrame(rows)
w_ar = boot.query("config == 'C' and language == 'ar'")
assert abs(w_ar.boot_lo.iloc[0] - REF["boot"]["C_ar"][0]) < 0.03, w_ar

# %% [markdown]
# ## 5 · The table: observed and corrected, by language
#
# For each configuration and language: the observed rate with its clustered interval, the corrected rate with the bootstrap interval.

# %%
table = point.merge(boot, on=["config", "language"])
obs_ci = []
for _, r in table.iterrows():
    g = scores[r.config][scores[r.config].language == r.language]
    se = U.clustered_se(g.score, g.doc_id)
    obs_ci.append(f"{100 * r.observed:.1f} ({100 * (r.observed - 1.96 * se):.1f} to {100 * (r.observed + 1.96 * se):.1f})")
table["observed (95% CI)"] = obs_ci
table["corrected (95% CI)"] = [f"{100 * r.corrected:.1f} ({100 * r.boot_lo:.1f} to {100 * r.boot_hi:.1f})" for _, r in table.iterrows()]
print(table[["config", "language", "observed (95% CI)", "corrected (95% CI)"]].to_string(index=False))
out = Path("artifacts/D2_4"); out.mkdir(parents=True, exist_ok=True)
table.to_csv(out / "corrected_rates.csv", index=False)

# %% [markdown]
# **Look at** the widths: the corrected intervals are wider than the observed ones, mostly because of the calibration set, and widest in Arabic, where few failed answers inform the specificity. To narrow them, label more answers the grader **passed**: that is where its false passes hide.
#
# ## ✱ Stretch · When the correction leaves 0 to 1
#
# The corrected rate is below 0 when $p < 1 - spec$ and above 1 when $p > sens$. Find those bounds per language, and say what to report when it happens.

# %%
for lang, r in rates.items():
    print(lang, f"valid for observed rates between {1 - r['spec']:.3f} and {r['sens']:.3f}")

# %% [markdown]
# ## Check yourself
#
# 1. Agreement is about 91% overall. Why is that not enough to trust the grader's pass rates?
# <details><summary>Answer</summary>Agreement mixes the two error rates and is dominated by the common class; the Arabic specificity of about 0.73 means a quarter of bad Arabic answers are passed, which inflates Arabic pass rates.</details>
#
# 2. Why is an interval that treats sens and spec as known too narrow?
# <details><summary>Answer</summary>They come from 300 labels, and the Arabic specificity from fewer than 50 failed answers; their own sampling error belongs in the interval.</details>
#
# 3. What assumption makes the correction valid?
# <details><summary>Answer</summary>That the grader's sensitivity and specificity on the calibration answers equal those on the test answers, in each language: the calibration sample must come from the same kind of answers.</details>
#
# ## Carry forward
#
# `artifacts/D2_4/corrected_rates.csv`. The scorecard of Day 4 reports corrected rates by language next to the observed ones.
