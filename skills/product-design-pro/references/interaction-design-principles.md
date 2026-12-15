# Interaction Design Principles

Phase: Prototype

Use this when a control, gesture or transition gives ambiguous feedback and someone cannot tell what happened: "did that save", "the swipe does nothing on desktop", "people double-click Pay", "the animation is confusing", "this toggle has no label", or a prototype review where the flow works but the response feels wrong. Also when a new component's behaviour goes to engineering and the states have never been written down.

Returns: a transition table per control — affordance cue, trigger, immediate feedback, settled outcome, failure state, reversal and alternative inputs — each row verified on a device or explicitly marked unverified.

## Procedure

1. **Name the control, the goal and the inputs.** State what the person is trying to achieve and how they can act: pointer, keyboard, touch, stylus, voice. Ask for the platform or breakpoint if the request does not say — the same control has different action possibilities on a phone and a laptop. → done when the control, the goal and every supported input method are listed.
2. **Specify the affordance before the behaviour.** Say what the appearance promises: a filled shape reads as pressable, an underline reads as a link, a caret reads as expandable. → done when each promise in the appearance matches a behaviour the control actually has.
3. **Write the four states with their timing.** Default, trigger, in-progress feedback, settled outcome. Feedback has to arrive while the person is still waiting, not after the work finishes. → done when a reader can say what they would see one second after pressing and what they would see when it completes.
4. **Write the failure state and the way out.** What appears when it fails, what caused it, what the person can do next. An error that says only that something went wrong is not a state. → done when the failure row names cause, message and recovery.
5. **Specify reversal, cancellation and repeat input.** Undo or cancel for anything destructive, and a defined answer for double-tap, double-submit and re-entry: ignored, queued or deduplicated. → done when every reversible action has a route back and every irreversible one has a guard.
6. **Cover the alternatives to the gesture.** Anything reachable by hover, long-press, swipe or drag needs a visible equivalent that works with a keyboard and an assistive technology. → done when no action is discoverable only by hover, animation or a hidden gesture.
7. **Use motion only to explain a transition.** Animation shows where an element came from or went; it does not decorate the wait. → done when each motion in the table has a stated purpose, and every one without a purpose is removed.
8. **Check the copy inside the control.** A button is a verb and an object; a label says what happens, not what the control is. → done when every visible label reads as an instruction and its accessible name matches.
9. **Verify on the real device or record that you did not.** Press it, watch the timing, listen to the screen reader, test the hit area at the smallest supported size. → done when each row carries a check result or an explicit `unverified` note.

## Output

### Worked example · editorial simulation

**Archive a conversation · desktop and touch.** A visible Archive button carries the conversation name in its accessible label. Activate with click, tap, Enter or Space. All transitions await device checks.

|Trigger|Immediate feedback|Settled result and focus|
|---|---|---|
|Activate|Keep row in place, show Archiving, lock repeat actions|On confirmation remove row, announce Archived and offer Undo. Move focus to next row or list heading.|
|Lock rejection|Stop progress|Keep row, explain lock, restore button focus|
|Timeout|Show Checking archive status|Query status before allowing another request|
|Undo|Show Restoring|After confirmation reinsert in original position and focus its control. Explain any rejection.|

Simulate a delayed lock and verify that neither Archived nor Undo appears. Check reading order and keyboard access to Undo without relying on a gesture.

Acceptable means a developer can build the control from the table without inventing a state, and a reviewer can press it and match what they see to a row.

## Rules

- During a pending change, show progress. Only announce success and offer reversal after confirmation. Restore context and explain recovery on rejection.

- Feedback arrives during the wait and describes what actually happened; a success state before the work is done misreports the system.
- Never make hover, colour, animation or a hidden swipe the only way to find or operate a control.
- Appearance must not promise a behaviour the control lacks; two controls styled alike with different consequences is a defect, not a style choice.
- A destructive or financial action is never assumed safe to repeat — require operation-level deduplication before shipping, even when the action also has confirmation.
- Standard formats win unless evidence says otherwise: play, pause, back, close and search teach themselves.
- Stop when the transition is specified and checked. Motion beyond explanation adds latency without telling the person anything.

## Failure modes

- **Affordance mismatch.** A plain label styled like a link, or a button that looks disabled but is not. Fix: match the cue to the behaviour, or change the behaviour.
- **Feedback after the fact.** Nothing for three seconds, then a success screen. Fix: acknowledge on press, then report the outcome.
- **Invisible gesture.** Swipe-only delete that no one discovers and no keyboard can reach. Fix: visible control plus the gesture as a shortcut.
- **Dead-end error.** "Something went wrong." Fix: cause, consequence, recovery, and keep what was entered.
- **Principles as checkboxes.** Each principle ticked once, with no record of degree. Fix: judge how much feedback, how discoverable, how reversible, and note the level you accepted.

## Switch or chain

- **Switch to:** [UI Specifications](ui-specifications.md) when turning interaction rules into a full developer contract; [Gestalt Principles](gestalt-principles.md) when the issue is static visual grouping rather than response and transitions.
- **Pairs with:** [Interface Craft](interface.md), [UI Specifications](ui-specifications.md), [Edge Case Mapping](edge-case-mapping.md), [Prototyping](prototyping.md).

## Source

[AIforPro method article](https://aiforpro.ai/interaction-design-principles-prompts/) plus video notes: [gestalt principles](https://www.youtube.com/watch?v=DwR0SZTBMTU) — supplies the perception basis for affordance and grouping, so a control's cue is designed rather than assumed; [the five dimensions of interaction design](https://www.youtube.com/watch?v=U7rS_2ch_Ps) — supplies words, visual representation, physical object, time and behaviour as the dimensions to specify, plus the six checks: action possibilities, appearance cues, correctable errors, feedback after action, element size and standard formats.
