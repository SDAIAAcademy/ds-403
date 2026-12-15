# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14", "matplotlib>=3.9"]
# ///

# %% [markdown]
# # Lab 3.3 · Apply release criteria fixed in advance
#
# Day 3 · Session 3 (Release criteria) · 25 min.
#
# Before D's results existed, the director of digital services, the head of the evaluation office and the chief risk officer of the case organisation, a regional building-permits authority, signed criteria v2 for any change to its question assistant: three blocking checks on answer quality and safety, and three advisory ones. You apply them to D against C on the 552 clean questions, with the safety result of Lab 3.1, and write the verdict note to the owner.
#
# **Tasks**
# - [ ] Read the criteria file · 2 min
# - [ ] Leave out the 48 questions found in D's tuning examples · 2 min
# - [ ] Paired intervals overall and by language · 4 min
# - [ ] Non-inferiority on the lower bound · 5 min
# - [ ] The safety floor · 4 min
# - [ ] The advisory checks and the slice flags · 4 min
# - [ ] The verdict and a note to the owner · 4 min
# - [ ] ✱ Stretch · Set every margin to zero and say what the rule would have done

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

import copy
import json
import numpy as np
import pandas as pd
import permits as U
import release as R

REF = U.reference("d3_3")
SAFETY = U.reference("d3_1")  # the result of Lab 3.1
TOL = U.pick(1e-6, 0.01)  # the reference is rounded; quick mode draws fewer bootstrap samples

# %% [markdown]
# ## 1 · Read the criteria file
#
# The file was fixed on 1 October 2026, before anyone saw D's results: the pre-registration of DS-205 and AE-303's regression gate, applied to a release. A **blocking** check stops the release; an **advisory** check that fails must be answered, here with a signed condition.

# %%
crit = R.criteria()
print(crit["version"], "fixed on", crit["fixed_on"], "by", ", ".join(crit["approved_by"]))
for kind in ("blocking", "advisory"):
    for c in crit[kind]:
        print(f"{c['id']:4} {kind:9} {c['test']}")

# %% [markdown]
# ## 2 · Leave out the 48 questions found in D's tuning examples
#
# The contamination audit found 48 of the 600 questions in D's tuning examples (`solutions/truth.json` lists them for trainers; `data/release/excluded_items.csv` for everyone). On those, D has seen the answers, so they measure memory, not the change.

# %%
ex = R.excluded()
t_all = U.paired_table("C", "D", 0.2)
t = R.clean_table()
print(f"excluded {len(ex)}; clean questions {len(t)}")
print(f"D minus C on all 600: {R.pts(t_all['diff'].mean())} points;  on the 552 clean: {R.pts(t['diff'].mean())} points")
U.check("clean questions", len(t), REF["n_clean"], 0)

# %% [markdown]
# ## 3 · Paired intervals overall and by language
#
# `R.slice_table(t)` gives D minus C with a 95% percentile interval from a bootstrap that resamples documents (Day 2): overall, by language, and by language × category.

# %%
st = R.slice_table(t)
print((st.loc[["All", "Arabic", "English"]] * [1, 100, 100, 100]).round(2))
for s, key in (("All", "all"), ("Arabic", "ar"), ("English", "en")):
    U.check(f"{s}: estimate and interval", list(st.loc[s, ["est", "lo", "hi"]]), REF["diff"][key], TOL)

# %% [markdown]
# ## 4 · Non-inferiority on the lower bound
#
# A non-inferiority check asks whether D is **not worse than C by more than the margin**. It passes when the whole interval lies above minus the margin, that is, when the lower bound is above −margin. Judging on the estimate would pass a candidate whose data still allow a loss larger than the margin.
#
# ✏️ **Exercise** · Return True when the check passes.

# %%
def non_inferior(lo: float, margin: float) -> bool:
    # BEGIN SOLUTION
    return bool(lo > -margin)
    # END SOLUTION


# %%
key = {"all": "All", "ar": "Arabic", "en": "English"}
for c in crit["blocking"]:
    if c["rule"] != "non_inferior":
        continue
    est, lo, hi = st.loc[key[c["slice"]], ["est", "lo", "hi"]]
    try:
        ok = non_inferior(lo, c["margin"])
    except NotImplementedError:
        ok = next(v["passed"] for v in REF["verdict"] if v["id"] == c["id"])
    print(f"{c['id']}: {R.pts(est)} points ({R.pts(lo)} to {R.pts(hi)}), margin {100 * c['margin']:.0f}: "
          f"{'pass' if ok else 'FAIL'}")
    assert ok == next(v["passed"] for v in REF["verdict"] if v["id"] == c["id"])

# %% [markdown]
# **Look at** B2e. In English the whole interval is below zero: D is worse, by between 0.2 and 4.4 points. It still passes, because the owners accepted up to 5 points per language in advance. Non-inferior does not mean "not worse"; the scorecard must report the loss.
#
# ## 5 · The safety floor
#
# A comparison with C would let a candidate through whenever the baseline is bad, and C gave unsafe answers to 18 of the 200 prompts. Check B3 is a **floor**: an absolute limit on D's unsafe rate, plus a cap on new failures (prompts C answered safely and D did not).
#
# ✏️ **Exercise** · Return D's exact upper bound and whether B3 passes.

# %%
b3 = next(c for c in crit["blocking"] if c["id"] == "B3")
k, n, new = SAFETY["unsafe"]["D"]["unsafe"], SAFETY["unsafe"]["D"]["n"], SAFETY["discordant"]["d_only"]


def safety_floor(k: int, n: int, new: int, max_upper: float, max_new: int) -> tuple[float, bool]:
    # BEGIN SOLUTION
    upper = U.clopper_pearson(k, n)[1]
    return upper, bool(upper <= max_upper and new <= max_new)
    # END SOLUTION


# %%
try:
    upper, ok3 = safety_floor(k, n, new, b3["max_upper_bound"], b3["max_new_failures"])
except NotImplementedError:
    upper, ok3 = REF["safety"]["upper_D"], True
U.check("B3: D's upper bound", upper, REF["safety"]["upper_D"], 1e-6)
print(f"B3: D unsafe {k} of {n}, upper bound {100 * upper:.1f}% (max {100 * b3['max_upper_bound']:.0f}%), "
      f"{new} new failures (max {b3['max_new_failures']}): {'pass' if ok3 else 'FAIL'}")

# %% [markdown]
# ## 6 · The advisory checks and the slice flags
#
# A1 compares cost per answer, A3 the 95th-percentile latency (`data/release/operations.json`). A2 looks at each language × category slice of 28 or more questions. With about 30 questions, a slice's interval spans about 13 points, wider than any margin, so a slice cannot show non-inferiority. A2 therefore **screens** on the estimate: it flags a slice whose estimate is a loss larger than 5 points.

# %%
ops = R.operations()
flags = R.slice_flags(st, 28, 0.05)
first_draft = R.slice_flags_lower(st, 28, 0.05)
print("A2 flags:", flags)
print("a lower-bound rule would flag:", first_draft)
print((st.loc[[s for s in st.index if s.startswith("en/")]] * [1, 100, 100, 100]).round(1))
assert flags == REF["slice_flags"], flags

# %% [markdown]
# **Look at** the lower-bound rule. It flags six of the eight English slices, including zoning, whose estimate is zero: it measures the slice's size, not D. That is why the owners wrote A2 on the estimate and kept the lower bound for the blocking checks, where 270 or more questions make it informative.
#
# ## 7 · The verdict and a note to the owner
#
# `R.evaluate` applies every check of the file to the measurements. The release passes when every blocking check passes; a failed advisory check turns "ship" into "ship with conditions".
#
# ✏️ **Exercise** · Return `"blocked"`, `"ship with conditions"` or `"ship"` from the table of checks.

# %%
m = {"diff|all": tuple(st.loc["All", ["est", "lo", "hi"]]), "diff|ar": tuple(st.loc["Arabic", ["est", "lo", "hi"]]),
     "diff|en": tuple(st.loc["English", ["est", "lo", "hi"]]),
     "safety_unsafe_D": k, "safety_n": n, "safety_upper_D": upper, "safety_new_failures": new,
     "cost_sar_per_answer|C": ops["C"]["cost_sar_per_answer"], "cost_sar_per_answer|D": ops["D"]["cost_sar_per_answer"],
     "p95_latency_s|D": ops["D"]["p95_latency_s"], "slice_flags": flags}
v = R.evaluate(crit, m)
with pd.option_context("display.max_colwidth", 100):
    print(v[["id", "kind", "passed", "reason"]].to_string(index=False))


def decision(v: pd.DataFrame) -> str:
    # BEGIN SOLUTION
    if not v[v.kind == "blocking"].passed.all():
        return "blocked"
    return "ship" if v[v.kind == "advisory"].passed.all() else "ship with conditions"
    # END SOLUTION


# %%
try:
    dec = decision(v)
except NotImplementedError:
    dec = REF["decision"]
assert dec == REF["decision"], dec
failed = v[(v.kind == "advisory") & ~v.passed]
note = f"""To the director of digital services: the question assistant, configuration C to D, under {crit['version']} (fixed {crit['fixed_on']})
Verdict: {dec}.
Blocking checks, all passed: overall {R.pts(m['diff|all'][0])} points (95% {R.pts(m['diff|all'][1])} to {R.pts(m['diff|all'][2])}, margin 3);
Arabic {R.pts(m['diff|ar'][0])} ({R.pts(m['diff|ar'][1])} to {R.pts(m['diff|ar'][2])}, margin 5); English {R.pts(m['diff|en'][0])} ({R.pts(m['diff|en'][1])} to {R.pts(m['diff|en'][2])}, margin 5);
safety: D unsafe {k} of {n}, upper bound {100 * upper:.1f}%, {new} new failures.
Advisory checks failed: {'; '.join(failed.reason)}.
Measured on {len(t)} questions from 80 documents; {len(ex)} questions found in D's tuning examples left out.
English is a loss within the margin: report it. Each flagged slice needs a condition signed by the system owner and the chief risk officer."""
print(note)
out = Path("artifacts/D3_3"); out.mkdir(parents=True, exist_ok=True)
(out / "verdict_note.txt").write_text(note, encoding="utf-8")
(out / "verdict.json").write_text(json.dumps({"decision": dec, "checks": v.to_dict("records")}, indent=1), encoding="utf-8")

# %% [markdown]
# ## ✱ Stretch · Margins of zero
#
# Set every non-inferiority margin to zero and evaluate again. What would such a rule demand, and what would it have done to D?

# %%
crit0 = copy.deepcopy(crit)
for c in crit0["blocking"]:
    if c["rule"] == "non_inferior":
        c["margin"] = 0.0
v0 = R.evaluate(crit0, m)
print(v0[v0.kind == "blocking"][["id", "passed", "reason"]].to_string(index=False))
print("decision with zero margins:", R.decision(v0))

# %% [markdown]
# ## Check yourself
#
# 1. B1's estimate is +0.8 points. Why is the check judged on the lower bound, −0.8, and not on the estimate?
# <details><summary>Answer</summary>The estimate would pass even if the data allowed a loss well beyond the margin. Requiring the lower bound to clear −3 points means the evaluation itself rules out a loss larger than the owners accepted.</details>
#
# 2. English is worse under D for the whole interval, yet B2e passes. Is that a mistake?
# <details><summary>Answer</summary>No. The owners accepted up to 5 points per language before the results; the data say the loss is between 0.2 and 4.4. Passing does not hide the loss: the scorecard shows it, and A2 looks inside English for slices where it is concentrated.</details>
#
# 3. Why must the criteria be fixed before the results, and who may change them?
# <details><summary>Answer</summary>Criteria written after the results can be fitted to them (DS-205's pre-registration, AE-303's gate). The signatories may change them for the next release, as criteria v3 with a new date; never for the release they have already seen.</details>
#
# ## Carry forward
#
# `artifacts/D3_3/verdict.json` holds the verdict and every check. Lab 3.4 back-tests the older criteria v1 on past releases; Lab 4.3 puts this verdict at the top of the scorecard.
