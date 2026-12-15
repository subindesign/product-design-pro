# Persona Development

Phase: Define

Use this when the request asks who the product is for: "turn these interviews into personas", "who are we actually designing for", "make three personas from this research", "the team keeps arguing about the core user", "which segment should v1 serve". It fits a Define-stage decision — prioritising one flow for one behaviour, reconciling competing assumptions about the target user, or checking whether a proposed design serves one segment or several.

Returns: two to five behaviour-based persona records with their evidence base, distinguishing behaviours, design implications and confidence labels, plus a coverage note on what the research cannot support.

## Procedure

1. **Fix the research base.** Inventory every input with its date and participant identifier — interviews, usability sessions, survey open text, diary entries, support threads — and state the sample. With no primary data, ask what exists; if none does, deliver proto-personas labelled as hypotheses with the questions that would test them. → done when every persona claim traces to a dated source, or the whole set is marked `provisional` with its open questions listed.
2. **Segment on behaviour, not demography.** Cluster on goal, frequency, expertise, constraints of time and authority, workarounds, and the point of abandonment. Keep demographics only where they change a decision — language, access needs, regulatory context. → done when each cluster is defined by at least two observed behaviours and none exists on age, gender or job title alone.
3. **Test that the split changes a decision.** For each adjacent pair, name the decision that would differ: the flow, default, copy or degree of control. If both would receive the same design, merge them and record the merge. → done when every surviving persona states how it is designed for differently from its nearest neighbour, or has been merged with the reason.
4. **Write every persona in the same fields.** Name, defining behaviours, goal, constraints, abandonment trigger, design implication, evidence, confidence. Quote only verbatim words with the participant identifier; never compose a quote, an age, a photo or a tool list the source does not contain. → done when every field is sourced or marked `unknown`, and each quote field holds a real quote or is empty.
5. **Keep the counterexamples.** Add the participant who behaved against the pattern and the evidence that would overturn the segment. → done when each persona names at least one disconfirming case, or states that none appears in the base.
6. **Label confidence at the header.** `validated` where several sessions across time agree, `thin` where one or two sources carry it, `provisional` where the pattern is internal assumption. Give the number of sources behind each label. → done when no persona's strength has to be inferred from prose.
7. **Convert to design consequences and a priority order.** Give each persona two or three implications tied to a named screen or flow, then rank personas against the stated product outcome with a reason. If the business outcome is missing, ask for it rather than inventing one. → done when every implication points at a flow and the ranking cites the outcome it serves.
8. **Reconcile the assumptions already in play.** List what each group believes about the core user, mark each `supported`, `contradicted` or `unaddressed`, and route contradictions to whoever owns the decision. → done when no conflicting assumption is left unlabelled and the contradictions appear in the output.

## Output

### Worked example · editorial simulation

**Decide how to open the inventory tool.** Six distinct warehouse staff observed in March and April 2026. Match repeat visits by participant ID.

|Behaviour group|Evidence and confidence|Design instruction|
|---|---|---|
|Daily pickers|P1–P3 scanned the next bin on both visits, six sessions, repeated pattern|Return to scan with the prior aisle visible|
|Cycle counters|P4–P5 checked totals before scanning in April only, two sessions, provisional|Offer a count summary before scanning and retest|

P6 switched behaviour by task. Prefer a reversible view switch over permanent assignment. Night staff are unsampled. If the same people switch routinely, design for tasks and retire the persona split.

Each row must read as a design instruction, and its confidence must be visible without reading the method. Demographics appear only where they change a decision; the outlier line is never empty by default.

## Rules

- One persona per observed behavioural cluster, never per demographic slice.
- Quote only what a participant said, attributed by identifier; an invented quote destroys the value of the whole set.
- A profile without a design implication is a description, not an output — cut it.
- Keep source and confidence attached wherever the persona travels; a persona separated from its evidence becomes a stereotype.
- Revise on new evidence and record which persona moved and why.

## Failure modes

- **Decorative biography.** Name, age, hobbies and a slogan, with no behaviour that changes a decision. Fix: strip every field that cannot alter a flow, default or control.
- **Composite blur.** Averaging several behaviours into one persona that predicts nothing. Fix: split until each designs differently, or accept that the segmentation is wrong.
- **Invented research.** Filling gaps with plausible detail. Fix: mark `unknown` or `provisional` and list the questions needed.
- **Demographic proxy.** Segmenting by role or age and calling it behaviour. Fix: re-cluster on observed actions, expertise and constraints.
- **Frozen library.** Personas written once and never revisited. Fix: attach a review trigger — new segment, contradictory session — and date every revision.

## Switch or chain

- **Switch to:** [Jobs-to-be-Done (JTBD) Mapping](jobs-to-be-done.md) when situational switching forces matter more than user archetypes; [Empathy Mapping](empathy-mapping.md) for compressing raw evidence around a single actor.
- **Pairs with:** [User Interview](user-interview.md), [Jobs-to-be-Done (JTBD) Mapping](jobs-to-be-done.md), [Customer Journey Mapping](customer-journey-mapping.md), [Problem Statement](problem-statement.md).

## Source

[AIforPro method article](https://aiforpro.ai/persona-development-prompts/) and the embedded NN/g talk, [user personas](https://www.youtube.com/watch?v=rv9yfrV-EAs) — it defines a persona as one representation per behavioural subgroup and supplies the two tests this card relies on: replacing differing team beliefs with a shared, agreed representation, and keeping insight in a form that survives moment-to-moment design decisions.
