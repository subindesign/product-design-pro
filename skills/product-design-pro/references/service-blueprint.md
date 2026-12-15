# Service Blueprint

Phase: Empathise

Use this when a visible failure depends on work the person cannot see: "the confirmation email never arrives", "support can't see the order", "the refund takes nine days", "two teams each think the other owns this", or a launch where the operational cost of the promise is unknown. Open it when a journey map shows a break and nobody can say which system or role produced it.

Returns: a swimlane blueprint for one journey — user action, touchpoint, frontstage role, backstage process, system or dependency, wait, failure branch with its recovery owner — plus a gaps list of unknowns with the owner who must confirm each one.

## Procedure

1. **Fix the journey, its state and the decision it must inform.** One journey from trigger to resolution; say whether the map records what happens today or what should happen; name what the blueprint must settle — a dropped hand-off, an ownership gap, the operational cost of a redesign. Keep current and to-be in separate passes. → done when the header carries the journey, `current` or `to-be`, and one decision.
2. **Declare the evidence base on both sides.** Customer research and employee research, with at least two methods that put you in direct line with the people doing the work — interviews, observation, contextual inquiry, diary studies. A map built on assumption is labelled `hypothesis` and marks unconfirmed recovery roles as unassigned. A verification contact can investigate a gap without assuming operational ownership. → done when the header lists the methods used for customers and for employees, and the register.
3. **Lay the user row first, in time order.** One row per moment: the user action, the visible touchpoint and the channel (app, web, phone, email, in person). No backstage yet. → done when every action has a named touchpoint and channel, in sequence.
4. **Add the frontstage role.** Who the person deals with and what that role does or says. Where the response is entirely automated, record the system as the frontstage actor. → done when every touchpoint has a role or `automated`.
5. **Go backstage, one dependency per row.** Systems, databases, queues, approvals and third parties behind each touchpoint. Where nobody can name the process, write `unknown` and the owner who must confirm it — never a plausible guess. → done when each touchpoint has its backstage entry and every `unknown` names who will confirm it.
6. **Mark waits, hand-offs and failure branches.** Where time passes, where responsibility changes hands, where the process can break, and what the person sees when it does. Show the confirmed recovery owner and observed message. Use unknown for missing evidence. → done when every hand-off names both sides and every failure branch has an owner and message or explicit gaps awaiting verification.
7. **Layer metrics and emotion onto the structure.** Per row: the measurable (queue time, failure rate, cost per case) and what the person feels at that moment. Mark opportunities against effort and total service impact rather than surface pain. → done when each row carries a metric or `none tracked`, and opportunities are ordered by service impact.
8. **Publish one version with its gaps listed.** Date it, version it, and name an owner for each unresolved dependency, because the departments it spans will act on it. → done when the artefact has a version, a date and an owner against every open gap.

## Output

### Worked example · editorial simulation

**Current library hold · v1, 12 June 2026.** Decide who can resolve missing pickup codes. Evidence from borrower interview I2 and desk observation O3. System routing remains hypothetical.

|Action and wait|Frontstage|Backstage and dependency|Failure and recovery|
|---|---|---|---|
|Reserves book, immediate|Web shows hold number (I2)|Desk sees hold in catalogue (O3)|If number absent, desk checks catalogue under confirmed desk procedure O3|
|Waits two days|No pickup text (I2)|Dispatch job and SMS provider unknown|Borrower sees no code. Recovery owner unassigned.|

Desk lead will request the dispatch trace by 15 June. Confirm queue ownership with Operations before assigning responsibility. If dispatch succeeded, examine delivery receipts next.

Acceptable when no backstage cell is guessed, each failure shows confirmed recovery and visible feedback or an explicit gap, and each gap has a verification contact or a request to identify one.

## Rules

- One journey, one state, one version; today's failures and the future design never share rows.
- Backstage claims come from the people who run them; an unconfirmed dependency is `unknown`, not a guess.
- Every failure branch ends in what the person sees and who owns the recovery.
- Research both sides: customers for the experience, employees for the process, at least two employee-facing methods.
- Metrics and emotion are layered after the structure is right, never instead of it.
- The blueprint is dated and versioned because other departments will make decisions from it.

## Failure modes

- **Journey map with a new title.** Frontstage rows only, so the failure is still unexplained. Fix: one dependency per touchpoint, sourced from operations.
- **Inventing the backstage.** Plausible systems and owners filled in from inference. Fix: `unknown` plus the team that must confirm it.
- **Solution first.** A redesign proposed before the current state is mapped. Fix: finish the current pass, then run to-be separately.
- **Too coarse to act on.** "Payment processing" as one row. Fix: split until each row names a system, a wait and a plausible failure.
- **Map nobody owns.** A polished artefact with no version, no gaps list, no names. Fix: date it, version it, name an owner per open cell.

## Switch or chain

- **Switch to:** [Customer Journey Mapping](customer-journey-mapping.md) when only the customer-visible flow is needed; [Ecosystem Mapping (Experience Mapping)](ecosystem-mapping.md) when mapping exchanges across multiple external organisations.
- **Pairs with:** [Customer Journey Mapping](customer-journey-mapping.md), [Edge Case Mapping](edge-case-mapping.md), [5 Whys](5-whys.md).

## Source

[AIforPro method article](https://aiforpro.ai/service-blueprint-prompts/). Video notes: [choosing a mapping method](https://www.youtube.com/watch?v=2YpC3R1zNdA) — supplies the current-versus-to-be, research-versus-hypothesis and fidelity decisions, and the blueprint as the second half of a journey map; [five-step blueprinting](https://www.youtube.com/watch?v=z-BfM-fsBEY) — supplies the two-sided research requirement and the low-fidelity-then-layer order.
