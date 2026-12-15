# Design Rationale

Phase: Prototype

Use this when a decision is being questioned or has to outlive the people who made it: "why did we do it this way", "write up the rationale", "justify this to the exec", "the new developer is asking what the constraint was", or a review where the same argument returns with no new evidence. It also fits the moment after a change has been tried and rejected, when the next review needs to know that it was tried.

Returns: one decision record per contested choice — problem, constraints, alternatives with their costs, evidence behind each claim, the sacrifice, the reopening condition and the audience it is written for.

## Procedure

1. **Title the decision, not the topic.** "We delayed permission prompts to step 2" is disagreeable and checkable; "onboarding permissions" is a subject heading. → done when the title is a sentence someone could argue against.
2. **Separate the decision from the preference.** A decision has a problem behind it; if the only support is that it looks better, record it as a preference and label it so. → done when each record either names the problem it resolves or carries the label `preference`.
3. **Record the constraints that were live at the time.** Time, platform review, legal, legacy code, brand, staffing — the part a later reader cannot reconstruct. → done when every constraint has a date and a source: ticket, document or person.
4. **List the credible alternatives, including the one that lost.** Two or three real options plus doing nothing, each with what it was good at and what it cost. → done when every alternative has a stated cost and none is a straw man built to lose.
5. **Attach evidence to each claim, not to the document.** Usability observation, analytics, support volume, interview quote — each with a date and, where relevant, how many people. → done when no claim stands unsourced and every interpretation is labelled as interpretation.
6. **Name the sacrifice.** Every choice gives something up. A record with no cost is advocacy, and the reader will price that in. → done when the record states what got worse, or which group is less well served, as a direct result.
7. **Name the condition that would reopen it.** The observation, measure or threshold that should overturn the decision, with the review point that would surface it. → done when the record carries a measurable trigger or states `no foreseeable trigger — treat as durable`.
8. **Write for the reader, and show what has been tried since.** Outcome and cost for an executive, behaviour and constraint for engineering, the exploration path for design; for a reopened decision, show the attempt made since the last review before re-arguing it. → done when the audience is named, the opening line speaks to it, and a re-entry shows the intervening attempt.

## Output

### Worked example · editorial simulation

**Decision D7 · camera access, product and engineering, 11 June.** Request permission when a user selects Scan. A manual path must remain available. Three of five participants in W7 backed out of a permission prompt before seeing its purpose.

|Option|Benefit|Cost|
|---|---|---|
|Prompt at launch|Ready on first scan|Interruption before intent|
|Prompt on Scan|Explains why access matters|Extra step at capture|
|Manual input only|No permission required|Long identifiers must be typed|

Accept a slower first scan. The link between timing and abandonment is a hypothesis. Compare unaided completion among first-time scanners with the launch-prompt cohort after two full weeks. Reopen if completion falls by five percentage points or more, or if denial prevents manual entry.

Acceptable when a reader who disagrees can name exactly what would change your mind, and find the evidence without asking you where it lives.

## Rules

- A decision has a problem and a cost. If it has neither, it is a preference and should be labelled one.
- Every claim carries a date and a source. Undated evidence cannot be re-checked and will be re-litigated.
- Alternatives must be ones a reasonable colleague would have chosen; a weak comparison discredits the strong option beside it.
- Name the sacrifice before someone else names it for you. The unstated cost is the one that gets argued in the review.
- State the reopening condition, or declare the decision durable. Silence invites the same meeting again.
- Keep the record with the artefact it explains — next to the screen, in the component notes, in the ticket — not in a separate deck that outlives its context.

## Failure modes

- **Taste as evidence.** Aesthetic preference presented as a user requirement. Fix: label it a preference or attach the observation that supports it.
- **Retro-fitted rationale.** A reason invented after the fact to defend something already shipped. Fix: mark the record `post-hoc` and name what would confirm or overturn it.
- **Explaining everything.** Equal weight given to a spacing tweak and a flow change. Fix: keep only decisions that alter usability, cost or an outcome.
- **Wrong audience.** The same essay for an executive and a developer, so neither acts on it. Fix: rewrite the opening for the named reader; keep the record underneath.
- **Reopening without new evidence.** A convincing argument reopens a settled decision, the change is attempted, and it fails. Fix: require the intervening attempt or new observation before the decision is reopened.

## Switch or chain

- **Switch to:** [Presenting Design Alternatives](presenting-design-alternatives.md) when the decision is not yet made and stakeholders must choose between options; [Stakeholder Meeting Facilitation](stakeholder-meeting-facilitation.md) when alignment is blocked across teams.
- **Pairs with:** [Decision Sheet](../assets/decision.md), [Presenting Design Alternatives](presenting-design-alternatives.md), [Version Control & Change Logs](version-control-change-logs.md).

## Source

[AIforPro method article](https://aiforpro.ai/design-rationale-prompts/) plus video notes: [writing design rationale](https://www.youtube.com/watch?v=B1rKtQpgo9k) — it supplies rationale at every decision point rather than in one section, annotations under the artefacts, the tie-back to the core problem or a research insight, and showing what was tried since the last review.
