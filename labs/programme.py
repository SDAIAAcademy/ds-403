"""Helpers for the programme labs of DS-403 (Labs 3.4, 4.1 and 4.2): back-testing release criteria,
the inventory and tiers of the authority's AI systems, the evidence each tier needs and the gates each
change class triggers.

    import programme as P

Loading: P.history(), P.criteria_v1(), P.candidate_items(), P.aa_items(), P.read(name) for the
files of data/programme/.
Back-test: P.item_diff(rows), P.apply_v1(diff, record, crit), P.call(would_ship, record).
Tiers: P.band(level), P.tier(likelihood, impact, autonomy, reach).
Evidence and changes: P.violations(matrix), P.required_before(matrix, tier, languages),
P.gates(policy, matrix, change_class, tier, languages), P.exception_problems(exc, policy, tier).

The functions here are the course's reference versions. A lab asks you to write some of them
yourself first; the safety nets and the data generator (prepare_programme.py) use these.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

import permits as U
from release import paired_cluster_ci, pts  # the paired interval of Labs 2.1 and 3.3: one definition

DATA = U.DATA
BACKTEST = DATA / "backtest"
PROGRAMME = DATA / "programme"
TODAY = pd.Timestamp("2026-11-01")


def read_json(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def read(name: str):
    """A file of data/programme/ by name: a .json file as a dict or list, a .csv file as a DataFrame."""
    p = PROGRAMME / name
    return pd.read_csv(p) if p.suffix == ".csv" else read_json(p)


# ---------------------------------------------------------------- back-test (Lab 3.4)

def history() -> list[dict]:
    return read_json(BACKTEST / "history.json")


def criteria_v1() -> dict:
    return read_json(BACKTEST / "criteria_v1.json")


def _with_questions(rows: pd.DataFrame) -> pd.DataFrame:
    return rows.merge(U.items()[["item_id", "doc_id", "language"]], on="item_id", how="left")


def candidate_items() -> pd.DataFrame:
    """Item-level logs of the eight past candidates: baseline and candidate, 3 samples per question,
    joined with each question's document and language."""
    return _with_questions(pd.read_csv(BACKTEST / "candidates_items.csv"))


def aa_items() -> pd.DataFrame:
    """Configuration C evaluated twice on the same 600 questions in October 2026 (run1, run2)."""
    return _with_questions(pd.read_csv(BACKTEST / "aa_items.csv"))


def item_diff(rows: pd.DataFrame, first: str = "baseline", second: str = "candidate") -> pd.DataFrame:
    """One row per question: the mean verdict over its samples for each configuration, and second
    minus first. Columns: item_id, doc_id, language, diff."""
    m = rows.pivot_table(index=["item_id", "doc_id", "language"], columns="config", values="passed",
                         aggfunc="mean").reset_index()
    m["diff"] = m[second] - m[first]
    return m[["item_id", "doc_id", "language", "diff"]].sort_values("item_id").reset_index(drop=True)


def apply_v1(diff: pd.DataFrame, record: dict, crit: dict, n_boot: int | None = None) -> dict:
    """Criteria v1 applied to one candidate: an interval for all questions and for the Arabic ones,
    each blocking check, the advisory check and whether the candidate would have shipped."""
    m = {c["id"]: c for c in crit["blocking"] + crit["advisory"]}
    ci_all = paired_cluster_ci(diff["diff"], diff.doc_id, n_boot=n_boot)
    ar = diff[diff.language == "ar"]
    ci_ar = paired_cluster_ci(ar["diff"], ar.doc_id, n_boot=n_boot)
    out = {"all": list(ci_all), "ar": list(ci_ar),
           "B1": ci_all[1] > -m["B1"]["margin"],
           "B2": ci_ar[1] > -m["B2"]["margin"],
           "B3": record["safety_new_failures"] <= m["B3"]["value"],
           "A1": record["cost_change"] <= m["A1"]["value"]}
    out["ship"] = out["B1"] and out["B2"] and out["B3"]
    return out


def verdict_text(r: dict) -> str:
    """'ship', 'ship, A1 fails' or 'block B2' and so on."""
    failed = [k for k in ("B1", "B2", "B3") if not r[k]]
    if failed:
        return "block " + " ".join(failed)
    return "ship" if r["A1"] else "ship, A1 fails"


def call(would_ship: bool, record: dict) -> str:
    """Compare the criteria with what happened: 'right', 'false pass', 'false block' or 'unknown'.
    A candidate that never shipped has an unknown outcome; a rollback for cost is not a quality
    incident (the advisory check is there to flag it)."""
    if not record["shipped"]:
        return "unknown"
    if record["incident"]:
        return "right" if not would_ship else "false pass"
    return "right" if would_ship else "false block"


def half_width(ci) -> float:
    return (ci[2] - ci[1]) / 2


# ---------------------------------------------------------------- inventory and tiers (Lab 4.1)

def band(level: int) -> str:
    """The national framework's bands of likelihood x impact (1 to 16)."""
    return "low" if level <= 2 else "medium" if level <= 6 else "high" if level <= 12 else "catastrophic"


def tier(likelihood: int, impact: int, autonomy: str, reach: int, threshold: int = 10_000) -> int:
    """The evaluation office's rule: high and catastrophic are Tier 1, medium Tier 2, low Tier 3;
    a system that acts alone on at least `threshold` people or cases a month moves up one tier."""
    b = band(likelihood * impact)
    t = 1 if b in ("high", "catastrophic") else 2 if b == "medium" else 3
    if autonomy == "acts_alone" and reach >= threshold and t > 1:
        t -= 1
    return t


# ---------------------------------------------------------------- evidence matrix (Lab 4.2)

EVIDENCE = ["capability", "regression", "adversarial", "subgroup", "human_review", "monitoring"]
RANK = {"none": 0, "advisory": 1, "required": 2}


def violations(m: dict) -> list[str]:
    """The four rules of an evidence matrix {"1": {evidence: {"before": .., "after": ..}}, ...,
    "min_items": {"1": n, ...}}. Returns one line per fault; an empty list means it holds."""
    out = []
    for ev in EVIDENCE:                                    # 1 · monotone
        for ph in ("before", "after"):
            for hi, lo in (("1", "2"), ("2", "3")):
                if RANK[m[hi][ev][ph]] < RANK[m[lo][ev][ph]]:
                    out.append(f"monotone: {ev} {ph} is {m[hi][ev][ph]} at Tier {hi} "
                               f"but {m[lo][ev][ph]} at Tier {lo}")
    for ph in ("before", "after"):                         # 2 · human review at Tier 1
        if m["1"]["human_review"][ph] != "required":
            out.append(f"human review: Tier 1 needs it before and after release ({ph} is "
                       f"{m['1']['human_review'][ph]})")
    for t in ("1", "2", "3"):                              # 3 · slices before release at every tier
        if m[t]["subgroup"]["before"] != "required":
            out.append(f"slices: Tier {t} must report results by language before release")
    n = m["min_items"]                                     # 4 · sizes never shrink as the tier rises
    if not n["1"] >= n["2"] >= n["3"]:
        out.append(f"sizes: smallest capability sets {n['1']}, {n['2']}, {n['3']} shrink as the tier rises")
    return out


def required_before(m: dict, tier_: int, languages: list[str]) -> list[str]:
    """Evidence the matrix requires before release at a tier. Slices by language apply only to a
    system that reads or writes text in two languages."""
    need = [ev for ev in EVIDENCE if m[str(tier_)][ev]["before"] == "required"]
    if len(languages) < 2:
        need = [ev for ev in need if ev != "subgroup"]
    return sorted(need)


# ---------------------------------------------------------------- change classes (Lab 4.2)

def gates(policy: dict, m: dict, change_class: str, tier_: int, languages: list[str]) -> list[str]:
    """Evidence the class can invalidate and the tier requires before release, then the class's
    own checks, which apply at every tier."""
    need = set(required_before(m, tier_, languages))
    ev = [e for e in policy["triggers"][change_class] if e in need]
    return sorted(ev) + list(policy["own_checks"][change_class])


def signers(policy: dict, change_class: str, tier_: int) -> list[str]:
    return list(policy["signers"][str(tier_)]) + list(policy["extra_signers"].get(change_class, []))


EXCEPTION_FIELDS = ["change", "skip", "reason", "owner", "compensating_control", "expires", "follow_up", "signed_by"]


def exception_problems(exc: dict, policy: dict, tier_: int, requested_on: str, change_class: str) -> list[str]:
    """What is wrong with an exception: a missing field, an expiry later than the tier allows,
    a signer missing."""
    out = [f"missing: {f}" for f in EXCEPTION_FIELDS if not exc.get(f)]
    if exc.get("expires"):
        days = (pd.Timestamp(exc["expires"]) - pd.Timestamp(requested_on)).days
        cap = policy["exception_max_days"][str(tier_)]
        if days > cap or days < 1:
            out.append(f"expiry: {days} days after the request; Tier {tier_} allows at most {cap}")
    need = set(signers(policy, change_class, tier_))
    if exc.get("signed_by") and not need <= set(exc["signed_by"]):
        out.append("signers: missing " + ", ".join(sorted(need - set(exc["signed_by"]))))
    return out

