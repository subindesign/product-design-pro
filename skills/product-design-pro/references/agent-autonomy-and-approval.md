# Agent Autonomy & Human-in-the-Loop

Phase: Prototype

Use this when an AI system does not merely answer questions but takes multi-step actions, calls tools, edits records, sends messages or spends money on a user's behalf: "where should the agent ask for approval", "how do we design human-in-the-loop", "users are scared to let the agent run", "what if the agent fails halfway through five steps", "how should undo and stop work for an agent", or any agentic workflow whose autonomy boundary is still unstated.

Returns: an autonomy and control specification — action-by-action autonomy tier, approval preview contract, interrupt and rollback rules, visible execution log and partial-failure handoff.

## Procedure

1. **Inventory every tool call and side effect the agent can trigger.** Separate read-only lookups, reversible local edits, shared-state mutations and irreversible external actions (sending, charging, deleting, changing permissions). → done when every agent action is listed with its blast radius and reversibility.
2. **Assign one explicit autonomy tier per action.** Choose among: `suggest` (draft only), `confirm` (preview diff and require explicit approval), `act-with-undo` (execute and surface an immediate undo window), or `autonomous` (run silently within stated bounds). → done when every action has a named tier and a stated reason tied to consequence and reversibility.
3. **Design the approval preview before consequential execution.** Show the exact target object, every verifying identifier (recipient, IBAN/account, exact amount, diff or payload) in plain words, what cannot be undone, and an explicit non-default approval control — never hide parameters behind "Allow all", never ask a checkbox to attest to a detail missing from the preview, and never focus the irreversible button first. → done when a non-specialist can verify every consequential field directly inside the preview before approving.
4. **Make scope, context and tool activity visible.** Show which files, accounts or tools the agent is reading or calling, in plain task terms rather than raw JSON dumps, with an opt-in inspector for technical detail. → done when a user can see what the agent is doing right now and which sources it touched.
5. **Specify interrupt, pause and takeover controls.** The user must be able to stop a run mid-flight, see which steps already completed versus never ran, and take over manually without losing prior work. → done when every multi-step loop defines Stop behaviour, preserved state and manual handoff.
6. **Handle partial failure per item without silent retries.** If step 3 of 5 fails or times out, report steps 1–2 as completed (`done`/`sent`), step 3 as failed or `unknown` (locked per item for reconciliation before retry), and steps 4–5 as `not_started` — keeping unrelated `not_started` items actionable without replaying already-completed or `unknown` side effects. → done when the execution log distinguishes `done`, `unknown`, `failed` and `not_started` with per-item locks and a safe recovery action per state.
7. **Design rollback, auditability and permission boundaries.** Record who authorised each consequential action, how to undo or compensate it, and what happens if the user's own permissions are revoked mid-run. → done when every mutating tier has either a working undo path or a documented compensation workflow.

## Output

### Worked example · editorial simulation

**Publish a rota change · coordinator permissions only.** Show team name, shift, before and after, and affected recipients in the preview. Keep Cancel first.

|Action|Consequence and tier|Control and recovery|
|---|---|---|
|Read Team West|Read only, autonomous within scope|Show roster access in activity|
|Edit a private draft|Local, act with undo|Restore saved draft on Undo|
|Change shared shift and notify|Edit reversible, email irreversible, confirm|Preview “Tue 9 → Tue 11” and recipient list. Require “Update and email 3 people”.|

Persist authorisation, operation ID, actor, target, time and result. If a user stops after one send and a timeout, show sent, unknown and not started separately. Lock the first two against replay across reloads. Resolve the unknown from send records before any new attempt. Permission loss stops queued work and preserves the local draft.

Acceptable when an engineer can enforce every approval gate, interrupt state and idempotency boundary from the table without guessing which actions may run automatically.

## Rules

- Irreversible external actions (charges, deletions, sends, permission grants) require explicit human confirmation unless the user pre-authorised a bounded, revocable policy.
- Classify the entire chain of side effects. Use undo only when it reverses all consequences. If a shared edit also sends notifications, apply the external-action approval rule before editing.
- An approval dialog must show the exact object and consequence in plain language, not a generic "Continue?".
- Never silently retry a mutating tool call whose outcome is `unknown`; reconcile authoritative state first.
- Every autonomous loop must expose an always-reachable Stop control and a clean human takeover state.
- An agent never exceeds the invoking user's permissions, and mid-run revocation halts queued writes cleanly.

## Failure modes

- **Approval fatigue.** Asking confirmation on every harmless read until the user clicks "Approve" blindly on a destructive delete. Fix: reserve `confirm` for consequential or irreversible actions and run safe reads autonomously.
- **Silent partial replay.** Step 4 times out and the agent restarts from step 1, duplicating earlier writes. Fix: track per-step completion and reconcile `unknown` steps before retrying.
- **Opaque black box.** "Working…" spinner for 40 seconds while tools fire in the background. Fix: stream human-readable step progress with a live Stop control.
- **Over-privileged agent.** Agent executes actions the signed-in user could not perform manually. Fix: bind agent scope to actor permissions and surface blocked actions clearly.
- **Unrecoverable error.** Failure wipes the agent's intermediate drafts so the user starts from scratch. Fix: preserve completed outputs and hand over cleanly to manual editing.

## Switch or chain

- **Switch to:** [AI Trust & Uncertainty UI](ai-trust-and-uncertainty.md) when the challenge is calibrating confidence, citations and streaming for read-only AI outputs; [Service Blueprint](service-blueprint.md) when mapping human and backstage operational handoffs.
- **Pairs with:** [Edge Case Mapping](edge-case-mapping.md), [UI Specifications](ui-specifications.md), [Interface Craft](interface.md), [Accessibility QA](accessibility-qa.md).

## Source

[AIforPro method article](https://aiforpro.ai/agent-autonomy-and-approval-prompts/) plus [Google PAIR People + AI Guidebook](https://pair.withgoogle.com/guidebook/) and [NN/g AI UX Paradigm](https://www.nngroup.com/articles/ai-paradigm/) — supply automation versus augmentation trade-offs, human agency, controllable execution and error-recovery boundaries for AI-assisted workflows.
