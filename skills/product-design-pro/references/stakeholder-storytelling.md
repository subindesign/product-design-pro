# Stakeholder Storytelling

Phase: Prototype

Use this when stakeholders describe competing versions of the same service problem and the room cannot agree until the internal story is on the table: "sales says one thing, support says another", "the exec has a different version of this", "why does legal keep blocking us", "help me put these findings in front of leadership", or when research has arrived as a deck of numbers that changed nobody's mind.

Returns: a set of dated, attributed incidents reconstructed as context, decision and consequence, each with its corroboration status, the conflicts between them, and how each compares against customer evidence.

## Procedure

1. **Name the decision these accounts must serve.** A narrative aimed at nothing persuades nobody; aimed at a named trade-off, scope cut or metric choice it becomes an argument with evidence behind it. → done when the brief names the decision, the person who holds it and what would change their mind.

2. **Collect incidents first-hand, one stakeholder at a time.** Ask for a recent specific episode — a launch, an escalation, a workaround, a near miss — not a view of the organisation, and interview separately so no account is shaped by a colleague in the room. → done when each account names a role, an event and a date, and none of them is a general opinion about culture.

3. **Reconstruct each incident in four fields.** Context, the decision taken, the consequence, and the tension still unresolved. Leave a field empty rather than filling it plausibly. → done when all four fields exist for each incident and nothing has been invented to complete the shape.

4. **Capture the operational mechanism behind the constraint.** The system, the queue, the incentive, the approval gate, the dependency — attributed to a named role, not to "process" or "culture", which explain nothing anyone can act on. → done when every constraint names a mechanism and the role that operates it.

5. **Mark corroboration on every account.** Confirmed by the narrator only, confirmed by a second role, or confirmed by a record — ticket, incident log, deployment, call transcript. → done when each incident carries its corroboration tag and the single-source ones are visible as such.

6. **Set the internal accounts against customer evidence and keep the conflict.** Where the two disagree, record both sources and what the gap implies; the disagreement is usually the finding rather than an inconvenience to reconcile. → done when every conflict is listed with both sides sourced and the implication stated.

7. **Frame each story for the decision, in the narrator's voice.** Situation, decision and consequence, one sentence each, with the number that anchors it where a number exists and the case that makes it land where none does — figures rarely move a room on their own, and a story cannot defend itself without them. → done when each story has all three sentences plus the evidence field behind it, and no recommendation appears without that field.

8. **Read it back to the narrator before it circulates.** Confirm the account, correct the emphasis, leave the facts alone, and log the correction with its date. → done when the narrator has confirmed or amended the account and the amendment is on the record.

## Output

### Worked example · editorial simulation

**Should the team change pickup reminders?** Operations review, 10 June 2026. Preserve separate accounts of incident 14.

|Account|Context → decision → consequence|Support|
|---|---|---|
|Store lead, 7 June, M1|Queue grew → staff paused reminders → lead attributes a missed pickup to silence|Pause confirmed by log L1, cause disputed|
|Customer, 8 June, ticket T1|Reminder arrived → customer travelled → counter had closed|Receipt timestamp matches L1 before the pause|
|Support lead, 9 June, M2|Reviewed T1 → offered another slot → customer accepted|Confirmed by reschedule record R1|

Investigate closing hours on the reminder before adding more messages. Compare advertised hours with the desk log for that date. A gap in reminder delivery remains possible for other customers.

Acceptable when every story is dated, attributed and corroboration-tagged. Reject any narrative that invents dialogue, motive or an emotional beat to make its point.

## Rules

- One incident per story; a story that covers everything persuades nobody.
- Every account is dated and attributed to a role, even when the role is anonymised.
- Never invent dialogue, motive or feeling; if the narrator did not say it, it does not appear in their voice.
- Mark single-source accounts as single-source — one executive's anecdote is not the customer population.
- Keep conflicting narratives in the output; smoothing them over hides the trade-off that still has to be decided.
- Stories carry context for a decision; they are not ammunition for a position already chosen.

## Failure modes

- **Quotes instead of stories.** A list of "the stakeholder said" fragments with no decision or consequence attached. Fix: reconstruct each as context, decision, consequence and tension.
- **Persuasion dressed as research.** The narrative is built to win an argument and leaves out the accounts that disagree. Fix: include the conflicts and state what each side is protecting.
- **Smoothing the conflict.** Two teams describe the same event differently and the report averages them. Fix: keep both, name whether the conflict is process, data or incentive, and put the trade-off to the decision holder.
- **Invented interiority.** The narrative supplies feelings and dialogue the stakeholder never expressed. Fix: quote what exists and describe the rest as observed behaviour.
- **One story generalised.** A single escalation becomes "customers are churning". Fix: label it one account and name the evidence needed to generalise.

## Switch or chain

- **Switch to:** [User Interview](user-interview.md) when you need customer evidence rather than internal accounts; [Stakeholder Meeting Facilitation](stakeholder-meeting-facilitation.md) when moving from competing stories to a binding decision.
- **Pairs with:** [Customer Journey Mapping](customer-journey-mapping.md), [Elevator Pitch](elevator-pitch.md), [Stakeholder Meeting Facilitation](stakeholder-meeting-facilitation.md).

## Source

[AIforPro method article](https://aiforpro.ai/stakeholder-storytelling-prompts/) plus video notes: [narrative strategy for internal stakeholders](https://www.youtube.com/watch?v=1P2oBLmpgtM) — the disbelief problem, why facts alone do not move a sceptical room, and the idea that a company without a story is a company without a strategy; [pairing numbers with one person](https://www.youtube.com/watch?v=88GQ6tXTYcg) — the number-then-experience-then-context framing that makes a figure land.
