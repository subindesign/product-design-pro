# Impact Effort Matrix

Phase: Ideate

Use this when several candidate changes compete for the same capacity: "what should we build first", "prioritise this backlog", "which of these are quick wins", "we can only do three of these this quarter", "why is this ranked above that". It fits sequencing a roadmap slice, defending a deferral, or resolving a disagreement about effort that keeps returning to the same two items.

Returns: a quadrant table of candidate changes with impact and effort ranges, the evidence behind each score, a confidence label and a sequenced next action — not a ranked list of favourites.

## Procedure

1. **Define both axes before scoring anything.** One outcome for impact, one unit and horizon for effort — person-days, a named team's capacity, a release window — and where each definition came from. If either is missing, ask; never let "user value" stand in for a defined outcome. → done when the header carries an outcome sentence, an effort unit and a time window.
2. **Close the candidate list.** Take items from a named source — findings, backlog, earlier ideation — and restate each as a change ("add an expiry reminder to saved drafts"), not a theme ("improve notifications"). → done when every row names one change and its source, and the list is frozen for scoring.
3. **Score effort as a range with its drivers.** Technical lift, design scope, dependencies, upkeep and risk; give low to high and name what pushes the top of the range. Unestimated work is `unknown`, never low. → done when every row has a range and the assumption behind it.
4. **Score impact against the defined outcome, with the observation attached.** Direction and expected size, plus what supports it: a finding, a metric, a ticket cluster, a test result. Without evidence the score is labelled `assumed` and ranks below an observed equal. → done when each impact cell holds a score and a one-line observation, and bare scores have been deleted.
5. **Score each axis from the discipline that owns it.** Impact from user evidence, effort from the people who would build it. Working alone, the agent labels each score with the role whose judgement it stands in for and flags every stand-in for confirmation. → done when no effort score rests on design opinion and no impact score rests on build convenience.
6. **Place everything first, argue second.** Plot all items from the scores, then list the disagreements: equal scores that are not equal, items nobody would defend, placements that contradict their own evidence. Revise only with the reason recorded. → done when the full matrix exists before any discussion, and every revision names what changed it.
7. **Separate obligations from candidates.** Items required by access, safety, law or an earlier promise sit in a constraints block above the matrix, outside scoring. → done when no obligation is silently deferred by a low impact score.
8. **Sequence each item, then stress the result.** Give quick wins a first action, major projects the assumption that must hold before they start, fill-ins a revisit trigger, deprioritised items the evidence that would revive them. Re-run the same items against a second outcome and mark those that stay in the favourable corner both times. → done when every item carries a next action and every stable item is marked `robust`.

## Output

### Worked example · editorial simulation

**Raise successful document submissions.** Treat a gain of at least five percentage points as high impact and at most two engineer-weeks as low effort. Estimates from planning P2 are scenarios.

|Change|Impact basis|Effort and confidence|Disposition|
|---|---|---|---|
|Inline size limit|5–7 points from rejection logs|1–2 weeks for copy and validation, medium|High / low, prototype first|
|Resumable transfer|6–10 points from disconnects|4–7 weeks for storage, low|High / high, investigate|
|Rename button|0–1 point from two label questions|One day, medium|Low / low, defer|
|Optional compression|2–8 points, file mix unknown|1–5 weeks, codec unclear, low|Unplaced, sample files first|

Required keyboard repairs precede scoring. Revisit compression if the measured range falls within one quadrant.

Every cell must be defensible from its own evidence line, ranges must admit what nobody has estimated, and the sequence must be readable without the scoring discussion.

## Rules

- Set the impact and effort boundaries before scoring. Leave ranges spanning a boundary and unknown estimates unplaced until the deciding assumption is checked.

- Axes are defined once, with units and horizon, before any item is scored.
- Every score carries its observation; a number without one is deleted, not averaged.
- Effort includes dependencies, upkeep and risk — build time alone understates cost.
- Obligations are constraints, never candidates; nothing required is traded against impact.
- The matrix sequences work and shows its reasoning; it does not announce a winner.

## Failure modes

- **Fuzzy axes.** Impact means something different in every row. Fix: write one definition and re-score the whole table.
- **Seniority weighting.** Sponsor-backed or familiar ideas float up. Fix: score without the requester attached and check the top five for origin.
- **Effort optimism.** Guesses with no owner behind them. Fix: ranges, named drivers, `unknown` where nobody has estimated.
- **Matrix as verdict.** Placements reported as decisions. Fix: attach the next action and the check that would move each item.
- **Constraint sacrificed.** An access or compliance fix is parked as low return. Fix: list obligations before scoring and keep them out of the quadrants.

## Switch or chain

- **Switch to:** [Prioritised Fixes (UX Debt)](prioritised-fixes.md) when ranking usability defects by severity and reach; [ROI Estimation](roi-estimation.md) when capacity decisions require explicit metric and cost arithmetic.
- **Pairs with:** [Opportunity Mapping](opportunity-mapping.md), [KANO Model](kano-model.md), [Iteration Planning](iteration-planning.md), [UX Roadmap & Product Vision](vision-roadmap.md).

## Source

[AIforPro method article](https://aiforpro.ai/impact-effort-matrix-prompts/) and the embedded NN/g talk, [prioritisation matrices](https://www.youtube.com/watch?v=ZneQHo9Xddk) — it supplies the two axes, the scale and the items, expertise-scoped scoring before placement, negotiation only after the plot exists, and repeating the matrix over several requirements to find what stays in the favourable corner.
