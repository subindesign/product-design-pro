# Big Ideas

Phase: Ideate

Use this when every option on the table is the current flow with more features: "everything we generate is incremental", "we need something bolder", "what would this look like if we started again", "how would we 10x this", "the roadmap is all small stuff". It fits a direction decision where the real question is which assumption to break, not which feature to add.

Returns: a small set of extreme directions, each traced to the constraint it suspends, reduced to its smallest testable form, with the condition under which it would be worth pursuing.

## Procedure

1. **Frame the challenge as a question.** Name who, what behaviour and what outcome, and remove any feature noun from the frame. Rewrite a supplied frame that already contains the answer and keep the original visible. → done when the frame is one question, contains no solution, and cites the evidence that makes it worth asking.
2. **Inventory the constraints that fix the current design.** Write each assumption as a constraint with whatever evidence supports it: must be a screen, must be self-serve, must be immediate, must be free, must happen in-app, must use one account, must be the person's own decision. → done when every constraint is listed and marked `sourced` or `assumed`.
3. **Run one pass per suspended constraint.** Keep the others fixed. Against each, apply the same set of moves — eliminate the step, reverse the order, delegate to another actor, multiply the effect tenfold, invert the goal, remove the interface. Record the extreme even when it looks absurd. → done when every constraint has at least two extremes and no two passes have been blended.
4. **Name the mechanism, not the mood.** Each idea states who does what differently and why the outcome changes: "the bank sets the limit from the person's declared goal" rather than "AI-powered budgeting". → done when every idea reads as actor, action and changed effort or incentive.
5. **Cluster by the constraint suspended, and keep the outliers.** Ideas that appear under two or more constraints are the strongest signals; the single strangest idea stays visible instead of being averaged into a safer version. → done when every cluster names its suspended constraint and the outlier list is non-empty.
6. **Restore the constraints and test survival.** Return each extreme to the real world: which constraint kills it, which could be negotiated, what would have to be true for it to work. → done when every idea carries a verdict — survives, survives in reduced form, or dies with the constraint that kills it named.
7. **Reduce survivors to the smallest testable advantage.** State the value hypothesis, the one behaviour it predicts, and the cheapest probe: a manual rule, a concierge version, a copy change, one screen prototyped. → done when each survivor has a hypothesis, a predicted behaviour and a probe that does not require building the whole thing.
8. **Grade boldness against evidence, not novelty.** Compare survivors on expected effect on the stated outcome, distance from the current design and reversibility, and label any idea whose appeal rests mainly on being new. → done when every survivor has an evidence-backed effect estimate or marks it unknown with a measurement plan and the novelty-only ideas are marked as such.

## Output

### Worked example · editorial simulation

**Reduce waiting for publication approval.** All changes still need an accountable reviewer. In logs L3 the largest gap is before assignment, with no evidence yet about which change would help.

|Extreme mechanism|Suspended constraint|Restored version and test|Verdict|
|---|---|---|---|
|Publish on submission|Approval required|Cannot guarantee review|Reject|
|A reviewer follows every author|Limited staffing|Route one queue to a rotating reviewer for one afternoon|Probe first|
|Predict approval before writing|No labelled decisions|Replay old cases with a manual checklist|Park until reasons are recorded|

Compare time to assignment with a similar queue and check review quality. Effect size unknown. Stop the rotation if it shifts the delay to another queue.

Acceptable when every idea can be stated as a mechanism in one line, each has a verdict against the real constraint set, and the survivor's probe is cheap enough to run before any commitment to build.

## Rules

- Suspend one constraint per pass and hold the rest fixed; mixing them produces fantasy rather than direction.
- Generate before judging; no idea is cut in the pass that produced it.
- Novelty is not benefit: every survivor names the behaviour it changes and the evidence for the expected effect.
- Return every idea to the constraint set before recommending anything; an unconstrained idea is not a plan.
- Keep the strangest idea in the output even when it loses — it is the evidence that the space was actually explored.

## Failure modes

- **Incremental drift.** Every idea adds to the current flow. Fix: require each idea to remove, reverse or delegate something, and check the list for additions only.
- **Fantasy output.** Ideas ignore physics, law or the business model. Fix: restore constraints and record what kills each one.
- **Novelty as value.** "Wouldn't it be cool if…" with no changed behaviour. Fix: require a value hypothesis and a predicted behaviour.
- **Blending.** A wild idea softened into a feature list until nothing extreme remains. Fix: keep the extreme and its reduced form as separate rows.
- **Weak frame.** A vague challenge produces generic ideas. Fix: rewrite the frame and rerun the passes; do not compensate with more ideas.

## Switch or chain

- **Switch to:** [Brainstorming](brainstorming.md) when you need broad volume across incremental and bold options alike; [Crazy 8s](crazy-8s.md) when breaking fixation on one screen layout.
- **Pairs with:** [How Might We](how-might-we.md), [Sketching Concepts](sketching-concepts.md), [Impact Effort Matrix](impact-effort-matrix.md).

## Source

[AIforPro method article](https://aiforpro.ai/big-ideas-prompts/) — the article frames the challenge, sets the no-evaluation rule, supplies the constraint moves (tenfold impact, design the opposite, remove the screen) and the reduce-to-probe step.
