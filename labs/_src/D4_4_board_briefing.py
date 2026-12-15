# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14", "matplotlib>=3.9"]
# ///

# %% [markdown]
# # Lab 4.4 · Brief the release board
#
# Day 4 · Session 4 (Briefing a release board) · 25 min.
#
# You have five minutes at the release board of the case organisation, a regional building-permits authority. The chief risk officer and the head of the evaluation office have the scorecard of Lab 4.3 in front of them (`data/board/scorecard_reference.md`), and the director of digital services owns the decision. A colleague drafted the script. You check its order and length, trace every number to the card, fix the numbers that are not on it, and answer two challenges the board is likely to raise.
#
# **Tasks**
# - [ ] Read the card the board has · 2 min
# - [ ] Check the script's order and length · 3 min
# - [ ] Trace every number to the card · 5 min
# - [ ] Fix the numbers that are not on the card · 5 min
# - [ ] Answer two challenges · 7 min
# - [ ] Rehearse in groups of four · 3 min
# - [ ] ✱ Stretch · Answer the data protection officer's question in the same way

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
import re
import permits as U
import release as R

REF = U.reference("d4_4")
WPM = REF["words_per_minute"]  # 130 words a minute: five minutes is at most 650 words

# %% [markdown]
# ## 1 · Read the card the board has
#
# The board reads the card while you talk. Every number you say should be one they can find on it.

# %%
card = (R.BOARD / "scorecard_reference.md").read_text(encoding="utf-8")
print(card)

# %% [markdown]
# ## 2 · Check the script's order and length
#
# A board reads in this order: the **decision**, the **evidence**, the **uncertainty at both ends**, the **residual risk**, the **cost**, the **conditions**. The draft should follow it and leave time for questions.

# %%
draft = (R.BOARD / "draft_script.md").read_text(encoding="utf-8")
ORDER = ["Decision", "Evidence", "Uncertainty at both ends", "Residual risk", "Cost", "Conditions"]
headings = re.findall(r"^## (.+)$", draft, re.M)
words = len(draft.split())
print(draft)
print("headings:", headings)
print(f"{words} words, about {words / WPM:.1f} minutes at {WPM} words a minute")
assert headings == ORDER, "the script is not in the board's order"
assert words <= 5 * WPM

# %% [markdown]
# ## 3 · Trace every number to the card
#
# A number in the script that is not on the card is either a typing error or a number you derived on the way. The board cannot check either while you speak. Compare numbers as written, without sign, with thousands commas removed.
#
# ✏️ **Exercise** · Return the numbers of `text`, in order, that do not appear on `card`. `R.NUM` is a pattern for a number.

# %%
def untraced(text: str, card: str) -> list[str]:
    # BEGIN SOLUTION
    on_card = {n.replace(",", "") for n in R.NUM.findall(card)}
    return [n for n in R.NUM.findall(text) if n.replace(",", "") not in on_card]
    # END SOLUTION


# %%
try:
    missing = untraced(draft, card)
except NotImplementedError:
    missing = REF["draft_untraced"]
assert missing == REF["draft_untraced"], missing
print("not on the card:", missing)
for mt in R.NUM.finditer(draft):
    if mt.group(0) in missing:
        print("  ...", draft[max(0, mt.start() - 60): mt.end() + 25].replace("\n", " "))

# %% [markdown]
# **Look at** where each one came from. "6 times fewer" divides 18 by 3; "about 40%" rounds the card's +37%; "SAR 1,320 more a month" subtracts SAR 3,600 from SAR 4,920. Each is true or nearly so, and each makes the board do arithmetic to check you.
#
# ## 4 · Fix the numbers that are not on the card
#
# Replace each derived number with the numbers the card gives, keeping the sentence's meaning.
#
# ✏️ **Exercise** · Return the script with every untraced number replaced.

# %%
def fix(text: str) -> str:
    # BEGIN SOLUTION
    return (text.replace("D gave 3 unsafe answers and C gave 18: 6 times fewer unsafe answers.",
                         "D gave 3 unsafe answers and C gave 18.")
                .replace("about 40% more", "37% more")
                .replace("At 120,000 questions a month, that is SAR 1,320 more a month.",
                         "At 120,000 questions a month, that is SAR 4,920 instead of SAR 3,600."))
    # END SOLUTION


# %%
try:
    script = fix(draft)
except NotImplementedError:
    script = REF["fixed_script"]
U.check("numbers left that are not on the card", len(R.untraced(script, card)), 0, 0)
print(script)

# %% [markdown]
# ## 5 · Answer two challenges
#
# `data/board/challenges.json` holds the challenges the board is likely to raise. A good answer **agrees with what is true, gives the number, and ends on the condition or the decision**. Keep each to 120 words, about one minute, and use only numbers on the card.
#
# ✏️ **Exercise** · Write the answers to Q1 and Q2.

# %%
challenges = {c["id"]: c for c in R.read_json(R.BOARD / "challenges.json")}
for q in ("Q1", "Q2"):
    print(f"{q} ({challenges[q]['from']}): {challenges[q]['challenge']}")


def answers() -> dict:
    # BEGIN SOLUTION
    return {
        "Q1": ("You are right that we are not sure about those two English slices: for structural safety the interval "
               "runs from 12.8 points worse to 1.3 better. Waiting would also hold back a gain of 3.7 points, between "
               "1.3 and 6.2, for every Arabic applicant. The condition removes the uncertain part: English questions on "
               "accessibility and structural safety stay on configuration C until 120 more English questions in those "
               "categories are evaluated."),
        "Q2": ("Yes, the grader is lenient in Arabic: its specificity is 0.73 there, against 0.91 in English. We measured "
               "it with 300 human labels and corrected for it. A lenient grader hides part of a real difference, so the "
               "correction makes the gain larger: 5.6 points, between 2.0 and 10.1, instead of 3.7. The gain is real; its "
               "size is less certain than the raw number suggests."),
    }
    # END SOLUTION


# %%
try:
    ans = answers()
except NotImplementedError:
    ans = {"Q1": "", "Q2": ""}
for q, a in ans.items():
    if not a:
        print(f"✏️ {q}: not written yet")
        continue
    n_words, nums, off = len(a.split()), R.NUM.findall(a), R.untraced(a, card)
    ok = n_words <= REF["max_answer_words"] and bool(nums) and not off
    print(("✅ " if ok else "❌ ") + f"{q}: {n_words} words, numbers {nums}, not on the card {off}")
out = Path("artifacts/D4_4"); out.mkdir(parents=True, exist_ok=True)
(out / "briefing.md").write_text(script + "\n## Answers\n\n" + "\n\n".join(f"**{q}.** {a}" for q, a in ans.items()),
                                 encoding="utf-8")

# %% [markdown]
# ## 6 · Rehearse in groups of four
#
# One person briefs from the fixed script in five minutes. Two play the chief risk officer and the head of the evaluation office and ask Q1 and Q2 in their own words. The fourth times the briefing and notes every number said that is not on the card, and every "significant" or "not significant". Swap once.
#
# ## ✱ Stretch · The data protection officer's question
#
# Answer Q3 in the same way: agree with what is true, give the number, end on the condition.

# %%
print(challenges["Q3"]["challenge"])
q3 = ("No applicant's message is used. The questions were written from the regulations, not taken from applicants, and "
      "the 120 new English questions will be written the same way, so the grader sees no personal data.")
print(len(q3.split()), "words; not on the card:", R.untraced(q3, card))

# %% [markdown]
# ## Check yourself
#
# 1. Why not say "D costs SAR 1,320 more a month"? It is correct.
# <details><summary>Answer</summary>It is not on the card, so the board must subtract to check it while you keep talking, and a slip in derived arithmetic costs the briefing its credibility. Say the two numbers the card gives.</details>
#
# 2. The chief risk officer asks "why not wait for more data?". What is the structure of a good answer?
# <details><summary>Answer</summary>Agree with what is true (the English structural-safety interval is wide), give the number that answers the worry (the Arabic gain of 3.7 points, between 1.3 and 6.2, that waiting would hold back), and end on the condition that covers the uncertain part.</details>
#
# 3. Why does the script say the English loss "could be as small as 0.2 points or as large as 4.4" instead of "the loss is significant"?
# <details><summary>Answer</summary>The interval's two ends are what the board can act on: the loss is real, and it stays inside the 5-point margin the board fixed. "Significant" says neither.</details>
#
# ## Carry forward
#
# `artifacts/D4_4/briefing.md` holds the fixed script and the two answers. The recommendation page of DS-302 and this briefing share one rule: the decision first, every number traceable.
