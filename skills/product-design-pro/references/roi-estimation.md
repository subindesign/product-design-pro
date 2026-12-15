# ROI Estimation

Phase: Ideate

Use this when options compete for the same capacity and the argument has become about belief rather than arithmetic: "which of these should we do first", "make the business case for the redesign", "finance wants a number", "is this worth building at all". Open it when at least two options exist, a baseline can be named, and the decision will be defended to someone who does not share the design team's intuitions.

Returns: a per-option table where each option states the UX metric it moves and that metric's source, the KPI it converts into, the conversion arithmetic with every factor sourced, build and running cost, three scenarios, and a rank that names its weakest assumption.

## Procedure

1. **Fix the comparison set, baseline and horizon.** Same options, same period, same baseline, same units. A baseline is a measured current value with a source and a date, not a number remembered from a meeting. → done when the baseline line survives the question "where did that come from".

2. **Name the observable metric per option.** Task success or completion from analytics or quantitative testing, ease rating from a survey, contact volume from support, error rate from the logs. An option whose effect cannot be observed is a hypothesis: label it and estimate it as one. → done when every row names a metric, its source and its date.

3. **Choose the KPI the organisation already watches.** Cost, revenue, productivity, retention, donors — whatever appears in existing reporting. Never invent a metric for the case and then call it business language. → done when the KPI is one already reported somewhere, with that report named.

4. **Convert explicitly, like a unit conversion.** Baseline count, expected count after the change, the difference, multiplied by the unit value — every factor written out with its provenance. Show the arithmetic rather than a final percentage. → done when a reader can recompute the benefit from the displayed factors alone.

5. **Cost it fully.** Build effort, running cost (maintenance, support, content, licences) and the cost of delay or risk carried. An option with no running cost is usually one whose running cost was not looked for. → done when each cost line has a source or is marked as an assumption with a range.

6. **Run three cases and find the hinge.** Low, central and high on the uncertain inputs, then identify the single input that moves the ranking most. → done when the hinge input is named with its plausible range and the observation that would narrow it.

7. **Rank with the observation attached.** Order by net benefit against cost and write the evidence behind each position. A rank without an observation is deleted; a time saving that releases nothing is reported as time, not money. → done when every position carries its observation and every non-cash benefit says what would have to be true for it to become cash.

8. **Archive, do not delete.** Options that lose move to a dated hold list with the condition that would revive them. → done when the archive sits in the deliverable rather than in a message thread.

## Output

### Worked example · editorial simulation

**Choose one service redesign for a year.** On 6 June 2026, billing ledger L1 shows 1,000 billed contacts at $4 each with no minimum. Finance quote F2 from the same day covers all incremental costs. Both alternatives address the same calls. Avoided contacts are scenario assumptions.

|Option|Calls avoided low / central / high|Build + run|Net low / central / high|Central ROI|
|---|---|---|---|---|
|A Guided form|100 / 200 / 300|$300 + $100|$0 / $400 / $800|100%|
|B Inline help|75 / 150 / 225|$150 + $150|$0 / $300 / $600|100%|

Net = avoided contacts × $4 − total cost. ROI = net / total cost when cost is positive. A leads on central net. At 175 avoided calls A ties B’s central net. Verify billed contacts in a pilot before committing. Do not add A and B or monetise unchanged staff hours.

Acceptable when every number traces to a source or is labelled an assumption, the arithmetic can be recomputed from the table, and the top rank names the assumption most likely to be wrong.

## Rules

- Every factor carries a source and a date, or is labelled an assumption with a range. No invented baselines.
- One horizon, one baseline, one unit set across options.
- Time saved is not cash saved until capacity is released, overtime avoided or a cost removed; say which.
- Compare mutually exclusive options independently against the same baseline, including shared benefits in each estimate. Never add alternative totals. Deduplicate overlapping benefits within a bundle.
- Report estimates as estimates, with their provenance, to whoever will act on them.
- A rank without an observation does not exist.

## Failure modes

- **Aesthetic bias.** The most visually appealing option scores as the highest impact. Fix: tie impact to an observable metric, not to how visible the redesign is.
- **Estimating alone.** Effort and value numbers come from one function's intuition. Fix: record which role supplied each factor, and mark the ones nobody supplied.
- **Double counting.** The same time saving counted once as retention and again as support cost. Fix: assign each benefit once and name where it lands.
- **False precision.** One figure, no range, no provenance, so it cannot be defended. Fix: three cases, visible factors, a stated hinge.
- **No archive.** Losing options vanish and return next quarter as new ideas. Fix: dated hold list with revival conditions.

## Switch or chain

- **Switch to:** [Impact Effort Matrix](impact-effort-matrix.md) when rough relative ranking suffices without revenue/cost modelling; [User vs Business Impact Mapping](user-business-impact-mapping.md) when exposing hidden user costs of a business initiative.
- **Pairs with:** [Impact Effort Matrix](impact-effort-matrix.md), [User vs Business Impact Mapping](user-business-impact-mapping.md), [Key Performance Indicators (KPIs)](kpis.md).

## Source

[AIforPro method article](https://aiforpro.ai/roi-estimation-prompts/). Video note: [calculating ROI for UX](https://www.youtube.com/watch?v=TvBVTdb5kYU) supplies the four-step chain — collect the UX metric, choose a KPI the business watches, convert the metric into the KPI, report the result as an estimate with visible provenance — and the support-ticket reduction as the worked shape.
