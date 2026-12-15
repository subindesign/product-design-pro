# User vs Business Impact Mapping

Phase: Define

Use this when a business gain and a user cost are being argued in the same breath: "the business wants a discount banner, research says trust is the problem", "how do we justify this work to the exec", "will this hurt the experience", "sales wants a shorter sign-up with fewer fields", or a prioritisation meeting where user benefit and revenue are traded without either side being measured. Also the right card when a request would lift a metric by adding steps, pressure or a hidden choice.

Returns: a two-sided impact map joined row by row into consequence statements — showing where user effort obstructs a goal or enables a gain — each with evidence on both sides, the burden and who bears it, an evidence grade, and the product levers that could address it.

## Procedure

1. **Declare the basis before mapping.** State whether the map describes the current state or an intended future one, and whether it rests on research or on assumptions awaiting validation. → done when the basis and the evidence source are written at the top, so a reader knows how much weight the map carries.
2. **Fix the decision the map serves.** Name the option, budget or sequence it will inform, with its owner and date. → done when one decision is named, and rows that could not change it are dropped.
3. **Build the user side from evidence only.** Cluster the needs, pains and workarounds that the research supports, each with a source ID, and count the participants behind each. → done when every user item carries a source and a participant count, and unsupported items are marked `assumed`.
4. **Build the business side with its measurement.** Write each goal as a metric with its current value and owner; where a goal has no metric, mark it as an assertion rather than dressing it in a number. → done when every business item has a measure, a current value and an owner, or is explicitly flagged as unquantified.
5. **Join the sides and state the consequence.** For each pairing, state whether the burden obstructs the business outcome or helps achieve it. Include the pairings where the business goal is served by adding burden, and name the burden — extra steps, forced choice, data capture, pressure to accept a default. → done when every row shows both a user cost and the direction of business impact, and no row has only one side.
6. **Grade the evidence, row by row.** Mark each row `measured`, `observed` or `assumed`. Do not let an assumed link sit in the same column as a measured one without the grade showing. → done when evidence grade is a field in the artefact rather than a footnote in someone's memory.
7. **Derive levers as mechanisms, not features.** For each problem, list the mechanisms that could change it — clearer messaging at the decision point, a redesigned step, a support route, a changed default — and keep several per problem. → done when each lever describes how it would work and none is a specification.
8. **State the trade-off and stop.** Write what users give up, what the business gains, and what would be measured to know whether the trade was acceptable; reject any option whose gain depends on a choice users cannot see. → done when each problem statement carries its trade-off and its check, and the map names who bears the cost.

## Output

### Worked example · editorial simulation

**Current tutoring signup, 6 June 2026.** Decide which questions to retain. Growth owns qualified enquiries and Operations owns completed requests.

|Burden and source|Business signal|Consequence and grade|Lever|
|---|---|---|---|
|Parents add a subject voluntarily, 20 seconds in W3|Qualified enquiries 12/20 with subject vs 5/20 without, CRM C3|Extra effort may enable better matching. Association only.|Keep optional, explain use|
|Parents retype postcode, three exits in 10 sessions S1–S10|Seven of ten completed, event log E3|Repeated entry may obstruct completion. Mechanism unverified.|Offer edit of existing value|

Accept the visible optional cost only while skipping stays easy. Reject a hidden required field. Compare completion and qualification jointly after removing re-entry to check selection effects.

Acceptable means: no row can be read as a business case with a quote attached, and no recommendation appears without the evidence field that supports it.

Read each consequence sentence aloud: if its two halves could be swapped with any other row, the link is generic and needs a sharper observation.

## Rules

- Every row carries a user source and a business metric; a row with one side is a wish, not a finding.
- Name who bears the burden and how many of them, because an average conceals the segment paying the cost.
- Grade evidence per row and never upgrade a grade in the summary.
- Record the basis — current versus to-be, research versus hypothesis — on the artefact itself.
- A gain that depends on a choice users cannot see is a defect, not a trade-off; record it and reject it.
- Keep the map to the decision in scope; a second decision gets a second map.

## Failure modes

- **Business case with a garnish.** Three quotes pasted beside a revenue target, with no link between them. Fix: each consequence sentence must name a specific experience and a specific metric.
- **Solution-first rows.** The lever column fills with named features before the problem is agreed. Fix: restate each lever as a mechanism and test whether more than one would address the same problem.
- **Averaged harm.** A net-positive claim that hides the segment absorbing the cost. Fix: name the segment, its share and what it loses.
- **Unquantified goal treated as fact.** "This will improve retention" with no measure behind it. Fix: mark it an assertion and name the measurement that would settle it.
- **Two decisions in one map.** Rows serving different choices produce a ranking nobody can use. Fix: split the map and grade each against its own decision.

## Switch or chain

- **Switch to:** [ROI Estimation](roi-estimation.md) when comparing purely economic returns across candidate features; [Opportunity Mapping](opportunity-mapping.md) when branching user needs under one business outcome.
- **Pairs with:** [UX Goals](ux-goals.md), [ROI Estimation](roi-estimation.md), [Decision Sheet](../assets/decision.md), [Design Rationale](design-rationale.md).

## Source

[AIforPro method article](https://aiforpro.ai/user-business-impact-mapping-prompts/) plus video notes: [choosing a mapping method](https://www.youtube.com/watch?v=2YpC3R1zNdA) — supplies the three decisions to settle before any map (current state versus to-be, research versus hypothesis, and fidelity) and the point that the artefact is only useful when it becomes the team's single point of truth.
