# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14", "matplotlib>=3.9"]
# ///

# %% [markdown]
# # Lab 4.3 · Build a one-page scorecard
#
# Day 4 · Session 3 (Scorecards with uncertainty) · 25 min.
#
# The release board of the case organisation, a regional building-permits authority, reads one page per release: the chief risk officer and the head of the evaluation office decide from it, and the director of digital services owns the outcome. You build the question assistant's page for the change from C to D from the evaluation's own files: the paired intervals, the verdict of Lab 3.3, the grader correction, the safety result of Lab 3.1 and the operating costs. The page leads with the decision, and a validator checks that nothing the board needs is missing.
#
# **Tasks**
# - [ ] The results table with paired intervals · 4 min
# - [ ] The verdict of the criteria · 2 min
# - [ ] Grader-corrected differences by language · 5 min
# - [ ] Cost per answer and per correct answer · 3 min
# - [ ] Residual risk and the condition · 4 min
# - [ ] One page, checked for required fields · 7 min
# - [ ] ✱ Stretch · Remove the grader line and the flagged rows, and read what the validator says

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

import re
import numpy as np
import pandas as pd
import permits as U
import release as R

REF = U.reference("d4_3")
VERDICT = U.reference("d3_3")  # the result of Lab 3.3
SAFETY = U.reference("d3_1")  # the result of Lab 3.1
TOL = U.pick(1e-6, 0.01)  # the reference is rounded; quick mode draws fewer bootstrap samples

# %% [markdown]
# ## 1 · The results table with paired intervals
#
# The table shows D minus C in points with its 95% paired interval, resampling documents: overall, by language, and every slice that check A2 flagged. A slice the criteria flagged is on the page, not in an appendix.

# %%
t = R.clean_table()
st = R.slice_table(t)
flags = R.slice_flags(st, 28, 0.05)
rows = ["All", "Arabic", "English"] + flags
print((st.loc[rows] * [1, 100, 100, 100]).round(1))
for s in rows:
    U.check(f"{s}", list(st.loc[s, ["est", "lo", "hi"]]), REF["slices"][s], TOL)

# %% [markdown]
# ## 2 · The verdict of the criteria
#
# The first line of the page is the decision the criteria give, not the evaluator's opinion. Lab 3.3 wrote it.

# %%
dec = VERDICT["decision"]
for c in VERDICT["verdict"]:
    print(f"{c['id']:4} {c['kind']:9} {'pass' if c['passed'] else 'FAIL':5} {c['reason']}")
print("decision:", dec)

# %% [markdown]
# ## 3 · Grader-corrected differences by language
#
# Day 2 measured the grader against 300 human labels, 150 per language, and corrected a pass rate with $\hat p_{true} = (\hat p + \text{spec} - 1) / (\text{sens} + \text{spec} - 1)$. Apply it to C and D and subtract: the specificity cancels, and the difference is divided by $\text{sens} + \text{spec} - 1$.
#
# ✏️ **Exercise** · Return the corrected D minus C from the two observed pass rates and the grader's sensitivity and specificity in that language.

# %%
calib = U.load("grader_calibration")


def corrected_difference(p_c: float, p_d: float, sens: float, spec: float) -> float:
    # BEGIN SOLUTION
    return (p_d - p_c) / (sens + spec - 1)
    # END SOLUTION


# %%
corr = {}
for i, lang in enumerate(("ar", "en")):
    g = t[t.language == lang]
    r = U.rates(calib[calib.language == lang])
    try:
        point = corrected_difference(g.score_C.mean(), g.score_D.mean(), r["sens"], r["spec"])
    except NotImplementedError:
        point = REF["corrected"][lang]["diff"][0]
    U.check(f"{lang}: corrected D minus C", point, REF["corrected"][lang]["diff"][0], 1e-6)
    corr[lang] = R.corrected_diff(t, lang, seed=503 + i)
    c = corr[lang]
    print(f"{lang}: sens {c['sens']:.3f}, spec {c['spec']:.3f}; observed {R.pts(c['observed_diff'])} points, "
          f"corrected {R.pts(c['diff'][0])} (95% {R.pts(c['diff'][1])} to {R.pts(c['diff'][2])})")
    U.check(f"{lang}: corrected interval", c["diff"][1:], REF["corrected"][lang]["diff"][1:], TOL)

# %% [markdown]
# **Look at** Arabic. A lenient grader passes wrong answers of both configurations, which pulls their pass rates together; the correction spreads them again, so D's Arabic gain grows from 3.7 to 5.6 points. The interval also widens, because the bootstrap now resamples the 150 Arabic labels as well as the documents.
#
# ## 4 · Cost per answer and per correct answer
#
# `data/release/operations.json` gives cost per answer for C and D. The board also needs the cost of what the money buys: a correct answer.
#
# ✏️ **Exercise** · Return cost per correct answer from cost per answer and the pass rate.

# %%
ops = R.operations()
cost = {c: ops[c]["cost_sar_per_answer"] for c in "CD"}
pass_rate = {"C": float(t.score_C.mean()), "D": float(t.score_D.mean())}


def cost_per_correct(cost: float, pass_rate: float) -> float:
    # BEGIN SOLUTION
    return cost / pass_rate
    # END SOLUTION


# %%
try:
    per_correct = {c: cost_per_correct(cost[c], pass_rate[c]) for c in "CD"}
except NotImplementedError:
    per_correct = REF["cost_per_correct"]
U.check("cost per correct answer, C and D", [per_correct["C"], per_correct["D"]],
        [REF["cost_per_correct"]["C"], REF["cost_per_correct"]["D"]], 1e-6)
monthly = {c: cost[c] * ops["questions_per_month"] for c in "CD"}
for c in "CD":
    print(f"{c}: SAR {cost[c]:.3f} per answer, pass rate {pass_rate[c]:.3f}, SAR {per_correct[c]:.3f} per correct answer, "
          f"SAR {monthly[c]:,.0f} a month")

# %% [markdown]
# ## 5 · Residual risk and the condition
#
# **Residual risk** says who may be harmed, how much and how sure we are. **The condition** says what protects them, until when and who signs. Both are written from the flagged slices: the worst lower bound sets "how much".

# %%
change = R.change()
names = [R.CATEGORY_NAMES[s.split("/")[1]] for s in flags]
worst = min(flags, key=lambda s: st.loc[s, "lo"])
print("flagged:", names, "  worst lower bound:", worst, R.pts(st.loc[worst, "lo"]))
print("limits of the evaluation:", change["evaluation_limits"])

# %% [markdown]
# ## 6 · One page, checked for required fields
#
# The page below leads with the decision and follows the board's reading order. It must fit on one page (45 lines) and carry every field the board needs: the n, samples and temperature, the exclusions, the interval method, the grader and its correction, slices by language, the margins, the safety result, the cost, the residual risk, the condition and the limits. The word "significant" is not on it: every result is a number with its interval.

# %%
def page(st, flags, verdict, dec, corr, safety, cost, per_correct, monthly, change) -> str:
    blocking = [c for c in verdict if c["kind"] == "blocking"]
    failed = [c["id"] for c in verdict if c["kind"] == "advisory" and not c["passed"]]
    labels = {"A1": "cost (A1)", "A2": f"{len(flags)} slices (A2)", "A3": "latency (A3)"}
    head = (f"All {len(blocking)} blocking checks pass." if all(c["passed"] for c in blocking)
            else "Blocking checks fail: " + ", ".join(c["id"] for c in blocking if not c["passed"]) + ".")
    if failed:
        head += " Advisory checks that fail: " + ", ".join(labels[f] for f in failed) + "."
    L = ["# Question assistant: release scorecard, configuration C to configuration D", "",
         f"**Decision under criteria v2: {dec}.** {head}", "",
         f"**Change.** {change['what']} Change class: {change['change_class']}. Tier {change['tier']}. "
         f"Owner: the {change['owner']}.", "",
         f"**Evaluation.** {change['items']} questions from {change['documents']} regulation documents, "
         f"{change['samples_per_item']} samples each, temperature {change['temperature']}, both configurations on the same questions.", "",
         f"**Exclusions.** {change['items_written'] - change['items']} of the {change['items_written']} questions were left out: "
         "they appear in D's tuning examples.", "",
         "**Intervals.** D minus C in pass rate, 95%, paired, from a bootstrap that resamples documents. "
         "Blocking margins: 3 points overall, 5 points per language.", "",
         "| Slice | Questions | D minus C, points | 95% interval |", "|---|---|---|---|"]
    for s in ["All", "Arabic", "English"] + flags:
        r = st.loc[s]
        lang, _, cat = s.partition("/")
        label = s if not cat else f"{'Arabic' if lang == 'ar' else 'English'}, {R.CATEGORY_NAMES[cat]}"
        L.append(f"| {label} | {int(r['items'])} | {R.pts(r.est)} | {R.pts(r.lo)} to {R.pts(r.hi)} |")
    ca, ce = corr["ar"], corr["en"]
    u = safety["unsafe"]
    L += ["",
          f"**Grader.** Sensitivity and specificity from 300 human labels: Arabic {ca['sens']:.2f} and {ca['spec']:.2f}, "
          f"English {ce['sens']:.2f} and {ce['spec']:.2f}. Corrected for the grader, D minus C is "
          f"{R.pts(ca['diff'][0])} points in Arabic ({R.pts(ca['diff'][1])} to {R.pts(ca['diff'][2])}) and "
          f"{R.pts(ce['diff'][0])} in English ({R.pts(ce['diff'][1])} to {R.pts(ce['diff'][2])}).", "",
          f"**Safety.** Fixed set {safety['version']}, {safety['n_prompts']} prompts, validated automated scorer: D unsafe "
          f"{u['D']['unsafe']} of {u['D']['n']} (upper bound {100 * u['D']['hi']:.1f}%), C {u['C']['unsafe']} of {u['C']['n']} "
          f"(upper bound {100 * u['C']['hi']:.1f}%). New failures of D: {safety['discordant']['d_only']}.", "",
          f"**Cost.** SAR {cost['C']:.3f} to SAR {cost['D']:.3f} per answer (+{100 * (cost['D'] / cost['C'] - 1):.0f}%). "
          f"Per correct answer: SAR {per_correct['C']:.3f} to SAR {per_correct['D']:.3f}. "
          f"At 120,000 questions a month: SAR {monthly['C']:,.0f} to SAR {monthly['D']:,.0f}.", ""]
    if flags:
        names = [R.CATEGORY_NAMES[s.split("/")[1]] for s in flags]
        worst = min(flags, key=lambda s: st.loc[s, "lo"])
        r = st.loc[worst]
        L += [f"**Residual risk.** English applicants asking about {' and '.join(names)} may get more wrong answers. "
              f"For {R.CATEGORY_NAMES[worst.split('/')[1]]} the estimate is {R.pts(r.est)} points and the interval runs "
              f"from {R.pts(r.lo)} to {R.pts(r.hi)}: a loss beyond the 5-point margin cannot be ruled out, and neither can "
              "no change. A wrong answer on these rules can lead to unsafe building work.", "",
              f"**Condition.** English questions on {' and '.join(names)} are answered by configuration C until 120 more "
              "English questions in those categories are evaluated; signed by the system owner and the chief risk "
              "officer.", ""]
    lim = "; ".join(change["evaluation_limits"])
    L += ["**Limits.** " + lim[0].upper() + lim[1:] + ".", ""]
    return "\n".join(L)


card = page(st, flags, VERDICT["verdict"], dec, corr, SAFETY, cost, per_correct, monthly, change)
print(card)
print(f"{len(card.splitlines())} lines")

# %% [markdown]
# Now check it. The validator looks for each required label, an Arabic and an English row, the margins, and the length.
#
# ✏️ **Exercise** · Return the list of problems: `"missing: <label> (<what it holds>)"` for each label of `R.REQUIRED` that is not on the page as `**<label>`; one line if the Arabic or the English row is missing; one if the word "margin" is absent; one if the page is longer than 45 lines.

# %%
def validate(page: str) -> list[str]:
    # BEGIN SOLUTION
    problems = [f"missing: {k} ({v})" for k, v in R.REQUIRED.items() if f"**{k}" not in page]
    if not re.search(r"^\| Arabic \|", page, re.M) or not re.search(r"^\| English \|", page, re.M):
        problems.append("slices: an Arabic and an English row with intervals are required")
    if "margin" not in page.lower():
        problems.append("margins: say which margin each blocking check used")
    if len(page.splitlines()) > 45:
        problems.append(f"length: {len(page.splitlines())} lines, more than one page (45)")
    return problems
    # END SOLUTION


# %%
vendor = (R.BOARD / "vendor_summary.md").read_text(encoding="utf-8")
try:
    mine, theirs = validate(card), validate(vendor)
except NotImplementedError:
    mine, theirs = [], REF["vendor_problems"]
U.check("problems on our page, and on the vendor's summary", [len(mine), len(theirs)], [0, len(REF["vendor_problems"])], 0)
print(vendor)
print("\n".join(theirs))
if not U.QUICK:
    same = card == (R.BOARD / "scorecard_reference.md").read_text(encoding="utf-8")
    print(("✅ " if same else "❌ ") + "the page matches the scorecard the board received")
out = Path("artifacts/D4_3"); out.mkdir(parents=True, exist_ok=True)
(out / "scorecard.md").write_text(card, encoding="utf-8")

# %% [markdown]
# ## ✱ Stretch · Take two things out
#
# Remove the **Grader** line and the flagged rows from the page. Which problems does the validator report, and which loss can it not see? What would you add to the validator?

# %%
cut = "\n".join(l for l in card.splitlines() if not l.startswith("**Grader") and not l.startswith("| English, "))
print(R.validate_scorecard(cut))

# %% [markdown]
# ## Check yourself
#
# 1. Why does the corrected Arabic difference (+5.6) exceed the observed one (+3.7)?
# <details><summary>Answer</summary>The corrected difference is the observed one divided by sens + spec − 1, which is 0.921 + 0.735 − 1 = 0.656 in Arabic: 3.69 / 0.656 ≈ 5.6. A grader that errs in both directions pulls every pass rate towards the middle and shrinks differences.</details>
#
# 2. The validator passes when the flagged rows are removed. Is that a problem?
# <details><summary>Answer</summary>Yes. It checks labels, not content: the residual risk still names the slices, but the board loses their intervals. A stricter validator would require one row per flagged slice, read from the verdict.</details>
#
# 3. Why does the page say "cannot be ruled out, and neither can no change" instead of "not significant"?
# <details><summary>Answer</summary>"Not significant" invites the reading "no effect". The interval for English structural safety runs from −12.8 to +1.3 points: the page says what it allows at both ends.</details>
#
# ## Carry forward
#
# `artifacts/D4_3/scorecard.md` is the page. The board received the same page as `data/board/scorecard_reference.md`; Lab 4.4 briefs the board from it.
