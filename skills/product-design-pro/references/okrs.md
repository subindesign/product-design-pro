# Objectives and Key Results (OKRs)

Phase: Define

Use this when a period needs a shared outcome: "set goals for the design team this quarter", "how do we know UX worked", "align everyone on what success means", "our metrics are all output — wireframes delivered, tests run", or quarterly planning where a list of projects stands in for a result. Open it when a roadmap needs one outcome with numbers attached, not a wish list.

Returns: one objective for the period with two to three key results, each carrying its definition, source, baseline, target, window and owner, plus the initiatives mapped to the result they serve and the review cadence.

## Procedure

1. **Fix the period and the single objective.** One objective for the period, a quarter being the usual window, phrased as a qualitative outcome someone would recognise — improving the purchase path to save people time and effort. A project, a reorganisation or a hire is not an objective; if the request names one, ask what outcome it is meant to produce. → done when there is one objective, a period, and no deliverable in its wording.
2. **Write key results as movements in behaviour.** Two to three of them, each a number that shifts only if the objective is met: repeat purchase, conversion, cart abandonment, task success, satisfaction. Reject milestones — work delivered, sessions run, features shipped — because they measure the team, not the outcome. → done when every key result is a number with a direction and none names a deliverable.
3. **Define each metric until two people would compute it the same way.** Formula, numerator and denominator, segment, channel, exclusions, and the system of record it comes from. → done when each definition resolves who counts, what counts and where the number comes from.
4. **Separate baseline from target.** Record the current value with its window and source; with no baseline, write `absent` and either instrument it first or mark the target provisional. → done when every key result carries a baseline with window and source, or `absent`, and proposed targets are labelled.
5. **Set the window and one owner per result.** An end date, a review cadence, and a named person who can change the work — not the team in general. → done when each key result has a date and one owner.
6. **List initiatives separately and map each to a result.** Design and research activity sits under how we think we will move it: one line per initiative with the key result it serves and the mechanism. An initiative serving no result is cut or reveals a missing objective. → done when every initiative names its key result and every key result has at least one plausible initiative.
7. **Set the review rule and keep it.** Objectives are set for the period and not rewritten mid-flight, because focus is the point; a key result is rewritten only when the metric itself is wrong, and the reason is recorded. The review asks whether the result moved, not whether the work was done. → done when the output names the cadence, the owner of the review and the retire-with-reason rule.
8. **Publish where the affected groups can read it.** Share the set with product, design, research and engineering, and name any dependency on another team's work. → done when the set is written in a place every named party can read, with dependencies listed.

## Output

### Worked example · editorial simulation

**Q3 2026 objective.** Help returning customers replenish supplies quickly without ordering the wrong pack. Baseline covers June orders. Compare September using the same returning-account rule.

|Key result|Baseline → target|Source and owner|Initiative|
|---|---|---|---|
|Median seconds from reorder start to confirmation among completed reorders|85 → 60|Order events, checkout lead|Carry forward valid quantities to reduce re-entry|
|Reorders corrected for pack error within seven days / all reorders|12/600 → ≤1%|Corrections ledger, operations lead|Show pack size at review|

Review weekly and close the correction window on 7 October. Investigate if faster completions coincide with more abandonment. Exclude new-customer acquisition from this objective.

Acceptable when every number has a definition and a baseline-or-absent mark, no initiative floats without a result, and the objective would still make sense to someone outside the team.

## Rules

- Objectives state an outcome; projects, tasks, reorgs and hires never qualify.
- Every key result is a number taken from a system of record, with its baseline and window.
- No baseline means `absent` and a provisional target, not a confident figure.
- Keep the set small — one objective with around three key results for the period — so effort is not split across competing goals.
- Set and stick; rewrite a key result only when the metric is wrong, and record why.
- Results belong to a named owner; shared ownership is no ownership.

## Failure modes

- **Task list in OKR dress.** "Ship the new onboarding" as an objective, "three user tests" as a result. Fix: restate as the behaviour change and the measure that would move.
- **Vanity numbers.** Registered users, page views or tickets closed rising while the outcome stays flat. Fix: replace with a completion, retention or satisfaction measure tied to the objective.
- **Invented baseline.** A target compared against a number nobody measured. Fix: mark `absent`, instrument, then set the target.
- **Too many at once.** Six objectives and twenty results, none resourced. Fix: one objective with around three results; park the rest as candidates.
- **Set and forget.** No review, results drift, the numbers stop mattering. Fix: a weekly check-in with the whole team and a decision at each one.

## Switch or chain

- **Switch to:** [Product Goal Setting](product-goal-setting.md) when setting one unifying product goal and supporting design goals first; [Key Performance Indicators (KPIs)](kpis.md) when defining ongoing health and guardrail indicators.
- **Pairs with:** [Product Goal Setting](product-goal-setting.md), [Key Performance Indicators (KPIs)](kpis.md), [UX Goals](ux-goals.md), [UX Roadmap & Product Vision](vision-roadmap.md).

## Source

[AIforPro method article](https://aiforpro.ai/okrs-success-metrics/). Video notes: [OKRs for UX](https://www.youtube.com/watch?v=NTTdhyOlkFg) — supplies the objective-is-not-a-task rule, the one-objective-three-results limit per quarter and the weekly check-in.
