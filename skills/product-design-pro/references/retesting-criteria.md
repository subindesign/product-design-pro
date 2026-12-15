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

### Worked example · editorial simulation

**Retest v4 against v3, 12 June 2026.** Freeze before testing. Six new occasional users, same phone class, seeded cart, wording and moderator script. Help includes pointing or naming a control.

|Original issue|Criterion and conditions|Result and evidence|Verdict|
|---|---|---|---|
|Delivery fee hidden|All six identify fee before purchase, unchanged setup|6/6 unaided, recordings R1–R6|Met, close|
|Promo field missed|Six comparable unaided discoveries required|Four found it. R2 and R5 received extra hints, invalid comparisons.|Not retested under the full protocol, retain four observations and replace two|
|Cart lost after edit|All six retain contents, identical setup|R4 lost a line item, 5/6 retained|Unmet, reopen|

Check that totals still reflect the edited quantity. Do not treat prompted discoveries as independent success or failure. Re-run the affected task under the original conditions.

Acceptable when a reader can see, per issue, what the criterion was, whether it was met and on what evidence — without needing the person who ran the session.

## Rules

- Report which attempts were invalidated and why. Retain comparable observations but replace invalid attempts before judging a fixed-sample criterion.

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
