# Edge Case Mapping

Phase: Prototype

Use this when a flow works on the happy path and nobody has said what happens when it does not: "what if the session expires mid-payment", "what happens with no connection", "we only tested the ideal record", "people are getting charged twice", "the empty state has no design", or a release review where permissions, partial data and interruptions are still unaccounted for.

Returns: an exception matrix over one flow — each row a condition crossed with a step, carrying the trigger, what the person sees, the system's actual state, the consequence and the chosen handling.

## Procedure

1. **Write the happy path as states.** Number the steps and record what the system holds and what the person sees at each: draft, pending, confirmed. If the happy path is not supplied, derive it from the screens and confirm it before going further. → done when every step has a state pair and the baseline is agreed before any exception is listed.
2. **Enumerate the three families of edge.** User-driven: misuse, fat-fingered input, unusual but valid data, another language, assistive technology. System-driven: timeout, partial failure, stale data, duplicate submission, data that breaks an assumption. Contextual: no connection, device constraints, interruption, expired session. → done when each family has at least three conditions specific to this flow, not generic labels.
3. **Cross conditions with the steps that carry consequence.** Not every combination: keep the ones where money, data loss, privacy, access or irreversibility is at stake. → done when every high-consequence step has rows and the skipped combinations are listed with a reason.
4. **Record what is seen against what is true.** For each row: trigger, visible state, actual system state, consequence. Where the system's truth is unknown, write `unknown` and make finding out the next action. → done when no row asserts a system state that has not been checked.
5. **Decide the handling and write the decision down.** Guardrail (prevent the condition), calm failure (accept it, state it, offer the way back), monitor (log and alert), or accept with a stated reason. Not every edge needs a fix; the ones you accept need a reason and an owner. → done when every row carries one of the four outcomes, and a deprioritised row says why.
6. **Check the authoritative state before any retry, and reconcile confirmed responses.** A timeout or a dropped connection does not prove failure: the request may have succeeded. Read the true status before allowing any resubmit — keeping submit disabled even if the user edits fields in the meantime. Equally, on a `200` response, compare the server's returned state against what the client predicted and surface any discrepancy instead of asserting the predicted state succeeded. → done when every unknown-outcome row has a status check before retry and confirmed responses are reconciled against predicted state.
7. **Make destructive and financial actions safe to repeat.** Assume the person presses twice and the network replays once: require operation-level deduplication across retries and network replays. Disable repeat taps and confirm consequences as additional interface safeguards. → done when every such action states how a repeat is prevented or made harmless.
8. **Design the recovery and the announcement.** The person must get back to their data and their position, and the degraded state must be announced in text rather than colour or icon alone. → done when each failure row has a recovery route and a message saying what happened and what to do.
9. **Separate odd behaviour from error.** Unusual use may be an unmet need rather than a mistake. Record the intent you infer and label it inferred. → done when every misuse row either has evidence of intent or is marked as an assumption to check.

## Output

### Worked example · editorial simulation

**Buy one ticket · signed-in checkout.** Decide whether the submit path can ship.

|Step and trigger|Visible state vs system truth|Consequence|Handling and check|
|---|---|---|---|
|Pay, receipt lost|Checking payment, outcome unknown|Second purchase|Persist operation ID and lock submission even after edits. Query the ledger before retry.|
|Network replays request|Tab closed, purchase already recorded|Duplicate charge|Service deduplicates by operation ID and returns the original receipt. Replay concurrently and assert one charge.|
|Confirmation differs|Requested seat C4, returned seat C6|Wrong seat shown|Show the confirmed seat and resolution route. Never silently repurchase.|

Payments owns the deduplication guarantee. Block launch until replay and delayed-confirmation checks pass. Accept a slower recovery while status is unknown.

Acceptable means every row names a condition someone could reproduce, the system's truth is either checked or marked unknown, and the handling is a decision rather than a wish.

## Rules

- Happy path first and in states; an exception list without a baseline cannot be judged.
- Every row has a trigger and an observable consequence — "edge case" on its own is not a finding.
- `unknown` is a legitimate system state and a better answer than a plausible guess.
- Silence is not evidence of failure; verify the authoritative state before retrying anything, and verify returned `200` payloads against predicted UI state.
- A repeated financial or destructive action is never assumed safe.
- Define rather than fix: the output is coverage and a decision per row, not a redesign of the flow.

## Failure modes

- **Happy-path tunnel.** Only the seeded demo record was ever designed. Fix: cross the condition families with the consequential steps and fill the matrix.
- **Unbounded enumeration.** Hundreds of theoretical combinations that nobody will read. Fix: keep the rows with consequence and list the skipped ones with a one-line reason.
- **Timeout read as failure.** The person is told it failed, retries, and pays twice. Fix: read the true state first; if it cannot be read, say the outcome is unknown.
- **Fixing everything.** Every edge becomes a feature and the release slips. Fix: guardrail, calm failure, monitor or accept, with the reason recorded.
- **Colour-only warning.** The degraded state is a red tint that vanishes in greyscale. Fix: announce it in text and offer the recovery action.

## Switch or chain

- **Switch to:** [UI Specifications](ui-specifications.md) when turning decided handling into per-control states, tokens and copy; [Agent Autonomy & Human-in-the-Loop](agent-autonomy-and-approval.md) when exceptions involve multi-step AI agent side effects.
- **Pairs with:** [UI Specifications](ui-specifications.md), [Interface Craft](interface.md), [QA Documentation](qa-documentation.md), [Developer Handoff Checklist](developer-handoff.md).

## Source

[AIforPro method article](https://aiforpro.ai/edge-case-mapping-prompts/) plus video notes: [edge cases](https://www.youtube.com/watch?v=eFbyaTdWxJI) — supplies the definition of an edge case as a situation outside the typical flow that the team assumed unlikely, the instruction to watch real users rather than predict them, and the case for designing future and current use cases to coexist so the experience stays coherent when something falls back.
