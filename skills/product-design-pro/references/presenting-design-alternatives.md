# Presenting Design Alternatives

Phase: Prototype

Use this when a design decision has more than one defensible shape: "which option do we go with", "present the three directions to the exec on Thursday", "make the case for this design", "the stakeholder wants their favourite", "we need a recommendation, not another review", or a critique where the argument has collapsed into taste. Also the card for a deck that shows one design as the answer and hides the alternatives it beat.

Returns: a decision sheet — two or three alternatives run on the same scenario, compared criterion by criterion with the observation behind each cell, each option's trade-off and recovery path stated, one recommendation with the evidence that would reverse it, and a decision record.

## Procedure

1. **Recover the decision, the decider and the fixed constraints.** What is being chosen, by whom, by when, and what is not open — platform, scope, brand, build capacity, legal review. Ask when the decider or the date is missing instead of presenting to "stakeholders" in general. → done when the header names one decision, one decider, one date and the constraints that cannot move.
2. **Equalise the surface before comparing.** Same task, same content, same data, same starting state, same device, same fidelity. A richer prototype is not a better design, and an option given real content beats one left in lorem. → done when every alternative can be walked from an identical start state, and the fidelity of each is stated.
3. **Keep two or three mechanisms that genuinely differ.** Guided wizard versus tiered quick start versus scrollable walkthrough — different mechanisms, not different polish. Drop the fourth. → done when each option is stateable in one sentence naming its mechanism, and no two differ only in visual treatment.
4. **Walk each option as the same user.** Narrate the path step by step against the user's goal, including the failure each option is most likely to produce and how the person recovers from it. → done when every option has a walked path and a recovery path, walked in the same order.
5. **Score against criteria fixed before the review.** Take the criteria from the problem statement and the user evidence: first-task success, effort, error exposure, learnability, accessibility, build effort, operational risk. Record the score and the observation behind it. → done when each cell carries a score and the observation, quote or artefact that supports it; a score with no observation is deleted.
6. **State the trade-off each option buys.** What it optimises, what it costs, who pays: "fastest to ship, least interactive, weakest for people who arrive without a goal". → done when every option has one trade-off sentence naming the cost and who carries it.
7. **Read the deck for its own bias.** Check equal space per option, neutral verbs, no adjective doing the work of evidence, and no option illustrated at a worse breakpoint than its competitor. Rewrite known objections as questions about users so they can be answered with evidence rather than defended. → done when the deck gives each option comparable space and treatment, and every live objection is reframed as a user question with the evidence attached.
8. **Recommend, and name what would change your mind.** Tie the recommendation to the criteria it wins on, state the observation, threshold or constraint that would reverse it, and say what happens to the options not chosen. → done when the recommendation cites its winning criteria and the specific evidence that would overturn it.

## Output

```md
**Decision:** … · **Decider:** … · **By:** YYYY-MM-DD · **Fixed:** platform, scope, build capacity

| Criterion (source) | A guided wizard | B tiered quick start | C article walkthrough |
|---|---|---|---|
| First-task success (test, 6 users) | 6/6 | 5/6 | 3/6 |
| Build effort (eng estimate) | high | medium | low |
| Recovery after a failed step | back preserves input | back resets tier | scroll position lost |
| Accessible by keyboard (observed) | yes | yes | no — accordion skips |

**Path per option:** user · goal · beats · where it strains, including recovery.
**Trade-off:** A optimises … costs … · B … · C …
**Recommendation:** B — wins on … ; would change if …
**Objections as user questions:** "will users understand the free tier" → evidence needed
**Decision record:** chosen · date · decider · condition that reopens it
```

Acceptable when a decider can choose without a follow-up question, and the losing options are presented strongly enough that the recommendation means something.

## Rules

- Keep task, content, data, fidelity and start state equal. An unequal comparison is advocacy.
- Two or three alternatives. A fourth dilutes the decision; a deliberately weak option insults the room.
- Every score carries its observation, and no option wins on an adjective.
- Show how each option fails and how the user recovers, not only how the preferred one succeeds.
- The recommendation states, in advance, the evidence or constraint that would reverse it.
- Record the decision, its date and its reversal condition, so a later change has something to be measured against.

## Failure modes

- **Straw alternative.** A token option included so the favourite wins. Fix: every option needs a real advocate's reason to exist; drop the weakest rather than dressing it up.
- **Beauty contest.** Options judged by how the screenshots look. Fix: score per criterion from observations on the same task.
- **Unequal surface.** One option with real content and full flow, the others lorem and half the states. Fix: equalise content, data and fidelity before the review.
- **Feature comparison.** A list of what each option includes, never what a person goes through. Fix: narrate the path and its recovery for each.
- **Recommendation without a reversal condition.** Confidence with no way to be wrong. Fix: name the evidence, threshold or constraint that would change the choice.

## Switch or chain

- **Switch to:** [Design Rationale](design-rationale.md) after a choice is made and must be documented for posterity; [Sketching Concepts](sketching-concepts.md) when still generating rough candidate directions.
- **Pairs with:** [Sketching Concepts](sketching-concepts.md), [Design Rationale](design-rationale.md), [Decision Sheet](../assets/decision.md), [Stakeholder Meeting Facilitation](stakeholder-meeting-facilitation.md).

## Source

[AIforPro method article](https://aiforpro.ai/presenting-design-alternatives-prompts/).
