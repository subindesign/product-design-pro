# Post-Test Usability Surveys

Phase: Test

Use this when someone needs a number attached to what a session just showed: "did they find that easy", "how confident were they that it worked", "the observation is ambiguous — is it them or the design", "compare this round with the last", or a stakeholder who will not accept "they hesitated" but will read a rating. It measures the perception of an attempt that has already been observed; use it after the task, never instead of watching one.

Returns: participant ratings scoped by task or session joined to the session evidence, with a summary that carries n, spread and the observation each score refers to.

## Procedure

1. **Name the construct and the decision.** Perceived ease, confidence, workload and intention to reuse are different quantities and do not substitute for one another; write which one the study needs and what decision turns on it. → done when every instrument in the study maps to one named construct and one decision.
2. **Choose a standard instrument or a custom item, and say which it is.** SUS suits the whole system after several tasks, the Single Ease Question suits one task immediately after the attempt, NASA-TLX suits workload; a custom item is legitimate provided it is never presented as the validated scale it resembles. → done when each scale carries its provenance and its placement (per task or end of session).
3. **Fix the moment of asking.** Ask task items immediately after the attempt. Collect whole-system SUS once after the task set, before debrief or replay. → done when the questionnaire's position is written into the session script and discussion cannot coach the rating at its chosen boundary.
4. **Write items that survive being read aloud.** One idea per item, both ends of the scale labelled, consistent direction within a question, and an optional comment field for the reason. → done when no item carries two ideas and no scale is labelled at one end only.
5. **Record each response against its task or whole session.** Keep the attempt's outcome — independent, assisted, failed — beside the score, with the help given. → done when every row can be traced to a participant ID and the relevant attempt or session.
6. **Read the distribution before the mean.** Report n, the spread and the item-level pattern; an average across six people describes six people and nothing wider. → done when every figure carries its n and range, and the lowest and highest responses are accounted for.
7. **Reconcile the rating against what happened.** High confidence after a wrong result is a finding about misleading confirmation, not about ease; a low rating after a clean success is a finding about expectation. → done when every disagreement between score and observed outcome is written as a conflict rather than averaged away.
8. **Hand on the question, not a verdict.** Pair each low score with the follow-up that would explain it and its task or session. → done when each finding names a next check or is explicitly marked unexplained.

## Output

### Worked example · editorial simulation

**Study R3 · change a delivery, two participants.** Ask the seven-point ease question immediately after each task, before probing. Collect the unchanged ten SUS items once after the final task, before discussion.

|Task|P1 rating and outcome|P2 rating and outcome|Summary|
|---|---|---|---|
|Find order|6, unaided|4, assisted|n=2, range 4–6, mean 5|
|Change day|6, failed|Missing, unaided|n=1, score 6, spread unavailable|

|Whole session|P1|P2|Summary|
|---|---|---|---|
|SUS|75|65|n=2, range 65–75, mean 70|

Keep raw item sheets S1 and S2 with the session records. Review P1’s final confirmation because high reported ease coexists with failure. Never assign the session score to an individual task.

Acceptable when no score appears without its n, its spread or reason unavailable and its task or session.

## Rules

- A rating is evidence of perception; the attempt's outcome is evidence of performance. Report both, and never present one as the other.
- Keep validated wording intact. Rewrite an item and it becomes a custom item, losing the scale's name and any published benchmark.
- Preserve raw responses by instrument. Keep task scores separate from whole-session scores and collect both before their respective debriefs.
- Report n and spread with every mean, and the item-level pattern behind any interpretation.
- When a score and an observation conflict, the observation wins and the conflict is published rather than smoothed.
- Never impute a missing response; an unanswered item stays missing and is counted as such.

## Failure modes

- **Satisfaction standing in for success.** A friendly rating used to close a task that failed. Fix: report the score and the outcome as a pair, always.
- **Scale drift under a familiar name.** Items reworded, or a seven-point range swapped in, then compared with published SUS figures. Fix: restore the canonical wording or rename the instrument and drop the benchmark.
- **Asking after the debrief.** The participant has heard the team discuss the design and now rates the discussion. Fix: script the correct task or session boundary for each instrument.
- **A wall of items.** Fatigue flattens every answer after the first few. Fix: cut to the constructs the decision actually needs and leave the rest for a follow-up.
- **A number as the answer.** A mean ease rating quoted with no task, version or observation behind it. Fix: attach the attempt and the version, or delete the figure.

## Switch or chain

- **Switch to:** [System Usability Scale (SUS) Score](sus-score.md) when measuring whole-system perceived usability with the canonical 10-item scale; [Quantitative Survey](quantitative-survey.md) for standalone population-level polling.
- **Pairs with:** [Usability Testing](usability-testing.md), [Task Completion Rate](task-completion-rate.md), [System Usability Scale (SUS) Score](sus-score.md).

## Source

[AIforPro method article](https://aiforpro.ai/post-test-surveys-prompts/) plus video notes: [the System Usability Scale](https://www.youtube.com/watch?v=UMv_OW9__qY) — why the item polarity alternates and why the instrument belongs at the end of a multi-task session; [SUS versus the Single Ease Question](https://www.youtube.com/watch?v=cWau0aimbjM) — the per-task versus whole-system split, the absence of published SEQ benchmarks, and the rule that observation outranks self-report when they disagree.
