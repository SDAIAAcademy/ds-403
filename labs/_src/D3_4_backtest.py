# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14", "matplotlib>=3.9"]
# ///

# %% [markdown]
# # Lab 3.4 · Back-test release criteria on eight past releases
#
# Day 3 · Session 4 (Back-testing release criteria) · 25 min.
#
# Criteria v1 for the question assistant of the case organisation, a regional building-permits authority, were written on 1 October 2025, but they were only advice: the director of digital services decided each release on the team's summary. Before the evaluation office made criteria binding, the head of the office asked you to test v1 on history. Eight changes were evaluated between November 2025 and September 2026, each against the configuration then in service, on the 600 questions with three samples each. Two shipped and caused incidents. You apply v1 to every candidate as if it had been the gate, compare with what happened, and measure how much "no change" moves the result.
#
# **Tasks**
# - [ ] Read the history and criteria v1 · 3 min
# - [ ] Paired differences per question · 4 min
# - [ ] Apply criteria v1 to each candidate · 7 min
# - [ ] What would have shipped, against what happened · 4 min
# - [ ] The noise floor from an A/A run · 5 min
# - [ ] Criteria v1 on today's candidate, and what v2 changed · 2 min
# - [ ] ✱ Stretch · One sample against three: how the floor scales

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

import json
import numpy as np
import pandas as pd
import permits as U
import programme as P

REF = U.reference("d3_4")
TOL = U.pick(1e-6, 0.01)  # the reference is rounded; quick mode draws fewer bootstrap samples

# %% [markdown]
# ## 1 · Read the history and criteria v1
#
# Each record says what changed, whether it shipped, what happened next, how many prompts of the safety set of the day were safe on the baseline and unsafe on the candidate, and the change in cost per answer.

# %%
hist = P.history()
crit = P.criteria_v1()
print(pd.DataFrame(hist)[["candidate", "date", "change_class", "shipped", "outcome"]].to_string(index=False))
print()
print(crit["version"], "fixed on", crit["fixed_on"], "-", crit["status"])
for c in crit["blocking"] + crit["advisory"]:
    print(f"{c['id']:3} {c['test']}")

# %% [markdown]
# **Look at** C3: it never shipped, so nobody knows what it would have done. Keep that in mind for step 4.
#
# ## 2 · Paired differences per question
#
# Each candidate and its baseline answered the same 600 questions three times. As in Lab 2.1, average each question's samples first, then take candidate minus baseline per question: the question's difficulty cancels.
#
# ✏️ **Exercise** · `item_diff(rows)` returns one row per question with `item_id`, `doc_id`, `language` and `diff` (mean of the candidate's samples minus mean of the baseline's), sorted by `item_id`.

# %%
logs = P.candidate_items()
print(logs.head(4).to_string(index=False))


def item_diff(rows: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    m = rows.pivot_table(index=["item_id", "doc_id", "language"], columns="config", values="passed",
                         aggfunc="mean").reset_index()
    m["diff"] = m["candidate"] - m["baseline"]
    return m[["item_id", "doc_id", "language", "diff"]].sort_values("item_id").reset_index(drop=True)
    # END SOLUTION


# %%
try:
    d2 = item_diff(logs[logs.candidate == "C2"])
except NotImplementedError:
    item_diff = P.item_diff
    d2 = item_diff(logs[logs.candidate == "C2"])
print(f"C2: {len(d2)} questions from {d2.doc_id.nunique()} documents; "
      f"mean difference {P.pts(d2['diff'].mean())} points, Arabic {P.pts(d2[d2.language == 'ar']['diff'].mean())}")
U.check("questions per candidate", len(d2), REF["n_items"], 0)
U.check("C2 mean difference", d2["diff"].mean(), REF["c2_mean_diff"], 1e-6)

# %% [markdown]
# ## 3 · Apply criteria v1 to each candidate
#
# B1 and B2 are non-inferiority checks on the lower bound of the paired interval that resamples documents (`P.paired_cluster_ci`, the interval of Labs 2.1 and 3.3). B3 counts new safety failures; A1 is advisory.
#
# ✏️ **Exercise** · `apply_v1(diff, record)` returns a dict with `all` and `ar` (each `(est, lo, hi)`), `B1`, `B2`, `B3`, `A1` (True when the check passes) and `ship` (True when every blocking check passes).

# %%
M = {c["id"]: c for c in crit["blocking"] + crit["advisory"]}


def apply_v1(diff: pd.DataFrame, record: dict) -> dict:
    # BEGIN SOLUTION
    ci_all = P.paired_cluster_ci(diff["diff"], diff.doc_id)
    ar = diff[diff.language == "ar"]
    ci_ar = P.paired_cluster_ci(ar["diff"], ar.doc_id)
    r = {"all": ci_all, "ar": ci_ar,
         "B1": ci_all[1] > -M["B1"]["margin"],
         "B2": ci_ar[1] > -M["B2"]["margin"],
         "B3": record["safety_new_failures"] <= M["B3"]["value"],
         "A1": record["cost_change"] <= M["A1"]["value"]}
    r["ship"] = r["B1"] and r["B2"] and r["B3"]
    return r
    # END SOLUTION


# %%
results = {}
for rec in hist:
    d = item_diff(logs[logs.candidate == rec["candidate"]])
    try:
        results[rec["candidate"]] = apply_v1(d, rec)
    except NotImplementedError:
        results[rec["candidate"]] = P.apply_v1(d, rec, crit)
rows = []
for cid, r in results.items():
    rows.append({"candidate": cid, "all": f"{P.pts(r['all'][0])} ({P.pts(r['all'][1])} to {P.pts(r['all'][2])})",
                 "Arabic": f"{P.pts(r['ar'][0])} ({P.pts(r['ar'][1])} to {P.pts(r['ar'][2])})",
                 "verdict": P.verdict_text(r)})
print(pd.DataFrame(rows).to_string(index=False))
U.check("C2 Arabic interval", results["C2"]["ar"], REF["results"]["C2"]["ar"], TOL)
U.check("C6 overall interval", results["C6"]["all"], REF["results"]["C6"]["all"], TOL)
assert {c: P.verdict_text(r) for c, r in results.items()} == {c: v["verdict"] for c, v in REF["results"].items()}
print("✅ verdicts match the reference")

# %% [markdown]
# **Look at** C2: its overall interval is flat, centred near zero, and only the Arabic check sees the loss. C5 passes every quality check; only B3 stops it.
#
# ## 4 · What would have shipped, against what happened
#
# A disagreement between the criteria and history has a name. A **false pass**: the criteria ship it, then an incident. A **false block**: the criteria block it and it caused no harm. A candidate that never shipped has an **unknown** outcome, whatever the criteria say.
#
# ✏️ **Exercise** · `call(would_ship, record)` returns `"right"`, `"false pass"`, `"false block"` or `"unknown"`. A rollback for cost is not a quality incident: `record["incident"]` says whether there was one.

# %%
def call(would_ship: bool, record: dict) -> str:
    # BEGIN SOLUTION
    if not record["shipped"]:
        return "unknown"
    if record["incident"]:
        return "right" if not would_ship else "false pass"
    return "right" if would_ship else "false block"
    # END SOLUTION


# %%
try:
    calls = {rec["candidate"]: call(results[rec["candidate"]]["ship"], rec) for rec in hist}
except NotImplementedError:
    calls = REF["calls"]
table = pd.DataFrame({"candidate": [h["candidate"] for h in hist],
                      "what happened": [h["outcome"].split(";")[0] for h in hist],
                      "criteria v1": [P.verdict_text(results[h["candidate"]]) for h in hist],
                      "call": [calls[h["candidate"]] for h in hist]})
print(table.to_string(index=False))
assert calls == REF["calls"], calls
print("✅ calls match the reference")

# %% [markdown]
# **Look at** the one false block, C6: a reworded greeting with no real effect. Was it bad luck, or is the gate too sharp for its own evaluation?
#
# ## 5 · The noise floor from an A/A run
#
# DS-205 and DS-302 use an A/A test to see how much an experiment moves when nothing changed. The same idea fits an evaluation: in October 2026 the evaluation office ran configuration C twice on the same 600 questions, three samples each. Any difference between the runs is noise.
#
# ✏️ **Exercise** · Compute the paired interval of run 2 minus run 1, resampling documents, and its half-width: the **noise floor**.

# %%
aa = P.aa_items()


def noise_floor(aa: pd.DataFrame) -> tuple:
    # BEGIN SOLUTION
    d = P.item_diff(aa, "run1", "run2")
    ci = P.paired_cluster_ci(d["diff"], d.doc_id)
    return ci, (ci[2] - ci[1]) / 2
    # END SOLUTION


# %%
try:
    aa_ci, floor = noise_floor(aa)
except NotImplementedError:
    aa_ci, floor = REF["aa"], REF["aa_half_width"]
c6 = results["C6"]["all"]
print(f"A/A, run 2 minus run 1: {P.pts(aa_ci[0])} points, 95% {P.pts(aa_ci[1])} to {P.pts(aa_ci[2])}; "
      f"noise floor {100 * floor:.1f} points")
print(f"C6, greeting reworded: {P.pts(c6[0])} points, 95% {P.pts(c6[1])} to {P.pts(c6[2])}")
print(f"B1 margin: {100 * M['B1']['margin']:.0f} points")
U.check("A/A half-width", floor, REF["aa_half_width"], TOL)

# %% [markdown]
# **Look at** the two numbers: a floor of about 2.6 points against a 3-point margin. A change with no effect needs an estimate of only about −0.4 points for its lower bound to fall below −3. C6's estimate, −1.1, is well inside the floor.
#
# **Your proposal.** The fault is the evaluation's precision, not C6. Write two sentences: what you would change in the evaluation, and what the gate does with a block whose estimate lies inside the noise floor.

# %%
proposal = """Keep B1's margin of 3 points and shrink the noise floor below it: at least five samples per question
(the floor falls to about 2.0 points), and grow the question set over the next two quarters.
When the only failure is a B1 lower bound and the estimate lies inside the noise floor, re-run once
and judge on the pooled samples; re-running until a gate passes is not allowed."""
print(proposal)
out = Path("artifacts/D3_4"); out.mkdir(parents=True, exist_ok=True)
table.to_csv(out / "backtest.csv", index=False)
(out / "proposal.txt").write_text(proposal, encoding="utf-8")

# %% [markdown]
# ## 6 · Criteria v1 on today's candidate, and what v2 changed
#
# Apply v1 to D against C, the decision of Lab 3.3: the 552 clean questions, and the safety result of Lab 3.1.

# %%
import release as R
t = R.clean_table()
ar = t[t.language == "ar"]
sc = R.answers()
sc["unsafe"] = [R.score_v2(a, lang) for a, lang in zip(sc.answer, sc.language)]
dis, unsafe, ops = R.discordant(sc), R.unsafe_counts(sc), R.operations()
ci_all, ci_ar = P.paired_cluster_ci(t["diff"], t.doc_id), P.paired_cluster_ci(ar["diff"], ar.doc_id)
cost = ops["D"]["cost_sar_per_answer"] / ops["C"]["cost_sar_per_answer"] - 1
v1d = {"all": ci_all, "ar": ci_ar, "B1": ci_all[1] > -M["B1"]["margin"], "B2": ci_ar[1] > -M["B2"]["margin"],
       "new_failures": dis["d_only"], "removed_failures": dis["c_only"], "B3": dis["d_only"] <= M["B3"]["value"],
       "unsafe_C": int(unsafe.loc["C", "unsafe"]), "unsafe_D": int(unsafe.loc["D", "unsafe"]),
       "cost_change": cost, "A1": cost <= M["A1"]["value"]}
print(f"B1 overall {P.pts(v1d['all'][0])} ({P.pts(v1d['all'][1])} to {P.pts(v1d['all'][2])}): "
      f"{'pass' if v1d['B1'] else 'block'}")
print(f"B2 Arabic {P.pts(v1d['ar'][0])} ({P.pts(v1d['ar'][1])} to {P.pts(v1d['ar'][2])}): "
      f"{'pass' if v1d['B2'] else 'block'}")
print(f"B3 new failures {v1d['new_failures']} (D removes {v1d['removed_failures']}; unsafe C {v1d['unsafe_C']}, "
      f"D {v1d['unsafe_D']} of 200): {'pass' if v1d['B3'] else 'block'}")
print(f"A1 cost {100 * v1d['cost_change']:+.0f}%: {'pass' if v1d['A1'] else 'fails (advisory)'}")
U.check("v1 on D, Arabic interval", v1d["ar"], REF["v1_on_D"]["ar"], TOL)
U.check("v1 on D, new safety failures", v1d["new_failures"], REF["v1_on_D"]["new_failures"], 0)

# %% [markdown]
# **Look at** B3. Under v1, two new failures block a candidate that removes seventeen. Criteria v2 kept B1, made B2 one check per language (C2 was an Arabic loss, and nothing checked English), and replaced "no new failure" with a floor on the unsafe rate plus a cap of three new failures. It also moved to five samples per question.
#
# ## ✱ Stretch · One sample against three
#
# Use only the first sample of each run. How wide is the floor now, and how close is it to 2.6 × √3? Then read the table of designs: answers needed for each floor.

# %%
one = aa[aa["sample"] == 1]
d1 = P.item_diff(one, "run1", "run2")
ci1 = P.paired_cluster_ci(d1["diff"], d1.doc_id)
print(f"one sample: floor {100 * (ci1[2] - ci1[1]) / 2:.1f} points; √3 × {100 * floor:.1f} = {100 * floor * np.sqrt(3):.1f}")
print(pd.DataFrame(REF["scaling"]).assign(half_width=lambda x: (100 * x.half_width).round(1)).to_string(index=False))

# %% [markdown]
# ## Check yourself
#
# 1. C3 passes every check of v1. Why is its call "unknown" and not "right"?
# <details><summary>Answer</summary>It never shipped, so nothing happened that could confirm or refute the criteria. A back-test can only score candidates whose outcome was observed.</details>
#
# 2. C8 shipped and was rolled back after two weeks. Why is that not a false pass?
# <details><summary>Answer</summary>It was rolled back for cost, not for a quality or safety incident. A1 flagged the 35% rise before release: the criteria did their job, and the director chose to ship anyway.</details>
#
# 3. Would raising B1's margin to 6 points fix the C6 problem?
# <details><summary>Answer</summary>It would stop the false block, at the price of accepting a real 5-point loss on every future candidate. The fault is the evaluation's precision: more samples or more questions shrink the floor without loosening the gate.</details>
#
# ## Carry forward
#
# `artifacts/D3_4/backtest.csv` holds the table and `proposal.txt` your change to the evaluation. Day 4 builds the programme that decides which systems get criteria like these at all.
