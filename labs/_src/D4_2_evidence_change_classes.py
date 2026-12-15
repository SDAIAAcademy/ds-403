# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14", "matplotlib>=3.9"]
# ///

# %% [markdown]
# # Lab 4.2 · Evidence by tier, and the gates of six changes
#
# Day 4 · Session 2 (Evidence by tier and change classes) · 25 min.
#
# The register of Lab 4.1 says how much each AI system of the case organisation, a regional building-permits authority, matters. The head of the evaluation office now needs two things written down: the evidence each tier must show before and after release, in a form a validator can check, and the gates each kind of change triggers. Six changes are waiting in the queue, and one owner has asked to skip a gate.
#
# **Tasks**
# - [ ] Six kinds of evidence and the office's draft matrix · 2 min
# - [ ] Complete two rows: language slices and human review · 4 min
# - [ ] Check the four rules, on yours and on the risk team's draft · 4 min
# - [ ] A second reviewer on two new systems · 3 min
# - [ ] Classify six proposed changes · 3 min
# - [ ] The gates of each change at its system's tier · 5 min
# - [ ] One exception, with an owner, a control, an expiry and a follow-up · 4 min
# - [ ] ✱ Stretch · A change of two classes at once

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
import pandas as pd
import permits as U
import programme as P

REF = U.reference("d4_2")

# %% [markdown]
# ## 1 · Six kinds of evidence and the office's draft matrix
#
# **Capability**: does it do the task, on a registered set. **Regression**: did anything that worked break. **Adversarial**: misuse and unsafe requests, such as the fixed safety set of Lab 3.1. **Subgroup**: results by language. **Human review**: people grade what graders cannot. **Monitoring**: a production signal with an owner. Each cell is `required`, `advisory` or `none`, before and after release.

# %%
draft = P.read("evidence_matrix_draft.json")


def show(m: dict) -> pd.DataFrame:
    return pd.DataFrame({f"Tier {t} {ph}": {ev: m[t][ev][ph] for ev in P.EVIDENCE}
                         for t in ("3", "2", "1") for ph in ("before", "after")})


print(show(draft).to_string())
print("smallest capability set:", draft["min_items"])

# %% [markdown]
# ## 2 · Complete two rows: language slices and human review
#
# The office's policy: every system that serves Arabic and English reports both before release, at every tier; Tier 1 also reports them after release, in monitoring. Human review is what distinguishes Tier 1, before and after release; lower tiers do not require it.
#
# ✏️ **Exercise** · `complete(m)` returns a copy of the draft with the `subgroup` and `human_review` rows filled for the three tiers.

# %%
def complete(m: dict) -> dict:
    m = copy.deepcopy(m)
    # BEGIN SOLUTION
    for t, sub_after, hr in (("1", "required", "required"), ("2", "advisory", "none"), ("3", "advisory", "none")):
        m[t]["subgroup"] = {"before": "required", "after": sub_after}
        m[t]["human_review"] = {"before": hr, "after": hr}
    # END SOLUTION
    return m


# %%
try:
    matrix = complete(draft)
except NotImplementedError:
    matrix = REF["matrix"]
print(show(matrix).loc[["subgroup", "human_review"]].to_string())

# %% [markdown]
# ## 3 · Check the four rules
#
# A matrix is defensible when someone else can check it. **1 · Monotone**: whatever a tier requires, every higher tier requires. **2 · Human review**: Tier 1 requires it before and after release. **3 · Slices**: every tier reports results by language before release. **4 · Sizes**: the smallest capability set never shrinks as the tier rises.
#
# ✏️ **Exercise** · `monotone_faults(m)` returns one line per cell where a higher tier asks for less than the tier below it (`none` < `advisory` < `required`, Tier 1 is the highest). `P.violations` checks all four rules with the same first rule.

# %%
RANK = {"none": 0, "advisory": 1, "required": 2}


def monotone_faults(m: dict) -> list[str]:
    # BEGIN SOLUTION
    out = []
    for ev in P.EVIDENCE:
        for ph in ("before", "after"):
            for hi, lo in (("1", "2"), ("2", "3")):
                if RANK[m[hi][ev][ph]] < RANK[m[lo][ev][ph]]:
                    out.append(f"monotone: {ev} {ph} is {m[hi][ev][ph]} at Tier {hi} but {m[lo][ev][ph]} at Tier {lo}")
    return out
    # END SOLUTION


# %%
risk_team = P.read("evidence_matrix_risk_team.json")
try:
    mine = monotone_faults(risk_team)
except NotImplementedError:
    mine = REF["monotone_risk_team"]
print("your monotone check on the risk team's draft:", mine)
print("all four rules, your matrix:", P.violations(matrix))
print("all four rules, the risk team's draft:")
for v in P.violations(risk_team):
    print("  ", v)
assert mine == REF["monotone_risk_team"], mine
assert P.violations(matrix) == [], "your matrix breaks a rule"
print("✅ your matrix holds; the validator finds both faults in the draft")

# %% [markdown]
# **Look at** the first fault. A lower tier asking for something a higher tier forgot usually means two people wrote the two rows.
#
# ## 4 · A second reviewer on two new systems
#
# A rule is a rule when someone else applies it and gets your answer. The second reviewer tiered two systems that are not yet in the register and listed the evidence they need before release. Your tier rule and your matrix must reproduce both.

# %%
new = P.read("new_systems.json")
second = P.read("second_reviewer.json")
for s in new:
    t = P.tier(s["likelihood"], s["impact"], s["autonomy"], s["reach_per_month"])
    need = P.required_before(matrix, t, s["languages"])
    agree = t == second[s["id"]]["tier"] and need == second[s["id"]]["before"]
    print(f"{s['id']} {s['name']}: Tier {t}, before release {need}  {'✅ agrees' if agree else '❌ differs'}")
    assert agree

# %% [markdown]
# ## 5 · Classify six proposed changes
#
# A change belongs to the class of what changed: **prompt**, **model** (a scheduled retrain is a new model: new data), **retrieval** (the index or its passages), **tool**, or **provider** (who serves the same model, and where).
#
# ✏️ **Exercise** · `classify()` returns `{change id: class}`.

# %%
proposed = P.read("proposed_changes.json")
policy = P.read("class_policy.json")
for c in proposed:
    print(f"{c['id']} {c['system']} (Tier {c['tier']}): {c['what']}")


def classify() -> dict[str, str]:
    # BEGIN SOLUTION
    return {"CH-1": "prompt", "CH-2": "model", "CH-3": "retrieval", "CH-4": "tool", "CH-5": "provider",
            "CH-6": "model"}
    # END SOLUTION


# %%
try:
    classes = classify()
except NotImplementedError:
    classes = REF["classes"]
assert classes == REF["classes"], {k: v for k, v in classes.items() if v != REF["classes"][k]}
print("✅ six classes")

# %% [markdown]
# ## 6 · The gates of each change at its system's tier
#
# A gate is evidence the class can make stale **and** the tier requires before release, plus the class's own checks, which apply at every tier. Use the matrix the office adopted (yours, if your checks passed).
#
# ✏️ **Exercise** · `gates(change_class, tier, languages)` returns the sorted evidence, followed by the class's own checks in the policy's order.

# %%
print(json.dumps(policy["triggers"], indent=1))
print(json.dumps(policy["own_checks"], indent=1))
M = REF["matrix"]


def gates(change_class: str, tier: int, languages: list[str]) -> list[str]:
    # BEGIN SOLUTION
    need = set(P.required_before(M, tier, languages))
    ev = sorted(e for e in policy["triggers"][change_class] if e in need)
    return ev + list(policy["own_checks"][change_class])
    # END SOLUTION


# %%
rows = []
for c in proposed:
    try:
        g = gates(classes[c["id"]], c["tier"], c["languages"])
    except NotImplementedError:
        g = REF["gates"][c["id"]]
    rows.append({"change": c["id"], "class": classes[c["id"]], "tier": c["tier"], "gates": "; ".join(g),
                 "signed by": ", ".join(P.signers(policy, classes[c["id"]], c["tier"]))})
    assert g == REF["gates"][c["id"]], (c["id"], g)
gate_table = pd.DataFrame(rows)
print(gate_table[["change", "class", "tier", "gates"]].to_string(index=False))
print()
print(gate_table[["change", "signed by"]].to_string(index=False))

# %% [markdown]
# **Look at** CH-2 and CH-6: the same class, different tiers. Human review only at Tier 1, and no language slices for a model that reads no text. CH-5 needs one regression run for quality, and a signature that is not the evaluation office's: the data protection officer's, because applicants' data would be processed outside the Kingdom.
#
# ## 7 · One exception
#
# CH-3's owner asks to skip the language slices: the old index quotes clauses that the new edition replaced. An exception that never expires becomes the policy, so it needs an owner, a compensating control, an expiry within the tier's limit, a follow-up and the tier's signers.
#
# ✏️ **Exercise** · Write `exception` for CH-3.

# %%
ask = next(c for c in proposed if c["id"] == "CH-3")
print(ask["exception_requested"])
print("longest exception at Tier", ask["tier"], ":", policy["exception_max_days"][str(ask["tier"])], "days")


def write_exception() -> dict:
    # BEGIN SOLUTION
    return {"change": "CH-3", "skip": ["subgroup"],
            "reason": "the old index quotes clauses the new edition replaced; inspectors rewrite about one report in five",
            "owner": "Director of inspections",
            "compensating_control": "the inspector checks every quoted clause against the new edition, and a weekly "
                                    "sample of Arabic and English reports is graded until the follow-up",
            "expires": "2026-11-29",
            "follow_up": "the language slices run before expiry; a language that falls short returns to the old index",
            "signed_by": ["system owner", "head of the evaluation office"]}
    # END SOLUTION


# %%
try:
    exception = write_exception()
except NotImplementedError:
    exception = REF["exception"]
problems = P.exception_problems(exception, policy, ask["tier"], ask["exception_requested"]["requested_on"], classes["CH-3"])
print(problems or "✅ the exception is complete and expires in time")
assert problems == []
out = Path("artifacts/D4_2"); out.mkdir(parents=True, exist_ok=True)
(out / "evidence_matrix.json").write_text(json.dumps(matrix, indent=1), encoding="utf-8")
gate_table.to_csv(out / "gates.csv", index=False)
(out / "exception_CH-3.json").write_text(json.dumps(exception, indent=1), encoding="utf-8")

# %% [markdown]
# ## ✱ Stretch · A change of two classes at once
#
# The platform engineer wants to ship CH-4's migration tool together with a new system prompt for the coding agent. Which gates apply?

# %%
g1, g2 = P.gates(policy, M, "tool", 2, []), P.gates(policy, M, "prompt", 2, [])
both = sorted({g for g in g1 + g2 if g in P.EVIDENCE}) + [g for g in dict.fromkeys(g1 + g2) if g not in P.EVIDENCE]
print(both)
assert both == REF["two_classes_CH-4_plus_prompt"]

# %% [markdown]
# ## Check yourself
#
# 1. The owner of the Tier 3 regulation search, which serves Arabic and English, asks to skip language slices "because it is low risk". What does the matrix say?
# <details><summary>Answer</summary>No. Every tier reports results by language before release. A low tier lowers how much evidence is needed, not whose results count.</details>
#
# 2. Why does CH-5, a provider change with the same model and prompt, need a regression run at all?
# <details><summary>Answer</summary>The same model served elsewhere can differ in version, quantisation, defaults and limits. One regression run shows whether anything moved.</details>
#
# 3. CH-3's owner asks for two more weeks when the exception expires. What do you ask first?
# <details><summary>Answer</summary>Whether the follow-up ran. If the slices were run and one language falls short, the follow-up already says what happens; a second exception for the same gate goes to the signers with the reason the first one was not enough.</details>
#
# ## Carry forward
#
# `artifacts/D4_2/` holds the matrix, the gate table and the exception. Lab 4.3 writes the scorecard of a Tier 1 retrieval change: the question assistant from C to D.
