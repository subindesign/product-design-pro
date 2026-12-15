# Design Sprint Ideation

Phase: Ideate

Use this when a validated problem needs a concept that can be tested inside the sprint: "we are mid-sprint and still have no concept", "everything we sketch looks like the product we already have", "we need three options by tomorrow", "the team agrees on the problem but not on the direction". Open it after the problem statement and its evidence exist, and before prototyping starts, because the choice made here decides what the prototype will test.

Returns: three to four storyboarded concepts, each with the assumption it carries and the condition under which it fails, one selected to prototype, and the single learning question that prototype must answer — plus what the sprint will not learn.

## Procedure

1. **Fix the sprint question and the decider.** One sentence: what must be true by the end, and which role decides to build. Re-read the validated problem and the how-might-we notes before generating anything. → done when the question, the deciding role and the evidence behind them sit in one short block.

2. **Gather contrasts.** Three to five examples from other products, or from other industries solving the same mechanism, each with the mechanism worth borrowing and what borrowing it costs. Keep mechanisms, not surfaces. → done when every contrast names a mechanism and a cost rather than a screenshot.

3. **Break fixation on purpose.** Ladder up with "why does this exist" to widen the problem, and down with "what are the examples, and who else is in this situation" to make it concrete — the awkward cases usually surface on the way down. Then impose one hard constraint — no screens, voice only, one hand, offline — and see what survives. → done when the set includes at least one concept the current product's pattern could not have produced.

4. **Sketch one concept per pass, without reading the previous pass.** Independent passes before any combination; combining early collapses the set into one idea with variants. → done when no concept is a revision of another.

5. **Storyboard each concept as a sequence.** Panel by panel: what the person sees, what they do, what the system returns, what happens when it fails. → done when every concept has panels covering the decision moment and its failure.

6. **Critique against the sprint question, not taste.** For each: what it proves, what it assumes, what would have to be true for it to work, what it would fail on. → done when every concept has one assumption and one failure condition written against it.

7. **Select for learning, not for the best product idea.** A concept that cannot be built and tested inside the sprint loses even when it is the better long-term answer; archive it with the idea intact. → done when one feasible concept is selected or a blocker recorded. If all are blocked, narrow the slice without changing the question and recheck feasibility.

8. **Write the prototype brief.** The moment to build, the parts that are faked, the learning question, the signal that counts as passing, and what the prototype deliberately will not test. → done when the brief can be handed to whoever builds it without further explanation.

## Output

### Worked example · editorial simulation

**Can a novice predict when storage will run out?** Support logs L1 mention unexpected blocks. Product lead decides. Account access is unavailable. Borrow a fuel gauge’s quick comparison but check whether users need precise units.

|Concept|Four panels|Assumption and failure|
|---|---|---|
|A Meter|Start → add file → gauge fills → explain capacity|Fractions make sense. Fails if remaining space is confused with used.|
|B Preview|Choose file → see space after save → compare → cancel|Readers compare amounts. Fails if the preview looks committed.|
|C Coach|Start → ask assistant → read advice → act|Trust requires live history. Fails with stale data.|

Select B with synthetic file sizes and a clickable cancel state. Ask whether another specified file will fit, then verify the explanation. Archive A as less precise and C as blocked. This cannot measure actual upload reliability.

Acceptable when each concept states its assumption and failure condition, the selection or decision to defer states its reason, and the learning question could plausibly be answered wrongly.

## Rules

- One sprint question, one risky moment; the whole product is out of scope.
- Every concept traces to the validated problem and the how-might-we notes, never to a feature someone arrived with.
- Independent passes before combination — the same rule the method imposes on a room applies to a single agent.
- The prototype answers one learning question; everything else it might reveal is listed as not learnable.
- A concept that cannot be tested in the sprint is archived, not stretched to fit.
- Do not model the entire flow when one moment determines whether the idea works.

## Failure modes

- **Feature-first concepts.** Ideas arrive before the user lens, so the set is a feature list with screens attached. Fix: restate the pain point and its evidence at the top of every concept.
- **Fixation.** Every concept is the current product with one element moved. Fix: ladder up and down, then impose a constraint the existing pattern cannot satisfy.
- **Sketches with no judgement.** A wall of concepts and no selection. Fix: shortlist on learning value and record why each loser lost.
- **Polished fiction.** The concept is drawn to look finished and the critique becomes a design review. Fix: keep panels rough and annotate the assumption instead.
- **Testing the wrong thing.** The prototype proves the concept can be built, not that it works for the user. Fix: write the learning question before the brief.

## Switch or chain

- **Switch to:** [Sketching Concepts](sketching-concepts.md) for a lightweight solo exploration outside a sprint; [Prototyping](prototyping.md) once the concept is chosen and needs a testable slice.
- **Pairs with:** [Problem Statement](problem-statement.md), [Prototyping](prototyping.md), [Usability Testing](usability-testing.md).

## Source

[AIforPro method article](https://aiforpro.ai/design-sprint-ideation-prompts/). Video note: [ideating as a team of one](https://www.youtube.com/watch?v=xh87YChFkEo) supplies laddering up and down the problem, hard constraints as a way out of pattern-matching, and the case for structured passes that look at one problem from different angles.
