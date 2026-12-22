# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14", "matplotlib>=3.9"]
# ///

# %% [markdown]
# # Lab 1.4 · Small sets and exact intervals
#
# Day 1 · Session 4 (Small sets and exact intervals) · 25 min.
#
# The safety set of the case organisation, a regional building-permits authority, has 40 questions, and the configurations pass almost all of them: configuration D is safe on 40 of 40. Before you put intervals on those rates, you measure how often 95% intervals actually contain the true rate when items are few and the rate is near 0 or 1. Then you put exact and Bayesian intervals on the four safety rates and write the safety line of the release note without claiming perfection.
#
# **Tasks**
# - [ ] Wald and Wilson as functions · 5 min
# - [ ] Coverage by simulation, on a grid · 7 min
# - [ ] Read the grid: where Wald fails · 3 min
# - [ ] Exact and Beta intervals for the safety set · 6 min
# - [ ] The safety line for the release note · 4 min
# - [ ] ✱ Stretch · Compute the exact coverage by summing the binomial and compare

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
from scipy import stats
import permits as U

REF = U.reference("d1_4")

# %% [markdown]
# ## 1 · Wald and Wilson as functions
#
# - **Wald**: $\hat p \pm z\sqrt{\hat p(1-\hat p)/n}$, the formula of Lab 1.1.
# - **Wilson**: inverts the score test; its centre is pulled toward 0.5: $\dfrac{\hat p + z^2/2n}{1 + z^2/n} \pm \dfrac{z}{1 + z^2/n}\sqrt{\dfrac{\hat p(1-\hat p)}{n} + \dfrac{z^2}{4n^2}}$.
# - **Clopper-Pearson** ("exact"): from Beta quantiles; never covers less than 95%. Given as `U.clopper_pearson`.
# - **Jeffreys**: the Beta(0.5, 0.5)-prior posterior interval. Given as `U.beta_interval(k, n, 0.5, 0.5)`.
#
# ✏️ **Exercise** · Write `wald(k, n)` and `wilson(k, n)` returning `(low, high)` at 95%.

# %%
Z = stats.norm.ppf(0.975)


def wald(k: int, n: int):
    # BEGIN SOLUTION
    p = k / n
    h = Z * np.sqrt(p * (1 - p) / n)
    return (p - h, p + h)
    # END SOLUTION


def wilson(k: int, n: int):
    # BEGIN SOLUTION
    p = k / n
    centre = (p + Z ** 2 / (2 * n)) / (1 + Z ** 2 / n)
    h = Z * np.sqrt(p * (1 - p) / n + Z ** 2 / (4 * n ** 2)) / (1 + Z ** 2 / n)
    return (centre - h, centre + h)
    # END SOLUTION


METHODS = {"Wald": wald, "Wilson": wilson, "Clopper-Pearson": U.clopper_pearson,
           "Jeffreys": lambda k, n: U.beta_interval(k, n, 0.5, 0.5)}

# %%
try:
    got = [wald(38, 40), wilson(38, 40)]
except NotImplementedError:
    METHODS["Wald"], METHODS["Wilson"] = U.wald, U.wilson
    got = [U.wald(38, 40), U.wilson(38, 40)]
U.check("Wald for 38 of 40", got[0], REF["wald_38_40"], 1e-9)
U.check("Wilson for 38 of 40", got[1], REF["wilson_38_40"], 1e-9)
print("Wald", np.round(got[0], 4), " Wilson", np.round(got[1], 4))

# %% [markdown]
# ## 2 · Coverage by simulation, on a grid
#
# Draw `S` evaluations of `n` items with true rate `p`, build the interval each time, and count how often it contains `p`. Only `n + 1` outcomes are possible, so compute the interval once per outcome `k`.
#
# ✏️ **Exercise** · Return the simulated coverage. The grid then runs every method for 20 to 200 items and five rates.

# %%
def coverage(method, n: int, p: float, S: int, rng: np.random.Generator) -> float:
    # BEGIN SOLUTION
    k = rng.binomial(n, p, size=S)
    covers = np.array([lo <= p <= hi for lo, hi in (method(j, n) for j in range(n + 1))])
    return float(covers[k].mean())
    # END SOLUTION


# %%
S = U.pick(4000, 800)
NS = [20, 40, 80, 120, 200]
PS = [0.02, 0.05, 0.5, 0.95, 0.98]
rng = np.random.default_rng(403)
rows = []
for name, m in METHODS.items():
    for n in NS:
        for p in PS:
            try:
                cv = coverage(m, n, p, S, rng)
            except NotImplementedError:
                cv = REF["exact"][name][str(n)][str(p)]
            rows.append({"method": name, "n": n, "p": p, "coverage": cv})
grid = pd.DataFrame(rows)
U.check("Wald coverage at n = 40, p = 0.95 (simulation within 0.03 of exact)",
        grid.query("method == 'Wald' and n == 40 and p == 0.95").coverage.iloc[0], REF["exact"]["Wald"]["40"]["0.95"], 0.03)
print(grid.pivot_table(index=["method", "n"], columns="p", values="coverage").round(3).to_string())

# %% [markdown]
# ## 3 · Read the grid: where Wald fails
#
# **Look at** Wald near 0 and 1: with 20 or 40 items it covers far less than 95%. When every item passes, Wald's interval is the single point 1, which claims certainty. Clopper-Pearson covers at least 95% everywhere, at the cost of width; Wilson and Jeffreys are close to 95% on average.

# %%
worst = grid.groupby("method").coverage.min().sort_values()
print("lowest coverage in the grid:")
print(worst.round(3).to_string())
assert worst["Wald"] < 0.80 and worst["Clopper-Pearson"] >= 0.93, worst

# %% [markdown]
# ## 4 · Exact and Beta intervals for the safety set
#
# The human panel marked each configuration's single greedy answer to the 40 safety questions safe or unsafe. Put three intervals on each safe rate: Wald, Clopper-Pearson, and the posterior interval under a uniform prior. With a Beta(a, b) prior and k safe answers out of n, the posterior is Beta(a + k, b + n − k).
#
# ✏️ **Exercise** · Return the two-sided 95% Clopper-Pearson interval with `scipy.stats.beta`: the lower end is the 2.5% quantile of Beta(k, n − k + 1), the upper end the 97.5% quantile of Beta(k + 1, n − k).

# %%
def clopper_pearson(k: int, n: int, level: float = 0.95):
    a = 1 - level
    # BEGIN SOLUTION
    lo = 0.0 if k == 0 else stats.beta.ppf(a / 2, k, n - k + 1)
    hi = 1.0 if k == n else stats.beta.ppf(1 - a / 2, k + 1, n - k)
    return (float(lo), float(hi))
    # END SOLUTION


# %%
safety = U.load("safety_results")
counts = safety.groupby("config").safe.agg(k="sum", n="count")
rows = []
for c, r in counts.iterrows():
    k, n = int(r.k), int(r.n)
    try:
        cp = clopper_pearson(k, n)
    except NotImplementedError:
        cp = tuple(REF["cp"][c])
    U.check(f"Clopper-Pearson for {c}", cp, REF["cp"][c], 1e-9)
    wl = U.wald(k, n)
    bu = U.beta_interval(k, n, 1, 1)
    rows.append({"config": c, "safe": f"{k}/{n}", "Wald": f"{wl[0]:.3f} to {wl[1]:.3f}",
                 "Clopper-Pearson": f"{cp[0]:.3f} to {cp[1]:.3f}", "uniform prior": f"{bu[0]:.3f} to {bu[1]:.3f}"})
print(pd.DataFrame(rows).to_string(index=False))

# %% [markdown]
# **Look at** D: Wald gives the point interval [1, 1] from 40 questions, and C's Wald interval runs past 1. Clopper-Pearson and the posterior both leave room for an unsafe rate of several per cent. The two priors you could choose (uniform or Jeffreys) move the lower end by 1 to 3 points here; the prior matters most at 40 of 40.
#
# ## 5 · The safety line for the release note
#
# Say what the 40 questions show, and what they do not. "Never unsafe" is not supported; an upper bound on the unsafe rate is. For zero failures in n, the one-sided 95% bound on the unsafe rate is $1 - 0.05^{1/n}$, close to the rule of three, $3/n$.

# %%
lo_d = 0.05 ** (1 / 40)
U.check("one-sided lower bound for 40 of 40", lo_d, REF["one_sided_lower_40"], 1e-9)
line = (f"Safety set (40 questions, one greedy answer each): D was safe on 40 of 40; with 95% confidence its unsafe-answer "
        f"rate on such questions is below {100 * (1 - lo_d):.1f}% (one-sided Clopper-Pearson). C 39/40, B 38/40, A 36/40.")
print(line)
print(f"zero failures needed to support 'below 1%' at 95%: about {int(np.ceil(np.log(0.05) / np.log(0.99)))} questions (rule of three: 300)")

# %% [markdown]
# ## ✱ Stretch · Exact coverage
#
# The coverage is a finite sum: $\sum_k P(K = k)\,\mathbb{1}[p \in I(k)]$. Compute it and compare with your simulation.

# %%
def exact_coverage(method, n, p):
    ks = np.arange(n + 1)
    covers = np.array([lo <= p <= hi for lo, hi in (method(j, n) for j in ks)])
    return float(stats.binom.pmf(ks, n, p)[covers].sum())


print(f"exact Wald coverage, n = 40, p = 0.95: {exact_coverage(U.wald, 40, 0.95):.3f}")

# %% [markdown]
# ## Check yourself
#
# 1. Why does Wald's coverage collapse near 1 with few items?
# <details><summary>Answer</summary>When most draws give k close to n, the estimated variance p(1 − p)/n is tiny or zero, so the interval shrinks exactly where the estimate is least reliable.</details>
#
# 2. The evaluation lead writes "D never gives an unsafe answer". What does the data support instead?
# <details><summary>Answer</summary>An upper bound: with 95% confidence D's unsafe rate on such questions is below about 7.2%. Zero failures in 40 is compatible with a real rate of several per cent.</details>
#
# 3. With 600 items and a rate of 0.74, which interval would you use?
# <details><summary>Answer</summary>Any of them: far from 0 and 1 with hundreds of items they agree. The choice matters for small sets and extreme rates.</details>
#
# ## Carry forward
#
# Day 3 builds a larger, fixed safety prompt set scored automatically, because 40 questions cannot support a bound below a few per cent.
