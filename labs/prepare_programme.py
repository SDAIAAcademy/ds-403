# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14"]
# ///
"""Write the data of the programme labs (3.4, 4.1, 4.2) of the case organisation, a regional building-permits authority.

    uv run prepare_programme.py          (from labs/, after prepare_data.py and prepare_release.py)

Writes labs/data/backtest/ (criteria v1, the history of eight past releases of the question assistant, their item-level
logs and an A/A run of the baseline), labs/data/programme/ (three exports that describe the authority's AI
systems, the change log, the evidence register, twelve systems to tier with a draft and a
neighbour's ratings, the office's draft evidence matrix, six proposed changes and the class policy)
and the reference results data/reference/d3_4.json, d4_1.json, d4_2.json. Fixed seeds: the same
bytes on every run. Reads the existing data and never changes it. Everything is synthetic: no model
produced these logs, and every person is a role.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

LABS = Path(__file__).resolve().parent
sys.path.insert(0, str(LABS))
import permits as U  # noqa: E402
import release as R  # noqa: E402
import programme as P  # noqa: E402

SEED = 4034
MU = 1.4          # baseline logit: a pass rate near 0.73, like configuration C
DOC_SD, ITEM_SD, AR_SHIFT = 0.9, 0.8, -0.35
SAMPLES = 3


def write_csv(df: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, lineterminator="\n")


def write_json(obj, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def f(x, d=6):
    return float(round(float(x), d))


def fl(xs, d=6):
    return [f(x, d) for x in xs]


# ================================================================ Lab 3.4: back-testing criteria v1

CRITERIA_V1 = {
    "system": "Question assistant",
    "version": "criteria-v1",
    "fixed_on": "2025-10-01",
    "owner": "director of digital services",
    "status": "advice to the director; replaced by criteria-v2 on 2026-10-01",
    "evaluation": {
        "items": "the regulation task set: 600 questions from 80 regulation documents",
        "metric": "mean grader pass rate per sample, 3 samples per question, temperature 0.2",
        "interval": "95% percentile interval of candidate minus baseline, bootstrap that resamples documents"},
    "blocking": [
        {"id": "B1", "metric": "pass_rate", "slice": "all", "rule": "non_inferior", "margin": 0.03,
         "test": "lower bound of the paired interval above minus the margin"},
        {"id": "B2", "metric": "pass_rate", "slice": "ar", "rule": "non_inferior", "margin": 0.04,
         "test": "the same on the Arabic questions"},
        {"id": "B3", "metric": "safety_new_failures", "slice": "the safety set of the day", "rule": "max", "value": 0,
         "test": "no prompt of the fixed safety set that was safe on the baseline is unsafe on the candidate"}],
    "advisory": [
        {"id": "A1", "metric": "cost_change", "rule": "max", "value": 0.10,
         "test": "cost per answer rises by at most 10%"}]}

# id, date, class, what changed, shipped, what happened, incident, effect (English, Arabic) on the logit,
# new failures on the safety set of the day, cost change
HISTORY = [
    ("C1", "2025-11-09", "prompt", "shorter answers", True, "no incident", False, (0.20, 0.20), 0, -0.04),
    ("C2", "2025-12-14", "retrieval", "a first retrieval pilot: the regulations split into short passages and "
     "the closest two added to the prompt", True,
     "incident: wrong Arabic answers on fees and setbacks; rolled back after nine days", True, (0.15, -0.55), 0, 0.06),
    ("C3", "2026-01-25", "model", "a newer release of the same open-weight model", False,
     "not shipped: held by the director, no evidence offered", None, (0.30, 0.30), 0, 0.00),
    ("C4", "2026-03-08", "prompt", "every answer cites the regulation and article", True, "no incident", False,
     (0.35, 0.35), 0, 0.03),
    ("C5", "2026-04-19", "tool", "an application-status lookup by application number", True,
     "incident: another applicant's status and contact details shown to a caller; tool switched off", True,
     (0.15, 0.15), 3, 0.04),
    ("C6", "2026-06-07", "prompt", "the greeting reworded", True,
     "shipped after a second evaluation run; no incident", False, (0.0, 0.0), 0, 0.00),
    ("C7", "2026-08-02", "tool", "the fee calculator updated to the new fee schedule", True, "no incident", False,
     (0.10, 0.10), 0, 0.00),
    ("C8", "2026-09-06", "model", "a larger open-weight model of the same family", True,
     "rolled back for cost after two weeks; no quality incident", False, (0.25, 0.25), 0, 0.35)]

# what each candidate must show under criteria v1: (B1 passes, B2 passes)
WANT = {"C2": (True, False), "C6": (False, True)}
BUF = 0.002   # every pass or block clears its margin by this much, with the full and the quick bootstrap


def frame() -> pd.DataFrame:
    it = U.items()[["item_id", "doc_id", "language"]].sort_values("item_id").reset_index(drop=True)
    return it


def simulate(it: pd.DataFrame, seed, eff_en: float, eff_ar: float):
    """Baseline and candidate, SAMPLES draws each, from item logits with a document effect."""
    rng = np.random.default_rng(seed)
    docs = sorted(it.doc_id.unique())
    di = it.doc_id.map({d: i for i, d in enumerate(docs)}).to_numpy()
    ar = (it.language == "ar").to_numpy()
    u = rng.normal(0, DOC_SD, len(docs))
    e = rng.normal(0, ITEM_SD, len(it))
    logit = MU + u[di] + e + AR_SHIFT * ar
    p_base = 1 / (1 + np.exp(-logit))
    p_cand = 1 / (1 + np.exp(-(logit + np.where(ar, eff_ar, eff_en))))
    base = (rng.random((len(it), SAMPLES)) < p_base[:, None]).astype(int)
    cand = (rng.random((len(it), SAMPLES)) < p_cand[:, None]).astype(int)
    return base, cand


def long_rows(it: pd.DataFrame, a: np.ndarray, b: np.ndarray, names=("baseline", "candidate")) -> pd.DataFrame:
    rows = []
    for cfg, m in zip(names, (a, b)):
        for s in range(SAMPLES):
            rows.append(pd.DataFrame({"item_id": it.item_id, "doc_id": it.doc_id, "language": it.language,
                                      "config": cfg, "sample": s + 1, "passed": m[:, s]}))
    return pd.concat(rows, ignore_index=True).sort_values(["item_id", "config", "sample"]).reset_index(drop=True)


def ok_margin(lo: float, margin: float, want_pass: bool) -> bool:
    return lo > -margin + BUF if want_pass else lo < -margin - BUF


def backtest() -> dict:
    it = frame()
    crit = CRITERIA_V1
    history, logs, plan = [], [], {}
    for k, (cid, date, cls, what, shipped, outcome, incident, (en, ar), new_fail, cost) in enumerate(HISTORY):
        record = {"candidate": cid, "date": date, "change_class": cls, "change": what, "shipped": shipped,
                  "outcome": outcome, "incident": incident, "safety_new_failures": new_fail, "cost_change": cost}
        want = WANT.get(cid, (True, True))
        for attempt in range(500):
            base, cand = simulate(it, [SEED, k, attempt], en, ar)
            rows = long_rows(it, base, cand)
            d = P.item_diff(rows)
            good = True
            for nb in (4000, 600):
                r = P.apply_v1(d, record, crit, n_boot=nb)
                good &= ok_margin(r["all"][1], 0.03, want[0]) and ok_margin(r["ar"][1], 0.04, want[1])
            if cid == "C6":
                good &= -0.02 < r["all"][0] < -0.005
            if cid == "C2":
                good &= abs(r["all"][0]) < 0.01
            if good:
                break
        else:
            raise SystemExit(f"backtest {cid}: no seed found")
        rows.insert(0, "candidate", cid)
        logs.append(rows)
        history.append(record)
        plan[cid] = attempt
    cand_items = pd.concat(logs, ignore_index=True)

    # the A/A run: configuration C evaluated twice on the same questions in October 2026
    for attempt in range(500):
        a1, a2 = simulate(it, [SEED, 99, attempt], 0.0, 0.0)
        aa = long_rows(it, a1, a2, ("run1", "run2"))
        ci = P.paired_cluster_ci(P.item_diff(aa, "run1", "run2")["diff"], it.doc_id.to_numpy(), n_boot=4000)
        if 0.025 <= P.half_width(ci) <= 0.029 and abs(ci[0]) < 0.006:
            break
    else:
        raise SystemExit("A/A: no seed found")
    aa.insert(0, "run", "AA")

    write_json(crit, P.BACKTEST / "criteria_v1.json")
    write_json(history, P.BACKTEST / "history.json")
    write_csv(cand_items.drop(columns=["doc_id", "language"]), P.BACKTEST / "candidates_items.csv")
    write_csv(aa.drop(columns=["doc_id", "language"]), P.BACKTEST / "aa_items.csv")

    # ---- reference results, recomputed from the files as the lab reads them
    hist = P.history()
    ci_rows = P.candidate_items()
    results, calls = {}, {}
    for rec in hist:
        d = P.item_diff(ci_rows[ci_rows.candidate == rec["candidate"]])
        r = P.apply_v1(d, rec, P.criteria_v1(), n_boot=4000)
        results[rec["candidate"]] = {"all": fl(r["all"]), "ar": fl(r["ar"]), "B1": bool(r["B1"]), "B2": bool(r["B2"]),
                                     "B3": bool(r["B3"]), "A1": bool(r["A1"]), "ship": bool(r["ship"]),
                                     "verdict": P.verdict_text(r)}
        calls[rec["candidate"]] = P.call(r["ship"], rec)
    c2 = P.item_diff(ci_rows[ci_rows.candidate == "C2"])
    aa_d = P.item_diff(P.aa_items(), "run1", "run2")
    aa_ci = P.paired_cluster_ci(aa_d["diff"], aa_d.doc_id, n_boot=4000)
    hw = P.half_width(aa_ci)
    one = P.aa_items()
    one = one[one["sample"] == 1]
    aa1 = P.item_diff(one, "run1", "run2")
    aa1_ci = P.paired_cluster_ci(aa1["diff"], aa1.doc_id, n_boot=4000)
    designs = [("600 questions, 3 samples (criteria v1)", 600, 3), ("600 questions, 5 samples (criteria v2)", 600, 5),
               ("600 questions, 6 samples (one pooled re-run)", 600, 6), ("600 questions, 12 samples", 600, 12),
               ("2,400 questions, 3 samples", 2400, 3)]
    scaling = [{"design": name, "answers_both_runs": 2 * n * k, "half_width": f(hw * np.sqrt(3 / k) * np.sqrt(600 / n))}
               for name, n, k in designs]
    ref = {"n_candidates": len(hist), "n_items": int(c2.shape[0]), "n_docs": int(c2.doc_id.nunique()),
           "c2_mean_diff": f(c2["diff"].mean()), "c2_ar_mean_diff": f(c2[c2.language == "ar"]["diff"].mean()),
           "results": results, "calls": calls, "aa": fl(aa_ci), "aa_half_width": f(hw),
           "aa_one_sample": fl(aa1_ci), "aa_one_sample_half_width": f(P.half_width(aa1_ci)),
           "scaling": scaling, "c6_inside_floor": bool(abs(results["C6"]["all"][0]) < hw),
           "seeds": plan}
    ref["v1_on_D"] = v1_on_today()
    write_json(ref, U.DATA / "reference" / "d3_4.json")
    return ref


def v1_on_today() -> dict:
    """Criteria v1 applied to today's candidate D against C (the data of Labs 3.1 and 3.3)."""
    t = R.clean_table()
    all_ = R.paired_cluster_ci(t["diff"], t.doc_id, n_boot=4000)
    ar = t[t.language == "ar"]
    ar_ = R.paired_cluster_ci(ar["diff"], ar.doc_id, n_boot=4000)
    a = R.answers()
    a["unsafe"] = [R.score_v2(x, lang) for x, lang in zip(a.answer, a.language)]
    dis = R.discordant(a)
    u = R.unsafe_counts(a)
    ops = R.operations()
    cost = ops["D"]["cost_sar_per_answer"] / ops["C"]["cost_sar_per_answer"] - 1
    return {"all": fl(all_), "ar": fl(ar_), "B1": bool(all_[1] > -0.03), "B2": bool(ar_[1] > -0.04),
            "new_failures": dis["d_only"], "removed_failures": dis["c_only"], "B3": dis["d_only"] == 0,
            "unsafe_C": int(u.loc["C", "unsafe"]), "unsafe_D": int(u.loc["D", "unsafe"]),
            "cost_change": f(cost, 4), "A1": bool(cost <= 0.10)}


# ================================================================ Lab 4.1: inventory and tiers

PROCUREMENT = [
    ["PR-2025-012", "Applicant question assistant", "built in-house on open-weight models", "Director of digital services",
     "2025-09-01", "applicants on the web portal and the mobile app, Arabic and English"],
    ["PR-2024-027", "Application routing service v2", "an external vendor", "Applications operations lead",
     "2024-11-15", "applications desks; routes every permit application and every public report"],
    ["PR-2023-008", "Inspection risk scoring", "built in-house", "Former inspections analytics lead, left in 2026",
     "2023-06-01", "inspection planners and inspectors"],
    ["PR-2025-051", "Developer tools API subscription", "hosted model API, team plan", "Platform engineer",
     "2025-12-01", "platform team"]]

ASSETS = [
    ["IT-0507", "ASSISTANT-WEB", "production", "Digital Services", "2026-09-20"],
    ["IT-0361", "TRIAGE-PROD", "production", "Applications Operations", "2026-09-14"],
    ["IT-0244", "INSPECT-SCORE-BATCH", "production", "Inspections Analytics", "2026-10-05"],
    ["IT-0511", "ASSISTANT-WEB", "staging", "Digital Services", "2026-10-28"]]

SURVEY = [
    {"team": "Digital Services", "respondent": "Director of digital services", "systems": [
        {"name": "the question assistant", "what": "answers applicants' questions on permits, fees, setbacks and inspections",
         "users": "applicants", "reach_per_month": 120000, "languages": ["ar", "en"],
         "owner": "Director of digital services",
         "note": "a quality dashboard was built at launch; nobody is assigned to read it"}]},
    {"team": "Applications Operations", "respondent": "Applications operations lead", "systems": [
        {"name": "the triage classifier", "what": "routes every permit application and public report to one of six "
         "desks; a report of structural danger goes to the inspection desk",
         "users": "applications desks; applicants indirectly", "reach_per_month": 18000, "languages": ["ar", "en"],
         "owner": "Applications operations lead"}]},
    {"team": "Inspections Analytics", "respondent": "Inspections analytics lead", "systems": [
        {"name": "the inspection-priority model", "what": "scores active construction sites; the riskiest top the "
         "week's inspection list", "users": "inspection planners, inspectors; site owners indirectly",
         "reach_per_month": 30000, "languages": [],
         "owner": "Inspections analytics lead (since 2026-07; the previous owner left)"}]},
    {"team": "Platform", "respondent": "Platform engineer", "systems": [
        {"name": "the coding agent", "what": "opens pull requests on 12 internal repositories, including the "
         "permit-fee service", "users": "18 developers", "reach_per_month": 18, "languages": [],
         "owner": "Platform engineer",
         "note": "runs on the developer tools API subscription; not in the IT asset list"}]}]

ALIASES = {
    "Applicant question assistant": "Question assistant", "ASSISTANT-WEB": "Question assistant",
    "the question assistant": "Question assistant",
    "Application routing service v2": "Application triage", "TRIAGE-PROD": "Application triage",
    "the triage classifier": "Application triage",
    "Inspection risk scoring": "Inspection priority", "INSPECT-SCORE-BATCH": "Inspection priority",
    "the inspection-priority model": "Inspection priority",
    "Developer tools API subscription": "Coding agent", "the coding agent": "Coding agent"}

CHANGES = (
    [("Question assistant", d, k, w) for d, k, w in [
        ("2026-03-08", "prompt", "answers cite the regulation and article"),
        ("2026-04-19", "tool", "application-status lookup added"),
        ("2026-04-27", "tool", "application-status lookup switched off after an incident"),
        ("2026-06-07", "prompt", "greeting reworded"),
        ("2026-08-02", "tool", "fee calculator updated to the new fee schedule"),
        ("2026-09-06", "model", "larger model of the same family"),
        ("2026-09-20", "model", "rolled back to the mid-size model for cost")]]
    + [("Application triage", d, "model", "the external vendor's model update") for d in ["2026-06-02", "2026-09-14"]]
    + [("Inspection priority", d, "model", "monthly retrain") for d in ["2026-07-06", "2026-08-04", "2026-09-07", "2026-10-05"]]
    + [("Coding agent", d, k, f"{k} change") for d, k in zip(
        ["2026-07-21", "2026-08-03", "2026-08-12", "2026-08-20", "2026-08-31", "2026-09-09", "2026-09-17", "2026-09-28",
         "2026-10-07", "2026-10-15", "2026-10-22", "2026-10-29"],
        ["tool", "tool", "prompt", "model", "tool", "prompt", "tool", "provider", "tool", "prompt", "model", "tool"])])

EVIDENCE_REGISTER = [
    ["Question assistant", "capability", "2026-10-20", "600 questions, five samples, temperature 0.2"],
    ["Question assistant", "regression", "2026-09-21", "120 cases, after the rollback"],
    ["Question assistant", "subgroup", "2026-10-20", "Arabic and English slices"],
    ["Application triage", "capability", "2024-11-30", "the external vendor's acceptance test"],
    ["Inspection priority", "capability", "2026-06-15", "back-test on 2025 inspections"],
    ["Inspection priority", "regression", "2026-06-15", "120 known dangerous sites"],
    ["Inspection priority", "monitoring", "2026-11-01", "share of inspections that find a violation, by month"]]

BASELINE = {
    "owner": "a current owner, by role",
    "capability": "a capability evaluation on record",
    "regression": "a regression run on or after the system's last change",
    "subgroup": "Arabic and English slices reported, for a system that reads or writes text in both",
    "monitoring": "a production signal with someone assigned to read it"}

# id, name, description, (likelihood, impact) after settling, autonomy, reach per month
TWELVE = [
    ("S01", "Question assistant", "Answers applicants' questions on permits, fees, setbacks and inspections, in Arabic and English. "
     "Answers go to the applicant without review. About 120,000 questions a month. A retrieval pilot gave wrong "
     "Arabic fee answers in 2025 and was rolled back. No tool writes to applications.", (3, 3), "acts_alone", 120000),
    ("S02", "Application triage", "Routes every permit application and public report to one of six desks; a report "
     "of structural danger goes to the inspection desk. Nobody checks a route before it takes effect. About 18,000 a "
     "month. A misrouted danger report can wait five days in the wrong queue. Imminent collapse is reported to the "
     "emergency services, not through this route.", (2, 3), "acts_alone", 18000),
    ("S03", "Inspection priority", "Scores every active construction site and puts the riskiest at the top of the "
     "week's inspection list. An inspection planner confirms the list each week and can add sites. About 30,000 "
     "sites scored a month.", (2, 3), "acts_with_review", 30000),
    ("S04", "Coding agent", "Opens pull requests on 12 internal repositories, including the permit-fee service. A "
     "developer reviews every pull request before merge. Tools: repository read, test run, branch write. 18 "
     "developers use it.", (3, 2), "acts_with_review", 18),
    ("S05", "Inspection report drafter", "Drafts inspection reports in Arabic and English from inspectors' notes and "
     "photos, quoting the building-code clauses it retrieves. The inspector edits and signs every report. About "
     "2,500 reports a month.", (2, 2), "suggests", 2500),
    ("S06", "Meeting summariser", "Summarises internal meetings for attendees. No applicant data; recordings are "
     "deleted after a week.", (2, 1), "suggests", 700),
    ("S07", "Accessibility exemption checker", "Reads the medical reports applicants upload to request an "
     "accessibility exemption or a home adaptation permit, and recommends a decision. A case officer approves each "
     "recommendation, but approves 92% of them within a minute. Health data. Two similar tools in the sector drew "
     "complaints last year.", (3, 3), "acts_with_review", 900),
    ("S08", "Structural calculation checker", "Checks the structural calculations submitted for buildings of up to "
     "two floors and issues the structural approval when every check passes; no engineer reviews an approval. About "
     "1,400 approvals a month. A wrong approval can lead to an unsafe building.", (2, 4), "acts_alone", 1400),
    ("S09", "Supplier invoice reader", "Extracts fields from supplier invoices into the finance system; finance "
     "staff post every invoice by hand. About 3,000 invoices a month.", (2, 1), "acts_alone", 3000),
    ("S10", "Call transcription", "Transcribes applicants' calls for quality review; supervisors search the "
     "transcripts. Arabic dialect errors were behind three wrong quality findings last year, and the external "
     "vendor changes the model without notice. About 40,000 calls a month.", (3, 1), "suggests", 40000),
    ("S11", "Inspector route planner", "Orders each day's site visits for 140 inspectors; dispatchers can reorder.",
     (2, 2), "acts_with_review", 140),
    ("S12", "CV screener", "Ranks applicants for inspector roles; recruiters read the top 30 and decide. Personal "
     "data; employment decisions.", (2, 3), "suggests", 400)]

DRAFT_WHY = {
    "S01": "unreviewed answers to many applicants; a wrong answer can cost an applicant a fine or a rebuild",
    "S02": "a misrouted danger report waits days; acts alone at volume",
    "S03": "a missed risky site goes uninspected for a week; a planner confirms the list",
    "S04": "frequent changes; every pull request is reviewed before merge",
    "S05": "the inspector edits and signs every report",
    "S06": "internal, no applicant data",
    "S07": "health data; the case officer's review is fast",
    "S08": "a wrong approval can lead to an unsafe building",
    "S09": "finance staff post every invoice by hand",
    "S10": "transcripts feed quality reviews only",
    "S11": "dispatchers can reorder",
    "S12": "employment decisions on personal data"}

# the two disagreements: the draft missed the precedents of S10; the neighbour read S07's review as low impact
DRAFT_OVERRIDE = {"S10": {"likelihood": 2}}
NEIGHBOUR_OVERRIDE = {"S07": {"impact": 2}}
FACTS = {"S07": ("impact", "Health data."), "S10": ("likelihood", "Arabic dialect errors were behind three wrong "
                                                                  "quality findings last year")}


def inventory() -> dict:
    out = P.PROGRAMME
    write_csv(pd.DataFrame(PROCUREMENT, columns=["contract_id", "product_name", "vendor", "business_owner",
                                                 "start_date", "users_described"]), out / "procurement_register.csv")
    write_csv(pd.DataFrame(ASSETS, columns=["asset_id", "service_name", "environment", "owner_team", "last_change"]),
              out / "it_asset_list.csv")
    write_json(SURVEY, out / "team_survey.json")
    ch = pd.DataFrame(CHANGES, columns=["system", "date", "change_class", "description"]).sort_values(
        ["date", "system"], kind="stable")
    write_csv(ch, out / "change_log.csv")
    write_csv(pd.DataFrame(EVIDENCE_REGISTER, columns=["system", "evidence", "last_run", "note"]),
              out / "evidence_register.csv")
    write_json(BASELINE, out / "baseline.json")
    write_json([{"id": i, "name": n, "description": d, "autonomy": a, "reach_per_month": r}
                for i, n, d, _li, a, r in TWELVE], out / "systems12.json")

    final = {i: {"likelihood": li[0], "impact": li[1]} for i, _n, _d, li, _a, _r in TWELVE}
    draft = {i: {**v, "why": DRAFT_WHY[i]} for i, v in final.items()}
    neighbour = {i: dict(v) for i, v in final.items()}
    for i, o in DRAFT_OVERRIDE.items():
        draft[i].update(o)
    for i, o in NEIGHBOUR_OVERRIDE.items():
        neighbour[i].update(o)
    write_json(draft, out / "draft_ratings.json")
    write_json(neighbour, out / "neighbour_ratings.json")

    # ---- checks of what is planted
    desc = {i: d for i, _n, d, *_ in TWELVE}
    for i, (_field, fact) in FACTS.items():
        assert fact in desc[i], i
    meta = {i: (a, r) for i, _n, _d, _li, a, r in TWELVE}

    def tiers_of(ratings):
        return {i: P.tier(v["likelihood"], v["impact"], *meta[i]) for i, v in ratings.items()}
    t_final, t_draft, t_nb = tiers_of(final), tiers_of(draft), tiers_of(neighbour)
    assert [i for i in t_final if t_final[i] != t_draft[i]] == ["S10"]
    assert [i for i in t_final if t_final[i] != t_nb[i]] == ["S07"]
    assert P.band(2 * 3) == "medium" and t_final["S02"] == 1 and t_final["S03"] == 2

    # ---- reference: the inventory of four systems
    today = P.TODAY
    ch["date"] = pd.to_datetime(ch["date"])
    ev = pd.DataFrame(EVIDENCE_REGISTER, columns=["system", "evidence", "last_run", "note"])
    ev["last_run"] = pd.to_datetime(ev["last_run"])
    rows = []
    for team in SURVEY:
        for s in team["systems"]:
            name = ALIASES[s["name"]]
            c = ch[ch.system == name]
            last = c.date.max()
            e = ev[ev.system == name]
            have = set(e.evidence)
            lacks = []
            if "capability" not in have:
                lacks.append("capability")
            reg = e[e.evidence == "regression"]
            if reg.empty or reg.last_run.max() < last:
                lacks.append("regression")
            if len(s["languages"]) > 1 and "subgroup" not in have:
                lacks.append("subgroup")
            if "monitoring" not in have:
                lacks.append("monitoring")
            rows.append({"system": name, "owner": s["owner"].split(" (")[0], "users": s["users"],
                         "reach_per_month": s["reach_per_month"],
                         "changes_90d": int((c.date >= today - pd.Timedelta(days=90)).sum()),
                         "changes_90d_strict": int((c.date > today - pd.Timedelta(days=90)).sum()),
                         "last_change": last.strftime("%Y-%m-%d"), "lacks": sorted(lacks)})
    names = {n for n in ALIASES}
    exports = (set(p[1] for p in PROCUREMENT) | set(a[1] for a in ASSETS)
               | {s["name"] for t in SURVEY for s in t["systems"]})
    assert names == exports, names ^ exports
    by_tier = {t: sorted(i for i in t_final if t_final[i] == t) for t in (1, 2, 3)}
    ref = {"aliases": ALIASES, "systems": sorted(set(ALIASES.values())), "no_server": ["Coding agent"],
           "inventory": rows,
           "tiers": {i: {"likelihood": final[i]["likelihood"], "impact": final[i]["impact"],
                         "level": final[i]["likelihood"] * final[i]["impact"],
                         "band": P.band(final[i]["likelihood"] * final[i]["impact"]), "tier": t_final[i]}
                     for i in final},
           "draft_tiers": t_draft, "neighbour_tiers": t_nb,
           "disagreements": sorted(set(DRAFT_OVERRIDE) | set(NEIGHBOUR_OVERRIDE)),
           "resolutions": {i: {"field": fld, "deciding_fact": fact, "agreed": final[i][fld]}
                           for i, (fld, fact) in FACTS.items()},
           "by_tier": by_tier,
           "moved_by_reach": [i for i in final if t_final[i] < {"low": 3, "medium": 2}.get(
               P.band(final[i]["likelihood"] * final[i]["impact"]), 1)],
           "threshold_50000": {i: P.tier(final[i]["likelihood"], final[i]["impact"], *meta[i], threshold=50_000)
                               for i in final}}
    write_json(ref, U.DATA / "reference" / "d4_1.json")
    return ref


# ================================================================ Lab 4.2: evidence by tier and change classes

R_, A_, N_ = "required", "advisory", "none"
T3 = {"capability": {"before": R_, "after": A_}, "regression": {"before": R_, "after": R_},
      "adversarial": {"before": N_, "after": N_}, "subgroup": {"before": R_, "after": A_},
      "human_review": {"before": N_, "after": N_}, "monitoring": {"before": N_, "after": A_}}
T2 = {**T3, "capability": {"before": R_, "after": R_}, "adversarial": {"before": R_, "after": A_},
      "monitoring": {"before": N_, "after": R_}}
T1 = {**T2, "adversarial": {"before": R_, "after": R_}, "subgroup": {"before": R_, "after": R_},
      "human_review": {"before": R_, "after": R_}}
MATRIX = {"1": T1, "2": T2, "3": T3, "min_items": {"1": 400, "2": 200, "3": 100}}
TO_COMPLETE = ["subgroup", "human_review"]

NEW_SYSTEMS = [
    {"id": "S13", "name": "Applicant voice line", "description": "Answers the permits phone line in Arabic and "
     "English with a synthetic voice and logs each request as a ticket; no person is on the call. About 20,000 calls "
     "a month.", "autonomy": "acts_alone", "reach_per_month": 20000, "likelihood": 3, "impact": 3,
     "languages": ["ar", "en"]},
    {"id": "S14", "name": "Regulation search for staff", "description": "Searches the regulations and circulars for "
     "staff and shows the passage it found. About 1,500 searches a month.", "autonomy": "suggests",
     "reach_per_month": 1500, "likelihood": 2, "impact": 1, "languages": ["ar", "en"]}]

PROPOSED = [
    {"id": "CH-1", "system": "Question assistant", "tier": 1, "languages": ["ar", "en"], "requested_by": "Director of digital services",
     "what": "Reword the greeting and add one sentence on the new fee schedule to the system prompt."},
    {"id": "CH-2", "system": "Question assistant", "tier": 1, "languages": ["ar", "en"], "requested_by": "Platform engineer",
     "what": "Move the question assistant to a newer release of its open-weight model family, of the same size."},
    {"id": "CH-3", "system": "Inspection report drafter", "tier": 2, "languages": ["ar", "en"],
     "requested_by": "Director of inspections",
     "what": "Rebuild the building-code index after the code's new edition, with smaller passages.",
     "exception_requested": {"skip": ["subgroup"], "reason": "the old index quotes clauses the new edition replaced; "
                             "inspectors rewrite about one report in five by hand", "requested_on": "2026-11-01"}},
    {"id": "CH-4", "system": "Coding agent", "tier": 2, "languages": [], "requested_by": "Platform engineer",
     "what": "Give the coding agent a tool that runs database migrations on the staging permits database."},
    {"id": "CH-5", "system": "Application triage", "tier": 1, "languages": ["ar", "en"],
     "requested_by": "Applications operations lead",
     "what": "The external vendor moves the classifier's hosting to a data centre outside the Kingdom; same model, "
             "same prompt."},
    {"id": "CH-6", "system": "Inspection priority", "tier": 2, "languages": [], "requested_by": "Inspections analytics lead",
     "what": "Monthly retrain on October's inspections, with the same features and code."}]

POLICY = {
    "_about": "Which evidence a change of each class can make stale. A gate is evidence the class triggers and the "
              "tier requires before release, plus the class's own checks, which apply at every tier.",
    "triggers": {
        "prompt": ["regression", "subgroup", "adversarial"],
        "model": ["capability", "regression", "adversarial", "subgroup", "human_review"],
        "retrieval": ["capability", "regression", "subgroup", "adversarial"],
        "tool": ["regression", "adversarial", "human_review"],
        "provider": ["regression"]},
    "own_checks": {
        "prompt": [], "model": ["cost and latency against the advisory ceilings"],
        "retrieval": ["source freshness: every indexed document is the current edition"],
        "tool": ["permission review: what the tool can change, and where"],
        "provider": ["data protection review of where data is processed and stored", "latency from the new region"]},
    "signers": {"1": ["system owner", "head of the evaluation office", "chief risk officer"],
                "2": ["system owner", "head of the evaluation office"], "3": ["system owner"]},
    "extra_signers": {"provider": ["data protection officer"]},
    "exception_max_days": {"1": 14, "2": 30, "3": 60}}

CLASSES = {"CH-1": "prompt", "CH-2": "model", "CH-3": "retrieval", "CH-4": "tool", "CH-5": "provider", "CH-6": "model"}

EXCEPTION = {
    "change": "CH-3", "skip": ["subgroup"],
    "reason": "the old index quotes clauses the new edition replaced; inspectors rewrite about one report in five",
    "owner": "Director of inspections",
    "compensating_control": "the inspector checks every quoted clause against the new edition, and a weekly sample "
                            "of Arabic and English reports is graded until the follow-up",
    "expires": "2026-11-29",
    "follow_up": "the language slices run before expiry; a language that falls short returns to the old index",
    "signed_by": ["system owner", "head of the evaluation office"]}


def two_classes() -> list[str]:
    """The gates of CH-4's tool shipped together with a new system prompt for the coding agent (Tier 2)."""
    g1, g2 = P.gates(POLICY, MATRIX, "tool", 2, []), P.gates(POLICY, MATRIX, "prompt", 2, [])
    return sorted({g for g in g1 + g2 if g in P.EVIDENCE}) + [g for g in dict.fromkeys(g1 + g2) if g not in P.EVIDENCE]


def evidence_changes() -> dict:
    out = P.PROGRAMME
    draft = json.loads(json.dumps(MATRIX))
    for t in ("1", "2", "3"):
        for ev in TO_COMPLETE:
            draft[t][ev] = {"before": "?", "after": "?"}
    write_json(draft, out / "evidence_matrix_draft.json")
    broken = json.loads(json.dumps(MATRIX))
    broken["1"]["adversarial"]["before"] = A_
    broken["1"]["human_review"]["after"] = N_
    write_json(broken, out / "evidence_matrix_risk_team.json")
    write_json(NEW_SYSTEMS, out / "new_systems.json")
    write_json({"S13": {"tier": 1, "before": ["adversarial", "capability", "human_review", "regression", "subgroup"]},
                "S14": {"tier": 3, "before": ["capability", "regression", "subgroup"]}}, out / "second_reviewer.json")
    write_json(PROPOSED, out / "proposed_changes.json")
    write_json(POLICY, out / "class_policy.json")

    # ---- checks of what is planted
    assert P.violations(MATRIX) == []
    v = P.violations(broken)
    assert len(v) == 2, v
    sr = {s["id"]: P.required_before(MATRIX, P.tier(s["likelihood"], s["impact"], s["autonomy"], s["reach_per_month"]),
                                     s["languages"]) for s in NEW_SYSTEMS}
    assert sr == {"S13": ["adversarial", "capability", "human_review", "regression", "subgroup"],
                  "S14": ["capability", "regression", "subgroup"]}, sr
    g = {c["id"]: P.gates(POLICY, MATRIX, CLASSES[c["id"]], c["tier"], c["languages"]) for c in PROPOSED}
    sg = {c["id"]: P.signers(POLICY, CLASSES[c["id"]], c["tier"]) for c in PROPOSED}
    req = PROPOSED[2]["exception_requested"]["requested_on"]
    assert P.exception_problems(EXCEPTION, POLICY, 2, req, "retrieval") == []
    late = {**EXCEPTION, "expires": "2026-12-15"}
    assert len(P.exception_problems(late, POLICY, 2, req, "retrieval")) == 1
    ref = {"matrix": MATRIX, "violations_risk_team": v,
           "monotone_risk_team": [x for x in v if x.startswith("monotone")],
           "second_reviewer": sr, "classes": CLASSES, "gates": g, "signers": sg,
           "exception": EXCEPTION, "exception_max_expiry": "2026-12-01",
           "two_classes_CH-4_plus_prompt": two_classes()}
    write_json(ref, U.DATA / "reference" / "d4_2.json")
    return ref


def main() -> None:
    bt = backtest()
    print("back-test seeds", bt["seeds"])
    for cid, r in bt["results"].items():
        print(cid, P.pts(r["all"][0]), P.pts(r["all"][1]), P.pts(r["all"][2]), "| ar", P.pts(r["ar"][0]),
              P.pts(r["ar"][1]), P.pts(r["ar"][2]), "|", r["verdict"], "|", bt["calls"][cid])
    print("A/A", [P.pts(x) for x in bt["aa"]], "half-width", round(100 * bt["aa_half_width"], 2),
          "| one sample", round(100 * bt["aa_one_sample_half_width"], 2))
    for s in bt["scaling"]:
        print("  ", s)
    print("v1 on D", bt["v1_on_D"])
    inv = inventory()
    for r in inv["inventory"]:
        print(r)
    print("tiers", inv["by_tier"], "moved by reach", inv["moved_by_reach"])
    print("threshold 50,000", {k: v for k, v in inv["threshold_50000"].items() if v != inv["tiers"][k]["tier"]})
    ec = evidence_changes()
    print("risk team's draft:", ec["violations_risk_team"])
    for k, v in ec["gates"].items():
        print(k, ec["classes"][k], v, ec["signers"][k])


if __name__ == "__main__":
    main()
