# Storyboarding

Phase: Empathise

Use this when a concept only makes sense away from the screen: "show what this looks like in someone's day", "make the pitch concrete", "the trigger happens before the app opens", "what happens when they lose signal mid-form", or a stakeholder request to see the experience rather than the flow. Open it for a service or onboarding concept where context, interruption and recovery decide whether the idea works.

Returns: a scene strip for one path — a named actor and constraint, a specific trigger, one panel per beat each with action, visible feedback and caption, including the interruption and recovery, ending on what changed for the person.

## Procedure

1. **Fix the cast and the path.** One person with a role and the constraint that shapes the design (commuter on a platform with patchy signal, night-shift nurse between rounds), one user path. A second persona is a second strip, not another panel. → done when the header names one actor and one path, and no panel switches protagonist.
2. **Gather the evidence each panel stands on.** Interview excerpts, test recordings, support tickets, site metrics, a prior journey map. Where a panel explores a future concept rather than a recorded one, mark it `hypothesis`. → done when every panel carries a source tag: `observed`, `metric` or `hypothesis`.
3. **Choose the trigger, setting and constraint.** Place, device, what the person is holding, what interrupts them, and what they cannot do — no signal, one hand, in a queue. The trigger usually sits outside the product. → done when panel one states place, device and triggering event in a single line.
4. **Plan the beats before drawing.** List the beats as action → what they see → what they think or feel, one panel per beat, with at least one interruption or failure and the recovery that follows. Cut any beat that repeats the previous one. → done when the beat list covers trigger, attempt, obstacle, recovery and wider result with no adjacent duplicates.
5. **Draw at the lowest fidelity that carries the story.** Stick figures and boxes are enough; the caption carries what the drawing cannot. Effort goes into the sequence, not the artwork. → done when every panel exists and the fidelity is recorded as sketch, photo or UI frames.
6. **Write captions as action, context and feeling.** One or two lines per panel: what they do, what the screen or environment shows, how they feel. No invented dialogue, no statistics. → done when every caption has all three and every quoted line traces to a transcript.
7. **Add the visible feedback and the wider result.** Each panel states what the system did in response — confirmation, saved draft, silence — and the last panel says what changed in the person's day beyond the task. → done when each panel has a feedback line and the strip ends on a consequence rather than a button press.
8. **Label the register and list the assumptions.** Mark the strip `observed` or `future scenario`, and put every panel that rests on assumption into open questions with the observation that would settle it. → done when the header carries the register and every assumption panel is listed.

## Output

```md
**Cast:** commuter, one hand free, patchy signal · **Path:** reschedule an appointment · **Register:** observed
**Fidelity:** sketch · **Evidence:** interviews (4), test recordings (2)

| Panel | Scene (place, device, trigger) | Action | What they see | Caption (intent / feeling) | Source |
|---|---|---|---|---|---|
| 1 | Platform, phone in hand, train delayed | Opens the reschedule form | Spinner, then "saved for later" | "I'll finish this where there's signal" | observed, session 4 |
| 2 | … | | | | |

**Beats** — trigger → attempt → obstacle → recovery → wider result, one line each.
**Open questions** — panels resting on assumption, and the observation that would settle each.
```

Acceptable when one protagonist carries every panel, the obstacle and recovery are present, and each caption could not be swapped with another panel's without being wrong.

## Rules

- One protagonist, one path; a strip that splits into two stories is two strips.
- Every panel carries its source; a strip of assumptions is a `future scenario`, never a recorded journey.
- Keep the failure and recovery panels — a happy path proves nothing about the concept.
- Captions carry the meaning; illustration fidelity is not evidence of quality.
- Feelings are observed or marked assumed; never assign an emotion to a persona without a source.
- End on what the person got, not on what the interface did.

## Failure modes

- **Happy path only.** Everything works and nobody is interrupted. Fix: add the obstacle and recovery panel from the evidence, or relabel the strip as a concept.
- **Generic persona.** "Busy professional" with no constraint, so no design decision follows. Fix: name the setting and the constraint that changes the interface.
- **Beautifying.** Polished comic panels for a decision a caption could carry. Fix: sketch fidelity, spend the effort on sequence.
- **No follow-through.** A strip shown once and never used. Fix: attach each panel's implication to a design decision or a test question.
- **Invented emotion or dialogue.** A caption quoting a user who never said it. Fix: quote only from transcripts, otherwise describe.

## Switch or chain

- **Switch to:** [Wireframing](wireframing.md) when the design question is on-screen layout rather than off-screen context; [Customer Journey Mapping](customer-journey-mapping.md) for multi-session lifecycle mapping.
- **Pairs with:** [Customer Journey Mapping](customer-journey-mapping.md), [Sketching Concepts](sketching-concepts.md), [Prototyping](prototyping.md).

## Source

[AIforPro method article](https://aiforpro.ai/storyboarding-prompts/). Video notes: [storyboarding in six steps](https://www.youtube.com/watch?v=bNh54LNUtv8) — supplies the three components (scenario, sequential visuals, captions), the single-path rule and the plan-the-panels-before-drawing order.
