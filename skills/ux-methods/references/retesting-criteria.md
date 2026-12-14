# Retesting Criteria

Phase: Test

Use this when a fix needs a verdict rather than an opinion: "we fixed it, is it fixed", "can we close this issue now", "the designer says the new version solves it", "does this need another round of testing", "the same problem came back", "sign off before we ship", or a fix list from an earlier round with no pass condition written anywhere.

Returns: a retest protocol plus a verdict per original issue — the original observation, the criterion fixed in advance, the condition reproduced, the result with its evidence, and `met` / `partially met` / `unmet` / `not retested` with the reason.

## Procedure

1. **Recover each original finding, verbatim.** Issue, step, affected segment, what was observed, the build and the date, and the evidence it rested on. Where no record exists, say so and mark the issue `no baseline` rather than reconstructing a convenient one. → done when every issue in scope has its original observation and evidence reference, or is marked `no baseline`.
2. **Close the retest list before testing.** Only the changed areas and the breakpoints they touch; retesting the whole suite hides the change in the volume. → done when the list is closed and every excluded issue carries a one-line reason.
3. **Write the pass condition before anything is run.** Observable and answerable yes or no: "completes the interrupted upload once, without coaching, file retained". Add the measure — task completion, error count, confidence rating — and the threshold agreed with the team. → done when each issue has a criterion a stranger could apply and a threshold set before the session.
4. **Reproduce equivalent conditions.** Same task framing, comparable participants (same segment, similar familiarity), same device class and starting data, comparable moderation. Name every difference that cannot be removed. → done when a condition table shows original against retest for task, segment, device, data and moderation, with the differences listed.
5. **Fix the assistance rule in advance.** What counts as help: a moderator prompt, a hint from the interface, a colleague in the room, a retry after an error. Log any assistance at the moment it happens. → done when the rule is written before the session and every instance during it is timestamped.
6. **Run the fixed path first, then its neighbours.** The task that failed, then the states either side of it, the error branch, and the back, cancel and resume routes the change could have disturbed. → done when every in-scope issue has a result and every adjacent path has a regression entry.
7. **Compare per issue, not as an average.** Original result, retest result, what changed. A failure that has moved one step later is not a pass. → done when every issue has a before-and-after pair and a verdict drawn from it.
8. **Close, reopen or re-scope, and say why.** Met closes with the evidence attached; partially met names what remains; unmet reopens with the new observation; a changed scenario invalidates the comparison and starts a fresh baseline marked `not retested`. → done when every issue reaches one of those states with its evidence and date recorded.

## Output

```md
**Iteration:** checkout shipping fix · **Original:** 2026-01-22, build 4.2, 6 participants · **Retest:** 2026-02-14, build 5.1, 6 participants, same segment
**Assistance rule:** no prompts; a moderator re-read of the task counts as assistance

| # | Original issue | Pass condition | Condition parity | Retest observation | Verdict | Evidence |
|---|---|---|---|---|---|---|
| R1 | address form needed guidance | completes without prompts, one attempt | same segment, same device class | 6/6 unaided | met | session 3, 00:06:12 |
| R2 | postcode error fired late | error on blur; focus moves to the field | same | error on blur; focus stays on the field | partially met | session 4, 00:09:40 |
| R3 | autofill toggle unnoticed | toggle noticed and used when pre-filled | moderation differed in 2 sessions | 2/6 missed the toggle | unmet | sessions 1 and 5 |

**Regressions:** path · what now fails · first seen
**Not retested:** issue · reason · when it will be
**Next:** close R1 · fix R2 focus · R3 back to design with the new observation
```

Acceptable when a reader can see, per issue, what the criterion was, whether it was met and on what evidence — without needing the person who ran the session.

## Rules

- The pass condition is written before the session. A criterion chosen after seeing the result is a rationalisation.
- One retest measures one change, not the design's worth; name the build on both sides of the comparison.
- Reproduce the condition or lose the comparison. A different segment, device, task framing or level of help makes the pair invalid.
- Assistance is evidence: a pass obtained with a prompt is a different result and is recorded as one.
- `Unmet` is a legitimate and cheap outcome; it costs less than shipping a fix that did not work.
- Expertise is not evidence. Each round still ends in an observation and the next check, because people keep behaving in ways the team did not predict.

## Failure modes

- **Retest everything.** The whole suite re-run, the change invisible in the volume. Fix: scope to changed areas and their neighbours.
- **Criterion invented afterwards.** Success defined once the results are known. Fix: write the criterion and threshold before the session and keep them in the record.
- **Changed conditions, compared anyway.** A different segment, a new script, more help. Fix: name every difference and treat a materially different run as a new baseline.
- **Coached pass.** The moderator rescues the participant and the issue is closed. Fix: log assistance and count the pass accordingly.
- **Fix moves the failure.** The original error disappears and another appears downstream. Fix: retest the adjacent paths and report the new failure as a regression.

## Switch or chain

- **Switch to:** [QA Documentation](qa-documentation.md) for full-flow pre-release QA coverage; [Usability Testing](usability-testing.md) when checking a redesigned workflow end to end.
- **Pairs with:** [Prioritised Fixes (UX Debt)](prioritised-fixes.md), [Accessibility QA](accessibility-qa.md), [QA Documentation](qa-documentation.md).

## Source

[AIforPro method article](https://aiforpro.ai/retesting-criteria-prompts/) plus video notes: [testing and iteration in human-centred design](https://www.youtube.com/watch?v=JgPppwsocRU) — supplies the reason each round still needs observation: experience does not substitute for watching people, since they keep doing what the team did not expect, and iteration continues in short cycles rather than ending in a single sign-off.
