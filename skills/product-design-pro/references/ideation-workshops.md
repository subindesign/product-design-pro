# Ideation Workshops

Phase: Ideate

Use this when the ask is for concepts rather than a single answer: "run an ideation session on this", "we need distinct directions, not five versions of one", "give me concepts before we prototype", "everything the team suggests is incremental", "what are the possible approaches to this problem". It fits the moment after research has produced a problem worth solving and before any prototype is committed.

Returns: a ranked shortlist of two to four named concept directions, each with its mechanism, the evidence it answers, a five-panel storyboard, its strongest objection and its cheapest falsifying experiment, plus the dropped list.

## Procedure

1. **Fix the frame and the evidence.** One "how might we" that names a behaviour and an audience and contains no feature noun; the findings that justify it; the constraints that cannot move. If the supplied frame already names a solution, rewrite it and show the original beside it. → done when the frame is question-shaped, cites at least two findings, and the constraint list is closed.
2. **Generate independently before reading anything back.** Run separate passes under different lenses — behaviour, value, interaction, system — and keep each pass intact. Duplicates stay, because repetition across independent passes is a signal rather than noise. → done when each lens has at least five entries and no entry has been judged.
3. **Cluster by mechanism, not by noun.** Group entries that achieve the outcome the same way — reminder, default, delegation, removal of the step — and name each cluster as a verb phrase. A single entry with no relatives remains its own cluster. → done when every entry sits in exactly one cluster and every cluster name describes how the outcome changes.
4. **Map the clusters against each other.** Place each cluster at the journey moment it acts on, and state which clusters conflict, combine, or move effort onto the person. This is the landscape pass: relationships and sequence, not a list. → done when each cluster has a stage and at least one stated relationship to another.
5. **Storyboard the strongest clusters into use.** For each shortlisted direction, write five panels: trigger, what the person sees, what they do, what changes, what could go wrong. Ground it in a scenario from the research, not an invented persona. → done when every shortlisted direction has five panels and a named research scenario.
6. **Force a ranking before writing any discussion text.** Rank storyboarded directions on evidence strength, expected effect on the stated outcome, effort and reversibility, with ties broken by a stated reason. Scores and observations stay in the same row. → done when every direction has a rank and the criterion that decided it.
7. **Challenge each survivor by shifting lens.** Take the position of the person with the least time, the least access and the most to lose, and write the objection each would raise. Objections that survive become design requirements, not footnotes. → done when each direction carries at least one objection that is answered or accepted as a constraint.
8. **Play back and convert to experiments.** Restate each surviving direction in one sentence someone who missed the work can repeat, pair it with the cheapest test that could falsify it, and record what was dropped and why. → done when the shortlist holds two to four directions, each with a named experiment, and the dropped list is documented.

## Output

### Worked example · editorial simulation

**How might we help interrupted applicants finish without repeating work?** Independent sketches and a second pass combining recovery mechanisms produced two directions. Rank observed unaided recovery first, then reversibility and effort. Compare the same six prior walkthroughs per concept.

|Rank and mechanism|Five beats|Evidence, objection and test|
|---|---|---|
|1 Checkpoint|Leave → see saved step → resume → fields return → check for wrong account|R1, 5/6 recovered. Medium effort, reversible. Shared devices risk exposure. Test a second account for leakage.|
|2 Return link|Leave → see link offer → request link → resume → handle late delivery|R2, 3/6 recovered. Low effort, revocable link. Delayed mail may strand users. Simulate late delivery.|

Drop a persistent public link because access would be uncontrolled. Replay both paths with the product owner. Reopen the ranking if checkpoint isolation fails.

Acceptable when the directions are materially different from one another, each can be explained without the cluster it came from, and the ranking can be reconstructed from the row. A shortlist where every direction shares a mechanism is one concept with variants.

## Rules

- Divergence and judgement stay in separate passes; no entry is scored in the pass that produced it.
- A cluster is a mechanism, not a theme word — "onboarding" and "AI" hide that the ideas are the same.
- Every direction carries its evidence and its strongest objection; with neither, it is a wish.
- Ranking criteria are written before directions are compared, and they do not change to suit a favourite.
- Stop when the shortlist is small enough to test and each remaining direction differs from the others in how it works.

## Failure modes

- **Early convergence.** The first plausible idea becomes the frame for everything after it. Fix: generate before evaluating and require at least two directions that contradict each other.
- **Noun clustering.** Groups named after features or buzzwords. Fix: rename by mechanism, re-sort, and collapse clusters that turn out to be one direction.
- **Facilitator capture.** The output reproduces the loudest participant's framing. Fix: generate independently and keep authorship out of ranking.
- **Ideas without a test.** The shortlist ends at description. Fix: attach a falsifiable experiment and drop what cannot be tested cheaply.
- **No follow-through.** A document that nobody acts on. Fix: name the decision the shortlist feeds and the date it is needed.

## Switch or chain

- **Switch to:** [Workshop Planning](workshop-planning.md) for non-ideation alignment or kickoff sessions; [Design Sprint Ideation](design-sprint-ideation.md) when a validated problem must reach a testable prototype inside one sprint.
- **Pairs with:** [How Might We](how-might-we.md), [Crazy 8s](crazy-8s.md), [Dot Voting](dot-voting.md), [Sketching Concepts](sketching-concepts.md).

## Source

[AIforPro method article](https://aiforpro.ai/ideation-workshops-prompts/) and the embedded NN/g talk, [seven foundational workshop activities](https://www.youtube.com/watch?v=yJwzRJvDIkM) — it supplies the pass order used here: individual generation, affinity clustering, landscape mapping, storyboarding, forced ranking, role shifting and playback, with forced ranking named as the basis of every later prioritisation exercise.
