# Wireframing

Phase: Prototype

Use this when structure and order are still being decided and styling would be premature: "sketch the screens for this flow", "what goes where on this page", "lay out the booking steps", "how does this work at narrow width", "we need something to review before design starts". It also fits a conversation where a stakeholder keeps judging visual polish instead of the flow, and the team needs an artefact that is clearly not the finished design.

Returns: an annotated low-fidelity screen set — content in task order, one primary decision per screen, transitions and states written down, and the narrow and wide layouts side by side.

## Procedure

1. **Fix the jobs and the task order.** Two or three user tasks the flow must support, then the content each screen needs in the order a person needs it, not the order the organisation owns it. → done when each screen has a content list sequenced against one task, and any screen that serves no task is deleted.
2. **Write the content before the boxes.** Real labels, realistic strings at realistic length, real numbers and states. → done when no lorem or placeholder text survives and the longest realistic string is already in place.
3. **Mark one primary decision per screen.** The main action, the secondary options, and the way back or out. → done when each screen names a single primary action and a visible recovery path.
4. **Sketch at deliberately low fidelity.** Grey blocks, basic type, no colour, no brand, no final components. → done when nothing in the frame implies a visual style the team has not decided yet.
5. **Draw wide and narrow, then trace the transitions.** Show what moves, hides, stacks or repeats as columns collapse; keep decision-critical content (an order summary, a total, a chosen date) next to the action it qualifies. → done when each breakpoint states what changes and every transition names its trigger and destination.
6. **Annotate what a sketch cannot show.** Empty, loading and error states, input rules, validation, modal and drawer behaviour, and focus after each action. → done when a reader can follow the flow end to end from the annotations alone.
7. **Label the artefact with its stage and open questions.** Say it is exploration, name what has and has not been settled, and ask for the specific feedback wanted. → done when the header of the set carries stage, open questions and the feedback request.
8. **Walk it with engineering and product while it is still cheap.** Feasibility, missing states, data the layout assumes. → done when every objection is either fixed in the sketch or logged with an owner.

## Output

### Worked example · editorial simulation

**Reserve a lesson.** Start with available times, enter details and review. The action stays next to the selected time in either layout.

```text
Wide                                      Narrow
1 Choose time   [Tue 10] [Wed 14]         1 Choose time
                                          [Tue 10] [Wed 14]
2 Details              Lesson             2 Details
  Name  [Sam      ]    Tue 10:00            Name  [Sam     ]
  Email [sam@     ]    [Change]             Email [sam@    ]
  Enter a full email   [Review]             Enter a full email
                                            Tue 10:00 [Change]
                                            [Review]
3 Review   Tue 10:00   [Reserve]          3 Review
                                            Tue 10:00 [Reserve]
```

Selecting a time opens Details. Review with an invalid address focuses the inline error field and preserves the name. Change returns to times with details intact. If no slots remain offer other dates. After Reserve show pending until confirmed and reconcile a timeout before retry.

Acceptable when a reviewer can trace every path and state from the annotations without a walkthrough, and nothing in the drawings claims a visual decision.

## Rules

- Content before layout: real strings and real lengths, because placeholder text hides overflow and ambiguity.
- One primary decision per screen; anything competing with it is secondary or moved.
- Fidelity is capped on purpose — no colour, brand or final components while the structure is still moving.
- Every interaction the drawing cannot express is annotated, including the failure and empty cases.
- The set states its own stage wherever a stakeholder will see it, so a sketch is not read as the finished design.
- Wireframes support qualitative conversation and direction, not measurement; do not present one as evidence of task success.

## Failure modes

- **Styling too early.** Brand, colour and detail arrive before the structure is agreed, and feedback follows the polish. Fix: strip to grey and type, and hold visual design until the flow is stable.
- **Silent screens.** No annotation for the modal, the empty list or the failed submit. Fix: annotate every state before the review, not after the questions.
- **Sketch judged as design.** A stakeholder asks where the usual polish went and the conversation stalls. Fix: label stage and open questions on the artefact and in the message that carries it.
- **Lorem as content.** Placeholder text conceals a label that will not fit. Fix: write the longest realistic string into the frame.
- **Engineering after the fact.** Feasibility arrives once the layout is settled. Fix: walk the flow with engineering while changing it is still cheap.

## Switch or chain

- **Switch to:** [Sketching Concepts](sketching-concepts.md) when exploring multiple divergent directions first; [Prototyping](prototyping.md) when clickable interaction and failure transitions must be tested.
- **Pairs with:** [Information Architecture](information-architecture.md), [Task Analysis](task-analysis.md), [Prototyping](prototyping.md), [Interface Craft](interface.md).

## Source

[AIforPro method article](https://aiforpro.ai/wireframing-prompts/) plus video notes: [wireframes, prototypes and mock-ups](https://www.youtube.com/watch?v=GaVGu_8CdHY) — supplies the three-way distinction, the qualitative conversational use with users, the instruction to start at the highest level with words and shapes, and the framing that keeps a sketch from being judged as a finished design.
