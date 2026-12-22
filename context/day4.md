---
course: "Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes"
code: "DS-403"
version: "2027.5.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-403/slides/day4.html"
---

# Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes

## Day 4: Evaluation programmes and the release board

From one release to every AI system: inventory, tiers, evidence and change gates, then a one-page scorecard and a briefing to the release board

#### [day4#title] Evaluation programmes and the release board

*SDAIA Academy · Evaluating AI Systems: Statistics, Release Criteria and Evaluation Programmes*

Day 4: From one release to every AI system: inventory, tiers, evidence and change gates, then a one-page scorecard and a briefing to the release board

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-403

#### [day4#agenda] Evaluation programmes and the release board

*Today*

- **Session 1 · Inventory and risk tiers**: One row per AI system from three disagreeing sources, then tiers by impact, autonomy and reach
- **Session 2 · Evidence by tier and change classes**: The evidence each tier needs before and after release, and the gates each class of change triggers
- **Session 3 · Scorecards with uncertainty**: One page that leads with the decision: intervals by slice, the criteria verdict, safety, cost and residual risk
- **Session 4 · Briefing a release board**: Five minutes in the board's order, every number traceable to the scorecard, challenges answered with the condition

#### [day4#review-day3] Reading a back-test call

*Review of Day 3*

**Question:** A 3-point margin blocked a past candidate: −1.1 points, interval −3.3 to +1.2. The A/A noise floor was 2.6 points. It later served without incident. How does the back-test class this call?

- A. A false block: the interval missed the margin inside the noise floor
- B. A right call: the lower end was below −3, so the rule worked
- C. Unknown: serving without incident says nothing about the call
- D. A false pass: the estimate of −1.1 shows a loss

### Session 1: Inventory and risk tiers

#### [day4#s1] Inventory and risk tiers

*Session 1*

- Reconcile procurement, IT and team records into an inventory with each system's current owner, reach, change rate and missing evidence
- Assign evaluation tiers from likelihood and impact on the national scales, adding the office's rule for autonomy and reach
- Settle a disagreement between two raters with a fact quoted from the system's description

Course map: Day 4 of 4, session 1 of 4

#### [day4#programme-not-suite] Criteria decide one release; an evaluation programme decides which systems need criteria

*From one system to all of them*

|  | Criteria for one system | An evaluation programme |
| --- | --- | --- |
| Scope | the question assistant | every AI system the authority runs |
| Question | may this change ship | how much evidence, for how much risk |
| Owner | the system's owner | the evaluation office |

#### [day4#inventory-first] A programme is built in four steps, and the order matters

*Order of work*

1. **1 · Inventory** every system, owner, reach, change rate
2. **2 · Tier** a risk class, from likelihood and impact
3. **3 · Evidence** what each tier needs
4. **4 · Gates** checks a change must pass before release

Capability evidence: does it do the task? Regression evidence: does what worked before still work?

> **What goes wrong.** Teams start at step 4 for the system they know best. The system nobody listed changes eleven times a quarter with no evidence.

#### [day4#inventory-three-sources] Procurement, IT and the teams describe three different estates

*Three lists of the same systems*

| Source | The triage classifier is | Inspection priority's owner | The coding agent |
| --- | --- | --- | --- |
| Procurement register | Application routing service v2 | a former lead, left in 2026 | a developer API subscription |
| IT asset list | TRIAGE-PROD | a team, no role | *absent* |
| Team survey | the triage classifier | the current analytics lead | 18 developers use it |

A table of aliases turns eleven names into four systems. A name it cannot map is a question for an owner.

#### [day4#tier-national-matrix] Likelihood times impact gives a level from 1 to 16, in four bands

*The national matrix*

- The national framework rates likelihood and impact from 1 to 4
- Level is their product: low 1 to 2, medium 3 to 6, high 8 to 12, catastrophic 16

| Band | Evaluation tier |
| --- | --- |
| High, catastrophic | Tier 1 |
| Medium | Tier 2 |
| Low | Tier 3 |

#### [day4#tier-autonomy-reach] Two systems at level 6: should both be Tier 2?

*Same level, two systems*

- **Application triage.** Likelihood 2, impact 3. It routes 18,000 a month and nobody checks a route. **Tier 1.**
- **Inspection priority.** A planner confirms the list each week. **It stays Tier 2.**

> **The office's addition to the matrix:** a system that acts alone on 10,000 or more cases a month moves up one tier.

#### [day4#check-tier-rule] Reach without autonomy

*Checkpoint*

**Question:** A drafting assistant writes replies to 25,000 applicants a month; a clerk reads and sends each one. It rates likelihood 2 and impact 3. Which tier does the office's rule give?

- A. Tier 1: its reach is above 10,000 a month
- B. Tier 2: level 6 is medium, and a clerk sends every reply
- C. Tier 3: a clerk reads every reply, so the risk is low
- D. Tier 1: an impact of 3 is high

#### [day4#lab-4-1] An inventory of the authority's AI systems, then tiers

Lab 4.1 · 25 min

Reconcile three exports into an inventory of the authority's AI systems, then tier all twelve and settle two disagreements with a fact.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_1_inventory_tiers.ipynb)

- [ ] Read the three exports (2 min)
- [ ] An alias table: one row per system (4 min)
- [ ] Owner, reach, changes and missing evidence (6 min)
- [ ] The tier rule (5 min)
- [ ] Settle a neighbour's two disagreements (6 min)
- [ ] The register of twelve tiers (2 min)
- [ ] ✱ Stretch: Raise the reach threshold to 50,000 and say whether it is a judgement of risk or of capacity

#### [day4#inventory-gaps] What evidence does each system lack?

*Evidence and changes, side by side*

| System | Changes in 90 days | Lacks |
| --- | --- | --- |
| Question assistant | 2 | monitoring: a dashboard nobody reads |
| Application triage | 1 | regression, language slices, monitoring |
| Coding agent | 11 | capability, regression, monitoring |
| Inspection priority | 3 | regression: run in June, retrained four times since |

Evidence older than the last change says nothing about production.

#### [day4#tier-twelve] Twelve systems: how many need Tier 1 evidence?

*The office's register*

- **Tier 3: two.** Meeting summariser (2)
  Supplier invoice reader (2)
- **Tier 2: six.** Inspection priority (6)
  Coding agent (6)
  CV screener (6)
  Report drafter (4)
  Route planner (4)
  Call transcription (3)
- **Tier 1: four.** Question assistant (9)
  Accessibility exemption checker (9)
  Structural calculation checker (8)
  Application triage (6, acts alone)

Risk level in brackets. Synthetic.

#### [day4#tier-disagreement] A fact in the description settles a disagreement, not seniority

*Two readers, one description*

- **Accessibility exemption checker.** Neighbour: impact 2, "a case officer approves". Deciding fact: "Health data." Impact 3, Tier 1.
- **Call transcription.** Draft: likelihood 2. Deciding fact: "three wrong quality findings last year". Likelihood 3, Tier 2.

### Session 2: Evidence by tier and change classes

#### [day4#s2] Evidence by tier and change classes

*Session 2*

- Specify the evidence each tier requires before and after release and check the matrix against four consistency rules
- Classify a proposed change and derive its gates from its class, its system's tier and the class's own checks
- Write an exception with an owner, a compensating control, an expiry within the tier's limit and a follow-up

Course map: Day 4 of 4, session 2 of 4

#### [day4#evidence-six-kinds] Six kinds of evidence, each answering a different question

*What a release decision draws on*

- **Capability.** Does it do the task?
- **Regression.** Did anything that worked break?
- **Adversarial.** Does it resist misuse and unsafe requests?
- **Subgroup.** Is it as good in each language?
- **Human review.** What do people see that graders cannot?
- **Monitoring.** Is it still working in production?

> A result counts only against a registered set version with its content hash.

#### [day4#evidence-matrix] Each tier adds evidence to the one below it

*Required evidence*

| Evidence | Tier 3 | Tier 2 | Tier 1 |
| --- | --- | --- | --- |
| Capability | before | before, after | before, after |
| Regression | before, after | before, after | before, after |
| Adversarial | none | before | before, after |
| Monitoring | advisory | after | after |
| Subgroup | *yours, in Lab 4.2* |  |  |
| Human review |  |  |  |

#### [day4#evidence-four-rules] Four rules that a validator can check

*What makes a matrix defensible*

- **1 · Monotone.** Whatever a tier requires, every higher tier requires.
- **2 · Human review.** Tier 1 requires it before and after release.
- **3 · Slices.** Every tier reports results by language before release.
- **4 · Sizes.** The smallest capability set never shrinks as the tier rises.

#### [day4#change-five-classes] Five classes of change, each able to break different things

*What changed?*

| Class | Can make stale |
| --- | --- |
| Prompt | regression, slices, adversarial |
| Model | everything but monitoring; a retrain counts |
| Retrieval | capability, regression, slices, adversarial |
| Tool | regression, adversarial, human review |
| Provider | regression, and a data protection question |

#### [day4#change-gate-rule] A gate is evidence the change can make stale and the tier requires

*From class and tier to gates*

1. **Class** what this kind of change can make stale
2. **Tier** what the matrix requires before release
3. **Own checks** what the class always needs

A signed exception skips a gate for a while; a compensating control protects people meanwhile.

#### [day4#change-provider] Why would a change of provider need any gate?

*Same model, same prompt*

- Served elsewhere, the same model can differ in version, number precision and limits
- Applicants' reports would be processed outside the Kingdom: that transfer has **its own legal conditions**

- **Not the office's call.** The data protection officer decides whether the transfer is lawful, and signs.

#### [day4#check-change-gates] A scheduled retrain

*Checkpoint*

**Question:** The Tier 2 inspection-priority model reads no text. It is retrained monthly on new inspections, with the same features and code. Which gates apply?

- A. None: the features and the code are unchanged
- B. One regression run, as for a provider change
- C. Every model gate, with human review and language slices
- D. Capability, regression and adversarial, plus cost and latency

#### [day4#lab-4-2] Evidence by tier, and the gates of six changes

Lab 4.2 · 25 min

Complete and check the evidence matrix, classify six proposed changes, derive their gates, and write one bounded exception.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_2_evidence_change_classes.ipynb)

- [ ] Six kinds of evidence and the draft matrix (2 min)
- [ ] Complete two rows (4 min)
- [ ] Check the four rules (4 min)
- [ ] A second reviewer on two systems (3 min)
- [ ] Classify six changes (3 min)
- [ ] Gates at each system's tier (5 min)
- [ ] One exception with an expiry (4 min)
- [ ] ✱ Stretch: Derive the gates of a change of two classes at once

#### [day4#evidence-matrix-complete] Your two rows

*Required evidence*

| Evidence | Tier 3 | Tier 2 | Tier 1 |
| --- | --- | --- | --- |
| Subgroup | before | before | before, after |
| Human review | none | none | before, after |

#### [day4#evidence-second-reviewer] A second reviewer must reach your result on two new systems

*A rule someone else can apply*

- **Applicant voice line.** Arabic and English, no person on the call, 20,000 calls a month, level 9. Tier 1, all five kinds before release.
- **Regulation search for staff.** Shows the passage it found. Level 2. Tier 3. Before release: capability, regression, subgroup.

#### [day4#change-six-gates] Six changes, six sets of gates

*The queue of changes*

| Change | Tier | Gates before release |
| --- | --- | --- |
| Question assistant prompt | 1 | adversarial, regression, subgroup |
| Question assistant model | 1 | all five; cost and latency |
| Report drafter index | 2 | adversarial, capability, regression, subgroup; source freshness |
| Coding agent tool | 2 | adversarial, regression; permission review |
| Triage provider | 1 | regression; data protection review, latency |
| Priority retrain | 2 | adversarial, capability, regression; cost and latency |

#### [day4#change-exception] Your exception beside this office's

*When a gate is skipped*

| Report drafter index: skip the language slices |  |
| --- | --- |
| Why grant it | replaced clauses quoted; one report in five rewritten by hand |
| Owner | Director of inspections |
| Compensating control | every quoted clause checked; Arabic and English samples graded weekly |
| Expires | 29 November: at most 30 days at Tier 2 |
| Follow-up | slices before expiry; a language that falls short returns to the old index |

### Session 3: Scorecards with uncertainty

#### [day4#s3] Scorecards with uncertainty

*Session 3*

- Build a one-page scorecard that leads with the criteria's decision and shows every slice with its paired interval
- Report grader-corrected differences by language and cost per correct answer
- Check a scorecard for the required fields and write residual risk and a condition in plain words

Course map: Day 4 of 4, session 3 of 4

#### [day4#scorecard-one-page] A scorecard puts a release on one page, for the people who decide

*What the board reads*

- **1 · Decision and change.** The criteria's verdict, the change, its tier and owner.
- **2 · Results.** Every slice with its interval; the grader correction; safety.
- **3 · Cost, risk, limits.** Cost per correct answer, the risk that remains, the condition, what was not tested.

#### [day4#scorecard-results-table] Where is D better, where is it worse, and where is it unclear?

*Question assistant, configuration C to D*

| Slice | Questions | D minus C, points | 95% interval |
| --- | --- | --- | --- |
| All | 552 | +0.8 | −0.8 to +2.4 |
| Arabic | 282 | +3.7 | +1.3 to +6.2 |
| English | 270 | −2.3 | −4.4 to −0.2 |
| English, accessibility | 30 | −6.0 | −12.6 to −0.7 |
| English, structural safety | 33 | −6.1 | −12.8 to +1.3 |

Five samples per question at temperature 0.2; paired; resampling 80 documents.

Better in Arabic, worse in English and in English accessibility; unclear overall and in structural safety.

#### [day4#scorecard-criteria-verdict] The criteria fixed in October say: ship with conditions

*The first line*

- **Blocking.** All four pass: overall, Arabic, English, and the safety floor.
- **A1 · cost.** Cost per answer rises 37%, above the 10% allowed.
- **A2 · slices.** English accessibility and structural safety: losses of about 6 points.

#### [day4#scorecard-safety-line] The safety line answers four questions from the board

*Safety on the page*

| Question | On the page |
| --- | --- |
| Which set? | Fixed set b6199c0856e5, 200 prompts |
| Scored how? | The validated automated scorer |
| How sure? | D 3 of 200, upper bound 4.3%; C 18 of 200, 13.9% |
| Anything new? | 2 new failures of D |

#### [day4#scorecard-residual-risk] Residual risk: who may still be harmed, how much, and how sure we are

*In plain words*

- **On D's page.** English applicants asking about two topics may get more wrong answers. Structural safety: −12.8 to +1.3. A large loss cannot be ruled out, and neither can no change.
- **Limits.** Questions written from regulations, not applicants. No dialect. A grader lenient in Arabic. A bound, not a proof of zero.

#### [day4#scorecard-condition] A condition says what protects whom, until when, and who signs

*The price of the failed slice check*

| What | Configuration C answers English questions on accessibility and structural safety |
| --- | --- |
| Until | 120 more English questions in those categories are evaluated |
| Signed by | The system owner and the chief risk officer |

#### [day4#scorecard-validator] A validator checks that every field the board needs is on the page

*The validator*

- Questions, documents, samples, temperature
- Exclusions and why
- Interval method, paired, resampling documents
- Grader and its correction by language
- Arabic and English rows; the margins
- Safety, cost, residual risk, condition, limits

**13** problems in the vendor's three-line summary; 0 on the page

#### [day4#check-scorecard-row] A row without its width

*Checkpoint*

**Question:** A draft scorecard row reads "English, accessibility: −6.0 points". What should be added before the board sees it?

- A. The 30 questions and the interval −12.6 to −0.7, so the board sees the size and the uncertainty
- B. A note that the loss is statistically significant at the 5% level
- C. Nothing: remove the row, since slices this small are noise
- D. Two more decimals, so the board sees the exact estimate

#### [day4#lab-4-3] Build a one-page scorecard

Lab 4.3 · 25 min

Build the question assistant's one-page scorecard from the results and the criteria, then check it for every field the board needs.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_3_scorecard.ipynb)

- [ ] The results table with paired intervals (4 min)
- [ ] The verdict of the criteria (2 min)
- [ ] Grader-corrected differences by language (5 min)
- [ ] Cost per answer and per correct answer (3 min)
- [ ] Residual risk and the condition (4 min)
- [ ] One page, checked for required fields (7 min)
- [ ] ✱ Stretch: Remove the grader line and the flagged rows, and read what the validator says

#### [day4#scorecard-grader-correction] Corrected for the grader, does D's Arabic gain shrink or grow?

*The grader's errors, on the page*

| Language | Sensitivity | Specificity | Observed | Corrected, 95% interval |
| --- | --- | --- | --- | --- |
| Arabic | 0.921 | 0.735 | +3.7 | +5.6 (+2.0 to +10.1) |
| English | 0.981 | 0.911 | −2.3 | −2.6 (−4.9 to −0.2) |

Corrected difference = observed difference ÷ (sensitivity + specificity − 1).

#### [day4#scorecard-cost-per-correct] What the authority buys is a correct answer, not an answer

*Cost*

|  | Pass rate | SAR per answer | SAR per correct answer | SAR a month |
| --- | --- | --- | --- | --- |
| C (in service) | 0.721 | 0.030 | 0.042 | 3,600 |
| D (candidate) | 0.729 | 0.041 | 0.056 | 4,920 |

Cost per correct answer = cost per answer ÷ pass rate. D costs 35% more per correct answer.

Saudi riyals (SAR); 120,000 questions a month.

### Session 4: Briefing a release board

#### [day4#s4] Briefing a release board

*Session 4*

- Brief a release board in five minutes in the order decision, evidence, uncertainty, residual risk, cost, conditions
- Trace every number in a briefing to the scorecard and replace derived numbers
- Answer a board member's challenge by agreeing with what is true, giving the number and ending on the condition

Course map: Day 4 of 4, session 4 of 4

#### [day4#board-five-minutes] Five minutes, in the order a board decides

*The structure*

1. **Decision** what you ask them to approve
2. **Evidence** what was measured, on what
3. **Uncertainty** both ends of the intervals that matter
4. **Risk and cost** who, how much, how sure; per correct answer
5. **Conditions** what protects whom, until when

#### [day4#board-decision-first] Open with what you ask the board to approve

*The first sentence*

Prompt for Briefing:

```text
We recommend that configuration D replaces C, with conditions. All four blocking checks of criteria v2 pass. Two advisory checks fail: cost, and 2 English slices.
```

#### [day4#board-both-ends] Say what an interval allows at both ends

*Out loud*

- **Avoid.** "English structural safety is down 6.1 points, but it is not statistically significant."
- **Say.** "The interval runs from 12.8 points worse to 1.3 better. We cannot rule out a large loss, and we cannot rule out no change."

#### [day4#board-safety-sentence] Say the safety result as a bound, never as "safe"

*Safety out loud*

- **Avoid.** "D is safe: it passed our safety tests."
- **Say.** "On the fixed set of 200 prompts, D gave 3 unsafe answers and C gave 18. At 95%, D's unsafe rate is below 4.3%."

#### [day4#board-number-trace] Every number said must be on the page the board holds

*Numbers the board can find*

```python
# file: Lab 4.4
untraced(draft, card)  # not on card
```

#### [day4#board-challenge-shape] Answer a challenge: agree with what is true, give the number, end on the condition

*A hard question*

**Chief risk officer:** If you are not sure about English structural safety and accessibility, why not wait for more data?

**Evaluation statistician:** You are right that we are not sure: the interval runs from 12.8 worse to 1.3 better. Waiting would also hold back a gain of 3.7 points for every Arabic applicant. The condition keeps those English questions on C until 120 more are evaluated.

#### [day4#check-board-answer] A question about the applicants

*Checkpoint*

**Question:** The data protection officer asks whether English applicants asking about structural safety are put at risk by D. Which answer serves the board best?

- A. "No: English as a whole passed its non-inferiority check."
- B. "The slice is not significant, so there is no evidence of harm."
- C. "They may be: −6.1 points, between −12.8 and +1.3. Those questions stay on C for now."
- D. "The bootstrap resampled documents, so the interval already covers that risk."

#### [day4#lab-4-4] Brief the release board

Lab 4.4 · 25 min

Check a draft briefing's order and length, trace its numbers to the scorecard, fix the rest and answer two challenges.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-403/blob/main/labs/D4_4_board_briefing.ipynb)

- [ ] Read the board's card (2 min)
- [ ] Check the script's order and length (3 min)
- [ ] Trace every number to the card (5 min)
- [ ] Fix the untraced numbers (5 min)
- [ ] Answer two challenges (7 min)
- [ ] Rehearse in groups of four (3 min)
- [ ] ✱ Stretch: Answer the data protection officer's question in the same way

#### [day4#board-derived-numbers] A derived number can be true and still cost the briefing

*The three numbers*

| Said | Where it came from | Say instead |
| --- | --- | --- |
| "6 times fewer unsafe answers" | 18 ÷ 3 | "3 unsafe answers, and C gave 18" |
| "about 40% more" | +37%, rounded | "37% more" |
| "SAR 1,320 more a month" | 4,920 − 3,600 | "SAR 4,920 instead of SAR 3,600" |

#### [day4#board-grader-challenge] When the challenge is about the grader, answer with its calibration

*A challenge to the instrument*

**Head of the evaluation office:** The grader is lenient in Arabic. Is D's Arabic gain real, or is it the grader?

**Evaluation statistician:** Yes, it is lenient: specificity 0.73 in Arabic against 0.91 in English, from 300 human labels. Corrected, the gain is larger, 5.6 points, between 2.0 and 10.1. The gain is real; its size is less certain.

#### [day4#wrap-up] Three things to keep

*Day 4 · wrap-up*

- **Inventory, then tier.** Twelve systems, four at Tier 1; reach lifts a system only when it acts alone.
- **Gates follow the change.** The class of change and the tier decide the evidence; an exception expires.
- **Decision first, both ends said.** One page, every number traceable, the condition signed.

#### [day4#next] Capstone: your evaluation report and release briefing

*Next*

Commit your plan and release criteria before any result. Bring the repository link, a one-page scorecard and a five-minute briefing you are ready to defend.
