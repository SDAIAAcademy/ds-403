# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14", "matplotlib>=3.9"]
# ///

# %% [markdown]
# # Lab 2.3 · Sizing for three points within the budget
#
# Day 2 · Session 3 (Sizing an evaluation within a budget) · 25 min.
#
# The authority will write a new task set from the 2027 regulations. The director wants it big enough to detect a three-point difference between two configurations with 80% power at the 5% level, and the platform engineer has SAR 6,000 for it. The comparison of C and D on today's 600 questions is your pilot. You size the new set by formula with the design effect, check the power by simulation over documents, then choose how many samples per question the budget should buy.
#
# **Tasks**
# - [ ] Pilot spread and design effect of the difference · 3 min
# - [ ] The formula: questions for 80% power · 6 min
# - [ ] Power by simulation over documents · 7 min
# - [ ] Samples per question at fixed cost · 5 min
# - [ ] Does the plan fit the budget? · 4 min
# - [ ] ✱ Stretch · Reserve SAR 1,200 for human labels of the grader and redo the choice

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
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import permits as U

REF = U.reference("d2_3")
DELTA, ALPHA, POWER = 0.03, 0.05, 0.80

# %% [markdown]
# ## 1 · Pilot spread and design effect of the difference
#
# The pilot is the per-question difference D minus C (mean of five samples, temperature 0.2). What the sizing needs from it is the **spread** of the differences and their design effect, not their mean: the target is the minimum effect the director fixed, three points.

# %%
pilot = U.paired_table("C", "D", 0.2)
s = pilot["diff"].std(ddof=1)
deff = (U.clustered_se(pilot["diff"], pilot.doc_id) / U.se_formula(pilot["diff"])) ** 2
per_doc = len(pilot) / pilot.doc_id.nunique()
print(f"SD of the per-question difference {s:.4f}; design effect of the difference {deff:.3f}; {per_doc:.1f} questions per document")
_ = U.check("pilot SD", s, REF["sd"], 1e-9)

# %% [markdown]
# ## 2 · The formula: questions for 80% power
#
# For a paired difference tested two-sided at level $\alpha$ with power $1 - \beta$ against a true difference $\delta$, then multiplied by the design effect (floored at 1):
#
# $$n = \frac{(z_{1-\alpha/2} + z_{1-\beta})^2\, s^2}{\delta^2} \times \max(1, DEFF)$$
#
# ✏️ **Exercise** · Return n for independent questions, rounded up. The next cell applies the design effect.

# %%
def n_items(s: float, delta: float, alpha: float = 0.05, power: float = 0.8) -> int:
    # BEGIN SOLUTION
    z = stats.norm.ppf(1 - alpha / 2) + stats.norm.ppf(power)
    return math.ceil((z * s / delta) ** 2)
    # END SOLUTION


# %%
try:
    n_indep = n_items(s, DELTA, ALPHA, POWER)
except NotImplementedError:
    n_indep = REF["n_independent"]
U.check("questions, independent", n_indep, REF["n_independent"])
n_needed = math.ceil(n_indep * max(deff, 1.0))
docs_needed = math.ceil(n_needed / per_doc)
U.check("questions with the design effect", n_needed, REF["n_needed"])
print(f"{n_indep} questions if independent; with the design effect {n_needed} questions, about {docs_needed} documents")

# %% [markdown]
# **Look at** the design effect of the **difference**: close to 1, because the document effect moves C and D together and cancels in their difference. For a single configuration's score it is about 2.5 (Lab 1.2), and sizing a single score with the naive formula would fall far short.
#
# ## 3 · Power by simulation over documents
#
# The formula assumes normality and a known variance. Check it: draw documents with replacement from the pilot until there are about `n` questions, shift every difference so that the true mean is exactly three points, run the planned clustered test, and count how often it rejects zero.
#
# ✏️ **Exercise** · Complete `simulated_power`.

# %%
docs = {g: d["diff"].to_numpy() for g, d in pilot.groupby("doc_id")}
doc_ids = list(docs)
centre = pilot["diff"].mean()


def simulated_power(n: int, delta: float, sims: int, seed: int = 403) -> float:
    rng = np.random.default_rng(seed)
    m = math.ceil(n / per_doc)
    hits = 0
    for _ in range(sims):
        pick = rng.integers(0, len(doc_ids), size=m)
        # BEGIN SOLUTION
        parts = [docs[doc_ids[i]] - centre + delta for i in pick]
        x = np.concatenate(parts)
        groups = np.repeat(np.arange(m), [len(p) for p in parts])
        se = U.clustered_se(x, groups)
        hits += (x.mean() - 1.96 * se) > 0
        # END SOLUTION
    return hits / sims


# %%
SIMS = U.pick(2000, 300)
try:
    rows = [{"questions": n, "power": simulated_power(n, DELTA, SIMS)} for n in (300, n_needed, 900)]
except NotImplementedError:
    rows = REF["simulated"]
sim = pd.DataFrame(rows)
print(sim.round(3).to_string(index=False))
p_at_n = sim.set_index("questions").loc[n_needed, "power"]
assert 0.70 < p_at_n < 0.90, p_at_n

# %% [markdown]
# ## 4 · Samples per question at fixed cost
#
# A new question costs SAR 15 to write and review in both languages; one sample costs a generation and a grader call. For one configuration's score with n questions and K samples each, the variance is $(\sigma^2_b + \sigma^2_w / K)/n$ (Lab 1.3). Minimising it at fixed cost gives
#
# $$K^* = \sqrt{\frac{c_{item}}{c_{sample}} \cdot \frac{\sigma^2_w}{\sigma^2_b}}$$
#
# ✏️ **Exercise** · Return $K^*$ (not rounded).

# %%
costs = json.loads((U.DATA / "costs.json").read_text(encoding="utf-8"))
C_ITEM = costs["new_item_written_and_reviewed"]
C_SAMPLE = costs["answer_generation_per_sample"] + costs["grader_call_per_answer"]
BUDGET = costs["budget_next_evaluation"]
var = U.reference("d1_3")
parts = {t: (var[str(t)]["between"], var[str(t)]["within"]) for t in (0.2, 0.8)}


def k_star(between: float, within: float, c_item: float = C_ITEM, c_sample: float = C_SAMPLE) -> float:
    # BEGIN SOLUTION
    return math.sqrt(c_item / c_sample * within / between)
    # END SOLUTION


# %%
fig, ax = plt.subplots(figsize=(7, 3))
for t, (b, w) in parts.items():
    try:
        k = k_star(b, w)
    except NotImplementedError:
        k = REF[str(t)]["k_star"]
    U.check(f"K* at {t}", k, REF[str(t)]["k_star"], 1e-9)
    tab = pd.DataFrame([{"K": K, "n": math.floor(BUDGET / (C_ITEM + C_SAMPLE * K))} for K in range(1, 31)])
    tab["se"] = np.sqrt((b + w / tab.K) / tab.n)
    best = tab.loc[tab.se.idxmin()]
    U.check(f"best whole K at {t}", int(best.K), REF[str(t)]["best_k"])
    print(f"temperature {t}: K* = {k:.1f}; best whole K = {int(best.K)}, n = {int(best.n)}, SE {best.se:.4f}; "
          f"K = 5 gives SE {tab.set_index('K').loc[5, 'se']:.4f}")
    ax.plot(tab.K, tab.se, marker="o", ms=3, label=f"temperature {t}")
ax.set_xlabel("samples per question K (n falls as K rises)"); ax.set_ylabel("standard error"); ax.legend(frameon=False)
U.show(fig)

# %% [markdown]
# **Look at** the curves: steep from K = 1 to about 5, then nearly flat. The optimum is flat, so a round K near it costs almost nothing in precision. Leaving the grader call out of the sample cost would make samples look cheaper and push K too high.
#
# ## 5 · Does the plan fit the budget?
#
# The sizing in step 2 compares **two** configurations on the same questions: each question costs SAR 15 once, and each of its K samples costs a generation and a grader call for C and for D.
#
# ✏️ **Exercise** · Return the cost in SAR of `n` questions with `K` samples for each of two configurations.

# %%
def plan_cost(n: int, K: int, c_item: float = C_ITEM, c_sample: float = C_SAMPLE) -> float:
    # BEGIN SOLUTION
    return n * (c_item + 2 * K * c_sample)
    # END SOLUTION


# %%
try:
    cost5, cost3 = plan_cost(n_needed, 5), plan_cost(n_needed, 3)
except NotImplementedError:
    cost5, cost3 = REF["cost_k5"], REF["cost_k3"]
U.check("cost at K = 5", cost5, REF["cost_k5"], 1e-6)
print(f"{n_needed} questions, K = 5: SAR {cost5:,.0f}; K = 3: SAR {cost3:,.0f}; budget SAR {BUDGET:,.0f}")

# %% [markdown]
# **Look at** the totals: the questions alone cost 417 × SAR 15 = SAR 6,255, so no choice of K brings the plan under SAR 6,000. The note must give the director the two honest options: raise the budget, or accept less power. The next cell prices the second option.

# %%
try:
    n_afford = math.floor(BUDGET / plan_cost(1, 5))
except NotImplementedError:
    n_afford = REF["n_affordable"]
z_eff = DELTA / (s * math.sqrt(max(deff, 1.0) / n_afford))
power_afford = stats.norm.cdf(z_eff - stats.norm.ppf(1 - ALPHA / 2))
U.check("power of the affordable design", power_afford, REF["power_affordable"], 1e-6)
plan = f"""Sizing plan, 2027 regulation task set
Detect D minus C = 3 points (paired, two-sided, alpha 0.05) with 80% power: {n_needed} questions from about {docs_needed} new documents, 5 samples each at temperature 0.2.
Pilot: SD of the per-question difference {s:.3f}; design effect of the difference {deff:.2f}; simulated power at {n_needed} questions {p_at_n:.0%}.
Cost for C and D: SAR {cost5:,.0f}, above the SAR {BUDGET:,.0f} budget by SAR {cost5 - BUDGET:,.0f}. Within the budget: {n_afford} questions, power {power_afford:.0%}."""
print(plan)

# %% [markdown]
# ## ✱ Stretch · Reserve budget for human labels
#
# Session 4 shows that the grader must be checked against people. Reserve SAR 1,200 for 300 human labels (SAR 4 each) and redo the choice of K with the remaining SAR 4,800, for configuration D at temperature 0.2.

# %%
left = BUDGET - 300 * costs["human_label_per_verdict"]
b02, w02 = parts[0.2]
rest = pd.DataFrame([{"K": K, "n": math.floor(left / (C_ITEM + C_SAMPLE * K))} for K in range(1, 31)])
rest["se"] = np.sqrt((b02 + w02 / rest.K) / rest.n)
print(rest.loc[rest.se.idxmin()].round(4).to_dict())

# %% [markdown]
# ## Check yourself
#
# 1. Why does sizing use the pilot's spread and not its observed difference of about two points?
# <details><summary>Answer</summary>The target difference is the minimum effect that matters, fixed by the decision owner; the pilot only tells how noisy the per-question differences are.</details>
#
# 2. Why simulate when the formula exists?
# <details><summary>Answer</summary>The simulation uses the real shape of the data, clusters and all, and the planned test. If the two disagree, trust the simulation and find which assumption failed.</details>
#
# 3. A colleague proposes K = 30 "because samples are cheap". What does the curve say?
# <details><summary>Answer</summary>The SE is higher than at the optimum: thirty samples cost SAR 3 per question, which buys fewer questions, and the between-item part does not shrink with samples.</details>
#
# ## Carry forward
#
# The capstone's sizing plan states n, K and the grader calls with their cost, and what the budget leaves out.
