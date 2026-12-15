# KANO Model

Phase: Ideate

Use this when the question is what belongs in a release and why: "is this a must-have or a nice-to-have", "which features do users expect versus actually want", "rank these by the satisfaction they create", or a stakeholder asserting that a pet feature is non-negotiable before anyone has asked a user. It also fits a backlog ordered by volume of requests rather than by how satisfaction moves when a feature is present or absent.

Returns: a per-feature classification table — respondent counts per category, dominant category, segment split, effort basis, release call — plus the survey instrument behind it.

## Procedure

1. **Freeze the feature list before surveying.** Take candidates from discovery research, user stories, stakeholder input or a technical opportunity, each with an ID, a one-line description and a named source. If no list exists, ask for it rather than inventing plausible features. → done when the set is closed and nothing can be added mid-analysis.
2. **Split until each pair covers one feature.** A paired question classifies one thing only, so "offline mode with sync" or "dashboard and alerts" is two features with two satisfaction curves. → done when no candidate contains an "and", a mode toggle or a bundle of benefits.
3. **Write the pair, then fix the response set.** Presence: "How do you feel if this feature is present?" Absence: "How do you feel if it is not present?" Offer five options in the same order each time: "I like it", "It must be this way", "I am neutral", "I can tolerate it", "I dislike it". → done when the instrument shows two questions per feature and one verbatim response set throughout.
4. **Establish the evidence base before classifying.** Record how many people responded, which segment they represent, when, and how answers were collected. With no responses, deliver the instrument and stop. → done when the output states respondent count, segment and date, or states `no responses — instrument only`.
5. **Classify each respondent, then aggregate.** Cross-tabulate the presence answer against the absence answer through one evaluation table applied identically to everyone, and tally categories per feature rather than assigning one category by feel. → done when counts per category reconcile against the respondent total.
6. **Read the distribution, not the winner.** A feature split between attractive and indifferent is a segment story, so compare by role, tenure or plan where the numbers allow, and hold contradictory pairs and unmappable comments in an `unclassified` column. → done when each claimed segment difference has counts behind it and the unclassified count is stated.
7. **Cross the category with effort, then call the release.** Must-be items gate satisfaction, performance items scale it, attractive items only pay once the first two are met. Rank against an effort estimate supplied by engineering and record where it came from. → done when every feature carries a category, an effort basis and a call of MVP, next, later or cut.
8. **Date the classification and name its expiry.** A delight becomes an expectation as competitors ship it, so the table is only true for the date it was collected. → done when the output carries the collection date and the event that should trigger a re-run.

## Output

### Worked example · editorial simulation

**Field crew survey · 6 May 2026, eight responses.** Ask “How do you feel if job sheets work offline?” and “How do you feel if job sheets require a connection?” Use the response set in step 3.

Read presence down and absence across. A = attractive, O = performance, M = must-be, I = indifferent, R = reverse, Q = questionable. Keep Q and incomplete pairs unclassified. This coding follows [Sauerwein and colleagues, figure 6](https://faculty.kfupm.edu.sa/CEM/bushait/CEM_515-082/kano/kano-model2.pdf#page=6).

|Present / absent|Like|Must be|Neutral|Tolerate|Dislike|
|---|---|---|---|---|---|
|Like|Q|A|A|A|O|
|Must be|R|I|I|I|M|
|Neutral|R|I|I|I|M|
|Tolerate|R|I|I|I|M|
|Dislike|R|R|R|R|Q|

|Crew|M|O|A|I|R|Unclassified|
|---|---|---|---|---|---|---|
|Remote|3|1|0|0|0|0|
|Urban|0|1|1|1|0|1|

The urban like/like pair needs clarification. Remote responses lean toward must-be. Given Engineering’s two-sprint estimate on 7 May, scope offline sheets for a remote-crew MVP first. Reassess after the next crew rotation.

Check that the category counts sum to the number of responses in each segment. Explain what the counts support and cite a dated effort estimate for each release decision.

## Rules

- Classify only from responses. Absent data means the instrument is the deliverable, never a table of guessed categories.
- Apply one evaluation table, unchanged, to every respondent; a table adjusted mid-analysis is a new analysis.
- Must-be before attractive. Exciters cannot compensate for a missing expectation.
- Delight is not willingness to pay, demand or retention. Do not convert a category into a revenue claim without separate evidence.
- Every call is dated and revisable. A Kano table with no collection date is an opinion with a table around it.

## Failure modes

- **Category by intuition.** Team opinion dressed in Kano vocabulary. Fix: show respondent counts per category or downgrade the output to a hypothesis list.
- **Exciter-first roadmap.** Attractive features funded while the basic expectation is still broken. Fix: order must-be items first and state what is deferred to pay for them.
- **Single-label collapse.** A split distribution reported as one category, hiding the segment that disagrees. Fix: publish the counts and the split.
- **Delight as price signal.** Treating "attractive" as licence to charge more or cut support. Fix: attach willingness-to-pay evidence or drop the claim.
- **Late classification.** Running Kano after scope and resources are locked, so the result cannot change anything. Fix: date the analysis against the decision it was meant to inform.

## Switch or chain

- **Switch to:** [Impact Effort Matrix](impact-effort-matrix.md) when prioritising internal engineering changes without customer expectation data; [Opportunity Mapping](opportunity-mapping.md) when framing problems before proposing features.
- **Pairs with:** [Quantitative Survey](quantitative-survey.md), [Impact Effort Matrix](impact-effort-matrix.md), [UX Roadmap & Product Vision](vision-roadmap.md).

## Source

[AIforPro method article](https://aiforpro.ai/kano-model-prompts/) plus video notes: [five prioritisation methods compared](https://www.youtube.com/watch?v=gklsUyD6RPE) — it fixes the four plotted categories and the satisfaction-versus-functionality axis, and warns that Kano is one frame among several to adapt rather than a canonical answer.
