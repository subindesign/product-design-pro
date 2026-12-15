# Prioritised Fixes (UX Debt)

Phase: Test

Use this when a pile of issues needs an order someone can defend: "what do we fix first", "the backlog has forty UX issues", "we ship Friday — what has to be in", "this debt never gets paid". Also when an order is being settled by seniority or by whoever complained loudest, and when a known issue has been deferred so long that the team has stopped counting it.

Returns: an ordered fix register where every position is reconstructable from the row's evidence, severity, reach, effort and retest criterion — plus the dated debt record that keeps deferred items visible.

## Procedure

1. **Fix the cycle and the real constraint.** What ships and when, and how much capacity exists for repair rather than new work; an order without a constraint is a wish list. → done when the register names the cycle and the capacity it assumes.
2. **Consolidate to one row per underlying issue.** Merge duplicates that share a cause, keep separate failures separate, and carry the merged count rather than repeating the description. → done when no two rows describe the same cause at the same step.
3. **State each issue twice: in the user's words and as the observed failure.** "I don't know what will arrive when" alongside the task, step and outcome that produced it. → done when every row has a quote or observation and a named task.
4. **Rate severity from the user's side, not the team's.** Blocked, slowed, inconvenienced — and whether the failure is recoverable. → done when each row carries a band and the observation that justifies it.
5. **Record reach with its denominator, and keep the one-off critical case.** How many participants or users hit it, out of how many, in which segment; a single irreversible failure is not outranked by a frequent annoyance. → done when every count carries its denominator and single critical failures are flagged rather than dropped.
6. **Estimate effort with the people who will do the work, and mark the confidence.** → done when each row has an estimate, its source and a note on how firm it is.
7. **Order from the fields, not from a composite score.** Blockers first, then severity and reach against effort, with the trade-off written beside each position so a reader can see why one row sits above another. → done when the order can be rebuilt from the row fields and no row is ranked by an unexplained index.
8. **Write the closure condition.** The observation, on which task, that would show the fix worked. → done when each row has a retest criterion that could actually fail.
9. **Keep the debt visible.** Register where the team already works, an owner and status per row, and capacity reserved each cycle — the transcript's working floor is one or two debt items per sprint, more when there is room. → done when the register is dated, owned and reviewed on a stated cadence.

## Output

### Worked example · editorial simulation

**Debt register · 9 June 2026.** One opening this cycle. Order irreversible harm before reach, then effort. Engineering estimates E4.

|Rank and evidence|Severity and reach|Effort and confidence|Owner and acceptance|
|---|---|---|---|
|1 Draft erased after timeout, trace T2|Permanent loss, 1/12 attempts|Three days, medium pending storage access|Editor lead, open. Restore exact text after session expiry and reauthentication.|
|2 Delayed badge, recordings R1–R8|Recoverable delay, 8/12 attempts|One day, high|Inbox lead, deferred. Badge updates on confirmed receipt.|

Schedule the draft fix. Review the badge on 16 June or sooner if delays cause missed work. Retest expiry during a save and check that another account cannot recover the text.

Acceptable when a reader can argue with the order using the row rather than with the author.

## Rules

- Every rank is earned by the row's own fields: observation, severity, reach, effort. No composite index that hides what it weighed.
- Severity is judged from the user's side and recorded with the behaviour that justifies it.
- Frequency is not the only axis. A rare, irreversible failure outranks a common annoyance, and stays in the register.
- Effort comes from the people doing the work; an estimate invented by the person ranking is not an estimate.
- A fix without an owner, a cycle and a closure condition is a note, not a plan.
- Debt that is deferred stays on the register with its date and reason. Deferring is legitimate; forgetting is not.

## Failure modes

- **Fix everything at once.** Twenty items enter the sprint and none finishes. Fix: select a small set the cycle can complete, and leave the rest ordered in the register.
- **Ranking by volume of complaint.** The loudest stakeholder sets the order. Fix: score from the observation and reach, and show the count next to the claim.
- **Internal labels instead of user language.** "CTA discovery friction" is unreadable to the people who decide. Fix: rewrite each row as the user's sentence plus the observed failure.
- **A priority score with no evidence.** A weighted number that cannot be traced to an observation. Fix: delete the index and expose the fields it was hiding.
- **Closing without retest.** The ticket is marked done because the code shipped. Fix: the closure condition is the retest observation, not the merge.

## Switch or chain

- **Switch to:** [Impact Effort Matrix](impact-effort-matrix.md) when prioritising new product opportunities rather than usability debt; [Retesting Criteria](retesting-criteria.md) when verifying a completed fix can be closed.
- **Pairs with:** [Heuristic Evaluation](heuristic-evaluation.md), [Usability Testing](usability-testing.md), [Accessibility QA](accessibility-qa.md), [Retesting Criteria](retesting-criteria.md).

## Source

[AIforPro method article](https://aiforpro.ai/prioritised-fixes-prompts/) plus video notes: [tracking and paying down UX debt](https://www.youtube.com/watch?v=4MdJXPVvrts) — the four obligations of acknowledge, track, communicate and plan; the risk that debt disappears in a large backlog; the user-value-versus-effort scatter as the ranking view; and reserved capacity each sprint as the way the order actually gets executed.
