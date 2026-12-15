# Continuous Feedback Loop

Phase: Implement

Use this when a live product collects feedback that never turns into changes: "we get feedback but nothing happens to it", "users keep reporting the same thing", "how do we close the loop", "set up a feedback process for the live product", "the survey results are piling up and nobody reads them". Open it when a team can name its channels but not a single change those channels produced.

Returns: a running insight log in which every item carries a class, an owner, a release slot, a verification and the reply that closed it.

## Procedure

1. **Fix the loop's decision, cadence and owner.** One review per cycle, one person accountable for the queue. A loop without an owner becomes a folder. → done when the loop has a named cadence, an accountable owner and a standing slot in the team's cycle.

2. **Attach collection to task events, and write the never-ask list.** Log an event such as a failed export or abandoned flow. Delay any invitation until the person has finished recovery or reached a safe task boundary. In the same document, list the moments that must never carry a prompt: mid-error, mid-recovery, during a payment. → done when every trigger names an event and the never-ask list sits beside it.

3. **Log each item with source, version, task and quote.** Strip names and account identifiers at entry. Keep the build or release the reporter was on: an item without a version cannot be told apart from one already fixed. → done when every row has a source, a version and the task it interrupted.

4. **Triage every item into act now, persuade, or clarify — with the reason.** Act now: straightforward, resolvable immediately. Persuade: the request conflicts with the design or the evidence and needs a case built before it is answered. Clarify: unreadable or ambiguous, so ask once and then move it into one of the other two. → done when nothing is unclassified and nothing stays in clarify past the next cycle.

5. **Merge duplicates before counting.** A theme's weight is distinct people and distinct occasions, not raw report count; one person reporting the same thing five times is one person. → done when each theme shows reports and distinct people, with unknown where identity cannot be linked.

6. **Give each accepted item an owner, a release slot and a verification.** Verification names the signal that raised the item — the same event, the same question, the same task. → done when no item is accepted without a version it will land in and a way to confirm it landed.

7. **Verify in the signal, not in the ticket.** Re-read the raising signal after the release; a closed ticket is not evidence that the friction is gone. → done when the item carries the re-read result and the date it was read.

8. **Close the loop with the people who reported.** Say what changed, what was declined and why, in the channel the report came from. Declining is legitimate; silence is not. → done when the reply and decision are recorded or outreach is marked withheld because contact or consent is unavailable.

## Output

### Worked example · editorial simulation

**Export review · weekly on Monday, Support lead.** Log after the task ends. Never interrupt recovery or prompt during payment.

|Signal and class|Reach and ownership|Verification and closure|
|---|---|---|
|1 June, v3, support S2 “PDF is empty”, act|Two people, four reports. Export lead, v3.1|8 June, reran PDF jobs and reviewed equivalent tickets, no recurrence in 20 jobs. Consenting reporters told “PDFs now include all rows.”|
|8 June, v3.1, anonymous form F1 “Report missing”, clarify|Three reports, unique people unknown. Support lead, triage 15 June|Check export logs by format. No consent or contact route, reply withheld.|

Keep the anonymous issue open for classification without identifying reporters. Decline a permanent mid-error survey because it interrupts recovery. Revisit if a safe post-task trigger becomes available.

Acceptable when every row has a version, a distinct-person count or explicit unknown and a named verification; a log with themes but no owners is a newsletter.

## Rules

- Every item carries a version and a date. Without them, a report cannot be placed before or after a fix.
- When a stated preference and observed behaviour disagree, the behaviour governs the design decision and the statement is kept as the reason, not the requirement.
- Never prompt during a failure state or a recovery, and never contact a reporter without consent.
- Declining a request is allowed and must be recorded with the reason.
- A change is closed only when the signal that raised it has been re-read.
- Track only signals that can change a decision; a metric nobody acts on leaves the loop.

## Failure modes

- **Collection without a closing routine.** Reports accumulate and nobody synthesises them, so volume becomes noise. Fix: cap the queue and make the review the gate.
- **Feedback theatre.** A "thanks, noted" reply with no decision behind it. Fix: the reply must name the decision, the release — or the decline reason.
- **Fix by ticket closure.** Resolved tickets counted as resolved friction. Fix: verify in the signal that raised the item.
- **Prompting at the worst moment.** A survey thrown over an error state, interrupting recovery and poisoning the data. Fix: move the trigger to a task boundary.
- **Clarify as a graveyard.** Ambiguous items parked indefinitely. Fix: one follow-up question, then a class.

## Switch or chain

- **Switch to:** [Feedback Synthesis](feedback-synthesis.md) for a one-off synthesis of conflicting evidence; [Iteration Planning](iteration-planning.md) when choosing what enters the next delivery cycle.
- **Pairs with:** [Pain Point Analysis](pain-point-analysis.md), [Prioritised Fixes (UX Debt)](prioritised-fixes.md), [Iteration Planning](iteration-planning.md).

## Source

[AIforPro method article](https://aiforpro.ai/continuous-feedback-loop-prompts/). Video notes: [triaging feedback](https://www.youtube.com/watch?v=AS6-2YJ3PQg) — supplies the act / persuade / clarify classification and the rule that unclear items move up into another class; [observe rather than ask](https://www.youtube.com/watch?v=JgPppwsocRU) — supplies the precedence of observed behaviour over stated preference; [build, measure, learn](https://www.youtube.com/watch?v=fAkYdDRvpDE) — supplies vanity versus actionable signal and the requirement that a cycle produce validated learning rather than activity.
