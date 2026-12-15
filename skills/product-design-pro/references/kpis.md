# Key Performance Indicators (KPIs)

Phase: Define

Use this when someone needs a number that will actually govern a decision: "how will we know the redesign worked", "what should we measure for onboarding", "make this objective measurable", "the dashboard has forty metrics and nobody opens it", or "just give me a KPI for engagement". Also the right card when a proposed metric would go up while the experience gets worse, and nobody has noticed yet.

Returns: a KPI set of three to five indicators, each with a definition (numerator, denominator, window), its source and event, a baseline with the period it came from, a dated target, a guardrail metric, an owner, and the decision its reading would trigger.

## Procedure

1. **Start at the user outcome, not the dashboard.** Write one sentence of the form "people can [job] without [obstruction]" from the job in scope. → done when the outcome names something a person does or perceives, not a revenue line or a page view.
2. **Place the request in the measurement stack.** Keep three layers distinct: the qualitative goal, the objective that makes it actionable, and the indicator tracked over time. Someone asking for "a KPI" for an aspiration usually needs an objective and its key result first. → done when every item in the set is labelled with its layer, so no indicator is doing an objective's job.
3. **Locate the moment where success would be visible.** Map the step, screen or event where the outcome either happens or fails, then derive candidate measures from those moments rather than from what the analytics tool happens to collect. → done when each candidate names the specific step or event it reads.
4. **Write the operational definition.** Numerator, denominator, who counts as eligible, the time window, the source system, the event or property name, and how late-arriving data is handled. → done when a second analyst could compute the same number from the definition alone and land on the same value.
5. **Attach a baseline and a dated target.** Record the baseline value and the period it came from; the target and the date it should be reached; and the comparison that turns the number into a trend rather than a snapshot. If no baseline exists, write `no baseline` and the date measurement should start. → done when every indicator has either a sourced baseline or an explicit gap, never a plausible-looking figure.
6. **Add the guardrail before publishing.** Name the counter-metric that would move the wrong way if this one were pursued badly — completed imports against corrupted ones, faster checkout against higher refunds. → done when each indicator is paired with a guardrail that could actually contradict it.
7. **Test data readiness and retire the rest.** For each candidate, check that the event exists, is instrumented, and has an owner. Mark it `trackable now`, `needs instrumentation` or `not measurable`, and drop generic measures that cannot move when the experience changes. → done when every surviving indicator is trackable now or has a named instrumentation task with an owner.
8. **Define the review trigger.** For each indicator, state the value and the point in time that would cause which decision: continue, iterate, revert, investigate. → done when each row names an action, so the metric cannot be reported without a consequence.

## Output

### Worked example · editorial simulation

**Outcome · first successful payroll export.** Production event ledger, one eligible employer per week. Baseline week ending 7 June 2026. Targets for week ending 5 July. Use the last completed week for each decision.

|Indicator and event|Baseline → target|Owner and decision|
|---|---|---|
|Valid exports / starters, export_valid|72/100 → ≥85%|Product investigates failed steps if below target|
|Unaided exports / starters, export_solo|60/100 → ≥75%|Support reviews handoffs if below target|
|Mismatched totals / valid exports, total_alert|0/72 → 0%|Finance pauses rollout on any mismatch|

The mismatch guardrail overrides both completion targets. Exclude repeat downloads from distinct employer counts. Retire raw button clicks because they cannot confirm valid payroll.

Acceptable means: every number can be reproduced from its definition, every target has a date and a baseline, and each row states the decision its reading would force.

If two analysts computing the same indicator would land on different numbers, the definition is unfinished.

## Rules

- An indicator names a user behaviour or perception and where the number comes from; anything else is a business metric wearing a UX label.
- A number without a baseline and a window is a snapshot, not an indicator.
- Never invent a baseline, a target or an industry benchmark — ask for the query, or record the gap.
- One accountable owner per indicator, and an owner who can act on it.
- Pair every indicator with a guardrail before it is published, not after it is gamed.
- If the data source does not exist, deliver a measurement plan — event, property, instrumenter, start date — rather than a fabricated value.

## Failure modes

- **Vanity substitution.** Downloads, page views and time on page offered as evidence of experience quality. Fix: replace with a completion or success measure tied to the outcome sentence.
- **Dashboard sprawl.** Thirty metrics with no decision attached to any of them. Fix: cap the set at three to five per outcome and give each a review trigger.
- **Undefined denominator.** "Conversion" whose denominator nobody agrees on, so the number moves when the definition changes. Fix: write numerator, denominator and eligibility before anyone reports a value.
- **Invented baseline.** A plausible current figure with no query behind it. Fix: `no baseline`, a measurement start date, and a note on what to compare against in the interim.
- **Target theatre.** A target set to be met rather than to inform a choice. Fix: state the decision each threshold triggers and who makes it.

## Switch or chain

- **Switch to:** [Objectives and Key Results (OKRs)](okrs.md) when aligning a team around a quarterly objective and key results; [Funnel & Conversion Metrics](funnel-conversion-metrics.md) when defining step-level conversion math.
- **Pairs with:** [Objectives and Key Results (OKRs)](okrs.md), [Product Goal Setting](product-goal-setting.md), [Adoption Metrics](adoption-metrics.md), [Data Analysis Report](data-analysis-report.md).

## Source

[AIforPro method article](https://aiforpro.ai/kpis-prompts/) plus video notes: [UX goals, OKRs and KPIs](https://www.youtube.com/watch?v=e6C_N1uwa58) — supplies the three-layer distinction between qualitative goal, actionable objective and monitored indicator, and the year-on-year comparison that turns a single number into a pulse check.
