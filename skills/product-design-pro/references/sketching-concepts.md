# Sketching Concepts

Phase: Ideate

Use this when a decision needs alternatives that can be seen rather than argued: "sketch three ways this could work", "show me two flows side by side", "I need something to react to before we build", "these options all look the same on paper". Open it when a discussion is circling on interaction structure — entry point, commitment model, order of information — and the cheapest way to end the circle is three rough drawings at the same fidelity.

Returns: three to five comparable low-fidelity concepts, each a screen sequence annotated with its first action, system response, escape route and added cost, plus a difference table and the one question each concept leaves open.

## Procedure

1. **Fix the frame before drawing.** One task, one content set, one device, one entry point, one starting state. If any is missing, take it from the research or ask; do not sketch two different tasks and call them options. → done when a single frame line sits above the concepts and every concept obeys it.

2. **Choose the fidelity and say why.** Pencil first: rough lines keep variation cheap and invite reaction to structure rather than to craft. Pixels are for when the audience must believe the thing is real — a stakeholder review, a usability session — and they cost revision speed. → done when the fidelity line names the level and the decision it serves.

3. **Differ in mechanism, not in surface.** Hold the entry point fixed unless the research question explicitly compares entry routes from a common prior state. Vary the commitment model (immediate action versus review before commit), or the order information arrives in. Three skins of one flow is one concept. Name the mental model each sketch serves. → done when no two concepts share the same interaction mechanism.

4. **Annotate four anchors per concept.** First action available; what the system returns; the escape or undo route; the cost the concept imposes in steps added, memory held or trust required. → done when all four anchors exist for every concept at equal depth.

5. **Hold the comparison fair.** Same content, same edge cases, same starting state. Where one concept needs a step the others do not, mark it as a difference rather than letting it hide. → done when the difference table accounts for every step only one concept has.

6. **Cluster after sketching, not during.** One pass per concept without consulting the previous one, then group: what recurs across concepts, what only one does, what surprised you. Park the surprising directions that do not belong in this comparison. → done when the recurrence list and the parking lot both exist.

7. **Select on what each sketch teaches.** Rank by the question answered, not by polish. Name which concept goes forward and which open question must be settled before anything is built. → done when every concept carries its open question or is marked as teaching nothing.

## Output

### Worked example · editorial simulation

**Mobile · same signed-in user, same two selected files, same folder view.** Paper sketches compare how to commit a move.

|Concept and model|First action → response → final state|Escape|Cost and question|
|---|---|---|---|
|A Direct move|Tap destination → files move → receipt|Undo within the receipt|Trust in reversal. Can users find Undo?|
|B Review|Tap destination → compare paths → confirm move|Cancel before commit|One extra step. Does review catch wrong folders?|
|C Staging tray|Add to tray → open destination → place files|Empty tray before placing|Remember pending files. Are staged files mistaken for copies?|

Every option identifies the same two files. Develop B first where a wrong destination has consequences. Compare wrong-folder completions with A before accepting the extra step.

Acceptable when the concepts share one frame, carry the same annotation depth, differ in mechanism, and one of them would survive a critical read by someone who knows the content.

## Rules

- Same task, content, device and starting state across concepts; a comparison built on different frames is void.
- Equal annotation depth. The roughest sketch gets the same four anchors as the tidiest.
- Keep the drawings rough. Detail invites critique of the drawing, which is a later and different artefact.
- Use the real content set or a labelled placeholder; never invent data that reads as real.
- Every concept carries the question it tests. A sketch that answers nothing is decoration.
- Do not rank on visual appeal. The criterion is what the sketch would teach if built.

## Failure modes

- **Fidelity inflation.** A polished mock-up arrives before the structure is settled and the discussion becomes about pixels. Fix: strip visual detail, keep the annotations, present again.
- **Cosmetic variants.** Three versions of one flow with different labels. Fix: vary commitment or information order within the agreed frame.
- **Missing escape route.** Concepts show the happy path only, so the failure cost is invisible. Fix: add the back-out or undo to every concept.
- **Unfalsifiable sketches.** No question attached, so any of them could win. Fix: write the open question first, then sketch against it.
- **Whole-product sketching.** Every screen of the journey at once, with no comparable unit. Fix: hold one task and one moment; the rest belongs to a later pass.

## Switch or chain

- **Switch to:** [Crazy 8s](crazy-8s.md) when breaking fixation with rapid timeboxed breadth; [Wireframing](wireframing.md) once one concept is chosen to lay out screen structure.
- **Pairs with:** [How Might We](how-might-we.md), [Presenting Design Alternatives](presenting-design-alternatives.md), [Wireframing](wireframing.md), [Prototyping](prototyping.md).

## Source

[AIforPro method article](https://aiforpro.ai/sketching-prompts/). Video note: [pencils versus pixels](https://www.youtube.com/watch?v=7fZNTIAozmk) supplies the fidelity trade-off — rough sketching for speed, divergence and erasable iteration, higher fidelity only when the audience must believe the artefact is real, and the warning that polish pulls the conversation towards craft.
