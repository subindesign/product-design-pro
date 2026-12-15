# Crazy 8s

Phase: Ideate

Use this when one concept has taken hold and alternatives are being judged against it: "give me eight quick options", "I'm stuck on this flow", "sketch some alternatives fast", "everything we discuss ends up being the same design", "we need something before the detailed concept". It fits the point where a rough direction is needed cheaply, before anyone commits to a layout or a build.

Returns: eight numbered frames for one challenge, each a different mechanism with a one-line description, a contrast map over the pairs, and two frames worth developing with the reason they beat their pair.

## Procedure

1. **Pin the challenge to one task and one context.** State the task, the person, the entry point and what completion looks like. If the request names a feature, restate it as the task that feature is meant to serve. → done when the frame is one sentence and is reused unchanged for all eight frames.
2. **Fix the mechanics that cannot move.** Platform, access requirements, data available, regulated wording, and the one thing the flow must preserve. → done when the constraint list is closed and each frame can be checked against it.
3. **Generate eight frames in one uninterrupted pass.** Give each frame a different mechanism: who acts, when it happens, what the system infers, what is removed, what is deferred, what becomes conversational, what becomes ambient, what becomes social. Do not polish, do not evaluate, and do not skip a frame because the previous one was strong. → done when eight frames exist and none is a restyle of another.
4. **Apply the difference test to every pair.** Two frames are distinct only if a person would do something different, or the system would decide something different. Colour, spacing and wording alone do not count. → done when every pair passes, or the duplicate is replaced with a new mechanism.
5. **Record all eight in the same fields.** Title, mechanism, first action, what the system shows, what changes for the person, main risk. → done when all eight entries carry all six fields and the description can be understood without the sketch.
6. **Compare contrasts, not favourites.** Pair frames to maximise difference — self-serve against assisted, upfront against progressive, explicit against inferred — and write what each pair teaches about the problem. → done when every frame appears in at least one contrast and every contrast names a trade-off.
7. **Select two to develop, on evidence and fit.** Prefer fit to observed behaviour and constraints. When evidence is missing, pick two provisional contrasts and specify what observation would separate them. → done when two frames carry a reason, the frame they beat, and the first question a fuller sketch must answer.
8. **Keep the other six and what they ruled out.** Later rounds start from the contrasts rather than from nothing. → done when the output states what each discarded frame contributed and the condition that would bring it back.

## Output

### Worked example · editorial simulation

**Return a library book from a phone.** Eight frames show the first action and response. Assume access to a library account and no staff nearby.

|Pair|First frame|Contrasting frame|
|---|---|---|
|Identity|1 Scan cover → match title|2 Open loans → select title|
|Location|3 Choose branch → show chute|4 Scan chute → show accepted items|
|Timing|5 Reserve return → get window|6 Arrive now → view queue|
|Proof|7 Drop book → get receipt|8 Inspect account → see loan cleared|

In O3 the reader had a damaged barcode and in O5 a missing receipt caused a repeat visit. Develop 2 over 1 for damaged books and 8 over 7 for lasting proof. Can readers find the loan and distinguish processing from returned? Park 3–6 pending location evidence.

Acceptable when the eight frames read as eight different ways to run the same task, each can be pictured from its fields, and the two selected frames cite research or state the evidence needed to settle a provisional comparison.

## Rules

- Eight frames for one challenge; a second challenge gets its own set, never a mixed one.
- A frame is a mechanism, not a screen; if the only difference is visual, it is the same frame.
- No evaluation inside the generation pass — judgement starts only when all eight exist.
- Rough is correct: every frame stays at the level of a labelled sketch, not a specification.
- Two frames leave the pass and the other six stay on record with what they ruled out.

## Failure modes

- **Eight skins.** One interaction with eight layouts. Fix: apply the difference test and replace duplicates with a new mechanism.
- **Stopping short.** Generation fades after the first few frames. Fix: fill every frame before comparing anything.
- **Polish creep.** One frame gets detailed while the rest stay empty. Fix: equal depth for all eight, and no further development until selection.
- **Premature critique.** "That won't work" during generation. Fix: record the objection against the frame and continue; judge in the selection pass.
- **Frames without a task.** Abstract concepts nobody can act out. Fix: rewrite the challenge as a task with an entry point and a completion state.

## Switch or chain

- **Switch to:** [Sketching Concepts](sketching-concepts.md) when comparing 3–5 deeper, annotated interaction alternatives; [Wireframing](wireframing.md) once one structural direction is chosen.
- **Pairs with:** [How Might We](how-might-we.md), [Dot Voting](dot-voting.md), [Sketching Concepts](sketching-concepts.md).

## Source

[AIforPro method article](https://aiforpro.ai/crazy-8s-prompts/) and the embedded AJ&Smart talk, [Crazy Eights](https://www.youtube.com/watch?v=yz4g87XapQ0) — it supplies the forced cadence, the rule that you move on before a frame is finished, the aim of drawing one challenge eight different ways to break sketching block, and the instruction to get something into every frame rather than refine one.
