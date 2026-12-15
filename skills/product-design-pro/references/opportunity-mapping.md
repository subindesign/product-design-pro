# Opportunity Mapping

Phase: Define

Use this when several needs compete for one outcome: "what should we actually build next", "we have twelve insights and no focus", "which of these problems is worth solving first", "the roadmap is a list of requests from sales", or a discovery readout where every finding sounds equally urgent. Also the right card when a feature has already been named and the real question is whether a problem exists behind it.

Returns: an opportunity tree — one outcome at the root, four to seven evidenced needs beneath it, each need branching into opportunities phrased without a feature, each opportunity branching into candidate responses and the assumption that would sink them, plus a ranked shortlist and a list of what is deferred.

## Procedure

1. **Anchor on a single outcome.** Take the outcome the map exists to serve and write it as something measurable: fewer failed appointments, more first sessions completed, fewer repeat contacts about the same issue. → done when the map has exactly one root and that root carries a measure.
2. **Cluster the evidence before drawing anything.** Use a synthesis that already exists; if the input is raw notes, cluster it first. Each need enters the map with source IDs and a count of participants. → done when every need traces to evidence, and unclustered research has been sent back for synthesis rather than pasted into the tree.
3. **Lay out three zones separately.** User needs (what people are trying to do and what obstructs them), business goals (the measure, its current value and its owner), and technical constraints (what the system cannot do, stated as a design variable rather than a red line). → done when each zone holds items of its own kind and no zone contains a solution.
4. **Balance the depth of the zones.** Thirty items in one zone beside five in another skews every later decision toward the over-filled zone. Bring items to comparable granularity, and where a zone is thin, look for missing input before accepting the imbalance. → done when the counts per zone are defensible and the thinnest zone has been checked against the sources.
5. **Write overlaps as opportunities, not features.** An opportunity joins a need, a business goal and a feasible constraint, and names the person and the obstruction: "how might we help freelancers see what they owe before the quarter ends" rather than "add a tax widget". → done when each opportunity cites the needs and the goal it joins, and none names an interface element.
6. **Branch each opportunity and name the riskiest assumption.** List two or three different responses to each opportunity — including the cheap ones, such as changing a message, and the option of doing nothing — and state the assumption that must hold for the preferred branch. → done when every opportunity has at least two branches and one assumption written in a single sentence.
7. **Rank on a rule chosen before ranking.** Pick the basis — impact, effort, strategic alignment, or a weighted combination — publish it, apply it to every opportunity, and show the inputs behind each score. → done when the order can be reproduced from the published rule, and the top three state what would change their rank.
8. **Record what you are not doing.** Deferred opportunities keep their evidence and gain a reopening condition: the metric, date or finding that would bring them back. → done when the deferred list names a condition per item, so the map does not have to be rebuilt from memory next quarter.

## Output

### Worked example · editorial simulation

**Outcome.** Raise unaided venue arrivals from 30/50 to 40/50 by September, owned by Visitor Services. Interview codes from eight visitors. Rank by number reporting the need × feasibility (2 available data, 1 dependency missing).

|Need and evidence|Opportunity|Responses and assumption|Rank|
|---|---|---|---|
|Locate entrance, I1–I5|Recognise the right door|Photo or landmark text, assumes signage is stable|1 · 5×2=10|
|Understand floor, I2/I3/I6|Choose the right level|Lobby directions or floor label, assumes directory current|2 · 3×2=6|
|Avoid closures, I1/I2/I7/I8|Reroute before arrival|Live alert or detour map, assumes timely closure feed|3 · 4×1=4|
|Ask for help, I8|Reach someone on site|Desk number or callback, assumes staffing|4 · 1×2=2|

Test entrance recognition first. Revisit closures when Facilities supplies same-day updates. Verify staffed hours before offering callbacks.

Acceptable means: a reader can walk from the root outcome to any branch and see the evidence at each hop, and the ranking can be recomputed rather than taken on trust.

Every branch traces to a need, and every deferred item to a condition that would reopen it.

## Rules

- One root outcome per map; a second outcome means a second map, however related it feels.
- A stakeholder request is an input, never evidence — it earns a place only through a need with sources behind it.
- Opportunities describe a person and an obstruction; a solution appearing in the wording means the framing has collapsed.
- Publish the ranking rule before scoring anything, and keep it for the whole set.
- Constraints are design variables: a constraint written as a red line stops the thinking it was meant to shape.
- A branch without a named assumption is a preference, and should be labelled as one.

## Failure modes

- **Solution smuggled in.** "How might we add a map view" — a feature with a question mark in front of it. Fix: rewrite as the obstruction the feature was meant to solve, then branch again.
- **Backlog relabelled.** Existing roadmap items hung from branches so the tree justifies decisions already taken. Fix: derive branches from needs first, then compare the result against the backlog and record the differences.
- **Skewed zones.** User needs fill the page while business goals and constraints are decorative. Fix: rebalance granularity and check the thin zone for missing input.
- **Ranking by enthusiasm.** A confident order with no rule behind it, which changes when the loudest person speaks. Fix: publish the rule and its inputs, and let the order be recomputed.
- **Map with no decision.** A handsome tree that ends the conversation rather than starting one. Fix: close with the top three, what would change their rank, and the deferred list with reopening conditions.

## Switch or chain

- **Switch to:** [Problem Statement](problem-statement.md) when framing a single known need; [Impact Effort Matrix](impact-effort-matrix.md) when sequencing already-scoped candidate solutions.
- **Pairs with:** [Jobs-to-be-Done (JTBD) Mapping](jobs-to-be-done.md), [User Interview](user-interview.md), [How Might We](how-might-we.md), [Impact Effort Matrix](impact-effort-matrix.md).

## Source

[AIforPro method article](https://aiforpro.ai/opportunity-mapping-prompts/).
