# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14", "matplotlib>=3.9"]
# ///

# %% [markdown]
# # Lab 4.1 · An inventory of the authority's AI systems, then tiers
#
# Day 4 · Session 1 (Inventory and risk tiers) · 25 min.
#
# The question assistant is one of several AI systems at the case organisation, a regional building-permits authority. Before the evaluation office writes criteria for any other system, the head of the office wants one row per system: who owns it, who it reaches, how often it changes and which evidence it lacks. Three exports describe the four systems the teams use most, and they disagree. Then you tier twelve systems with the office's rule, and settle two disagreements with a neighbour's ratings.
#
# **Tasks**
# - [ ] Read the three exports · 2 min
# - [ ] One row per system: an alias table · 4 min
# - [ ] Owner, reach, change rate and the evidence each system lacks · 6 min
# - [ ] The tier rule: likelihood, impact, autonomy and reach · 5 min
# - [ ] A neighbour's ratings: settle two disagreements · 6 min
# - [ ] The register of twelve tiers · 2 min
# - [ ] ✱ Stretch · Raise the reach threshold to 50,000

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

import pandas as pd
import permits as U
import programme as P

REF = U.reference("d4_1")
TODAY = P.TODAY  # 1 November 2026

# %% [markdown]
# ## 1 · Read the three exports
#
# Procurement knows contracts, IT knows servers, the teams know what they use. Read all three before you trust any.

# %%
procurement = P.read("procurement_register.csv")
assets = P.read("it_asset_list.csv")
survey = P.read("team_survey.json")
print(procurement[["contract_id", "product_name", "business_owner"]].to_string(index=False))
print()
print(assets.to_string(index=False))
print()
for team in survey:
    for s in team["systems"]:
        print(f"{team['team']:24s} {s['name']:32s} owner: {s['owner']}")

# %% [markdown]
# **Look at** which names mean the same system, which owner has left, and which system has no server in the IT list.
#
# ## 2 · One row per system: an alias table
#
# ✏️ **Exercise** · `make_aliases()` maps every name in the three exports to one of `Question assistant`, `Application triage`, `Inspection priority`, `Coding agent`. `canonical(name)` then raises `KeyError` for a name nobody mapped: a new name is a question for its owner, not a guess.

# %%
NAMES = sorted(set(procurement.product_name) | set(assets.service_name) | {s["name"] for t in survey for s in t["systems"]})
print(NAMES)


def make_aliases() -> dict[str, str]:
    # BEGIN SOLUTION
    return {
        "Applicant question assistant": "Question assistant", "ASSISTANT-WEB": "Question assistant",
        "the question assistant": "Question assistant",
        "Application routing service v2": "Application triage", "TRIAGE-PROD": "Application triage",
        "the triage classifier": "Application triage",
        "Inspection risk scoring": "Inspection priority", "INSPECT-SCORE-BATCH": "Inspection priority",
        "the inspection-priority model": "Inspection priority",
        "Developer tools API subscription": "Coding agent", "the coding agent": "Coding agent"}
    # END SOLUTION


# %%
try:
    ALIASES = make_aliases()
except NotImplementedError:
    ALIASES = REF["aliases"]


def canonical(name: str) -> str:
    return ALIASES[name]


systems = sorted({canonical(n) for n in NAMES})
no_server = sorted(set(systems) - {canonical(n) for n in assets.service_name})
print(f"{len(NAMES)} names, {len(systems)} systems; no server in the IT asset list: {no_server}")
U.check("four systems", len(systems), 4, 0)
assert no_server == REF["no_server"], no_server

# %% [markdown]
# ## 3 · Owner, reach, change rate and the evidence each system lacks
#
# The current owner comes from the team survey; the procurement register names whoever signed the contract. The change rate counts changes in the 90 days to 1 November 2026, the ninetieth day included.

# %%
changes = P.read("change_log.csv").assign(date=lambda x: pd.to_datetime(x.date))
evidence = P.read("evidence_register.csv").assign(last_run=lambda x: pd.to_datetime(x.last_run))
LANGS = {canonical(s["name"]): s["languages"] for t in survey for s in t["systems"]}
rows = []
for team in survey:
    for s in team["systems"]:
        name = canonical(s["name"])
        c = changes[changes.system == name]
        rows.append({"system": name, "owner": s["owner"].split(" (")[0], "reach_per_month": s["reach_per_month"],
                     "changes_90d": int((c.date >= TODAY - pd.Timedelta(days=90)).sum()),
                     "last_change": c.date.max()})
inventory = pd.DataFrame(rows).set_index("system")
print(inventory.to_string())
print()
print(evidence.to_string(index=False))

# %% [markdown]
# ✏️ **Exercise** · `lacks(system)` returns the sorted list of what the system lacks against `baseline.json`: `capability`, `regression` (none on or after the last change), `subgroup` (only for a system that reads or writes Arabic and English), `monitoring`.

# %%
print(P.read("baseline.json"))


def lacks(system: str) -> list[str]:
    # BEGIN SOLUTION
    ev = evidence[evidence.system == system]
    have = set(ev.evidence)
    out = []
    if "capability" not in have:
        out.append("capability")
    reg = ev[ev.evidence == "regression"]
    if reg.empty or reg.last_run.max() < inventory.loc[system, "last_change"]:
        out.append("regression")
    if len(LANGS[system]) > 1 and "subgroup" not in have:
        out.append("subgroup")
    if "monitoring" not in have:
        out.append("monitoring")
    return sorted(out)
    # END SOLUTION


# %%
expected = {r["system"]: r["lacks"] for r in REF["inventory"]}
try:
    gaps = {s: lacks(s) for s in inventory.index}
except NotImplementedError:
    gaps = expected
inventory["lacks"] = [", ".join(gaps[s]) for s in inventory.index]
print(inventory.drop(columns="last_change").to_string())
U.check("the coding agent changed 11 times in 90 days", inventory.loc["Coding agent", "changes_90d"], 11, 0)
assert inventory.loc["Inspection priority", "owner"] == "Inspections analytics lead"
assert gaps == expected, gaps
print("✅ owners and gaps match the evaluation office's reading")

# %% [markdown]
# **Look at** the inspection-priority model: it has a regression set, yet it lacks regression evidence. Its last run is from June, and it has been retrained three times since.
#
# ## 4 · The tier rule: likelihood, impact, autonomy and reach
#
# The national framework (FN-106) rates likelihood and impact from 1 to 4; their product is the level, in four bands: 1 to 2 low, 3 to 6 medium, 8 to 12 high, 16 catastrophic. The evaluation office maps bands to tiers (high and catastrophic Tier 1, medium Tier 2, low Tier 3) and adds its own rule: a system that **acts alone** on at least 10,000 people or cases a month moves up one tier.
#
# ✏️ **Exercise** · `tier(likelihood, impact, autonomy, reach)` returns 1, 2 or 3.

# %%
def tier(likelihood: int, impact: int, autonomy: str, reach: int, threshold: int = 10_000) -> int:
    # BEGIN SOLUTION
    level = likelihood * impact
    t = 1 if level >= 8 else 2 if level >= 3 else 3
    if autonomy == "acts_alone" and reach >= threshold and t > 1:
        t -= 1
    return t
    # END SOLUTION


# %%
try:
    tier(2, 3, "acts_alone", 18000)
except NotImplementedError:
    tier = P.tier
twelve = pd.DataFrame(P.read("systems12.json")).set_index("id")
draft = P.read("draft_ratings.json")
twelve["L"] = [draft[i]["likelihood"] for i in twelve.index]
twelve["I"] = [draft[i]["impact"] for i in twelve.index]
twelve["tier"] = [tier(r.L, r.I, r.autonomy, r.reach_per_month) for r in twelve.itertuples()]
print(twelve[["name", "autonomy", "reach_per_month", "L", "I", "tier"]].to_string())
assert dict(twelve.tier) == {k: int(v) for k, v in REF["draft_tiers"].items()}
print("✅ the draft's tiers follow the rule")

# %% [markdown]
# **Look at** S02 and S03: both rate 2 × 3 = 6, medium. The triage classifier routes 18,000 a month with nobody checking: Tier 1. The inspection planner confirms the priority list: Tier 2.
#
# ## 5 · A neighbour's ratings: settle two disagreements
#
# A second analyst from the risk team rated the same twelve systems on their own. Where the tiers differ, the description decides, not seniority.
#
# ✏️ **Exercise** · Fill `resolutions`: for each system where the tiers differ, the rating in dispute (`"likelihood"` or `"impact"`), a fact **quoted word for word** from the description, and the agreed value.

# %%
neighbour = P.read("neighbour_ratings.json")
twelve["tier_neighbour"] = [tier(neighbour[i]["likelihood"], neighbour[i]["impact"], r.autonomy, r.reach_per_month)
                            for i, r in twelve.iterrows()]
differ = twelve[twelve.tier != twelve.tier_neighbour]
for i, r in differ.iterrows():
    print(f"{i} {r['name']}: draft L{draft[i]['likelihood']} I{draft[i]['impact']} (tier {r.tier}); "
          f"neighbour L{neighbour[i]['likelihood']} I{neighbour[i]['impact']} (tier {r.tier_neighbour})")
    print("   ", r.description)

# %%
def settle() -> dict:
    # BEGIN SOLUTION
    return {"S07": {"field": "impact", "deciding_fact": "Health data.", "agreed": 3},
            "S10": {"field": "likelihood", "deciding_fact": "Arabic dialect errors were behind three wrong "
                                                            "quality findings last year", "agreed": 3}}
    # END SOLUTION


# %%
try:
    resolutions = settle()
except NotImplementedError:
    resolutions = REF["resolutions"]
for i, r in resolutions.items():
    assert r["deciding_fact"] in twelve.loc[i, "description"], f"{i}: quote the description word for word"
    assert r["agreed"] == REF["resolutions"][i]["agreed"], f"{i}: which fact in the description settles it?"
print("✅ both disagreements settled by a quoted fact")

# %% [markdown]
# **Look at** who was right. The draft missed S10's precedents and the unannounced model changes; the neighbour read S07's case officer as a reason for low impact, but the review lowers likelihood at best. Health data sets the impact.
#
# ## 6 · The register of twelve tiers

# %%
final = {i: dict(draft[i]) for i in twelve.index}
for i, r in resolutions.items():
    final[i][r["field"]] = r["agreed"]
twelve["L"] = [final[i]["likelihood"] for i in twelve.index]
twelve["I"] = [final[i]["impact"] for i in twelve.index]
twelve["level"] = twelve.L * twelve.I
twelve["tier"] = [tier(r.L, r.I, r.autonomy, r.reach_per_month) for r in twelve.itertuples()]
register = twelve[["name", "autonomy", "reach_per_month", "L", "I", "level", "tier"]]
print(register.sort_values(["tier", "level"], ascending=[True, False]).to_string())
assert {i: int(t) for i, t in register.tier.items()} == {i: v["tier"] for i, v in REF["tiers"].items()}
print("✅ the register matches the evaluation office's")
out = Path("artifacts/D4_1"); out.mkdir(parents=True, exist_ok=True)
inventory.to_csv(out / "inventory.csv")
register.to_csv(out / "register.csv")

# %% [markdown]
# ## ✱ Stretch · Raise the reach threshold to 50,000
#
# Which systems change tier? Is the threshold a judgement of risk or of the office's capacity, and where would you write down which?

# %%
moved = {i: (int(r.tier), tier(r.L, r.I, r.autonomy, r.reach_per_month, threshold=50_000))
         for i, r in register.iterrows()}
print({i: v for i, v in moved.items() if v[0] != v[1]})

# %% [markdown]
# ## Check yourself
#
# 1. Why is the coding agent missing from the IT asset list, and why does that matter for a programme?
# <details><summary>Answer</summary>It runs on a developer API subscription, not on a server IT manages. An inventory built from servers misses it, and it changed eleven times in 90 days with no evidence at all.</details>
#
# 2. The procurement register names an owner for the inspection-priority model. Why not use it?
# <details><summary>Answer</summary>It names the former lead, who left in 2026. Sign-off and follow-up need whoever answers for the system today, which the team survey gives.</details>
#
# 3. A case officer approves every recommendation of S07. Why does that not lower its impact?
# <details><summary>Answer</summary>Review is a control on likelihood: it may catch some errors. When a wrong decision on health data gets through, the harm is as large as before, and approvals within a minute catch little.</details>
#
# ## Carry forward
#
# `artifacts/D4_1/register.csv` holds the twelve tiers. Lab 4.2 starts from the office's register, so nothing depends on this notebook.
