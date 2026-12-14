# Post-Test Usability Surveys

Phase: Test

Use this when someone needs a number attached to what a session just showed: "did they find that easy", "how confident were they that it worked", "the observation is ambiguous — is it them or the design", "compare this round with the last", or a stakeholder who will not accept "they hesitated" but will read a rating. It measures the perception of an attempt that has already been observed; use it after the task, never instead of watching one.

Returns: a per-participant, per-task rating table joined to the session evidence, with a summary that carries n, spread and the observation each score refers to.

## Procedure

1. **Name the construct and the decision.** Perceived ease, confidence, workload and intention to reuse are different quantities and do not substitute for one another; write which one the study needs and what decision turns on it. → done when every instrument in the study maps to one named construct and one decision.
2. **Choose a standard instrument or a custom item, and say which it is.** SUS suits the whole system after several tasks, the Single Ease Question suits one task immediately after the attempt, NASA-TLX suits workload; a custom item is legitimate provided it is never presented as the validated scale it resembles. → done when each scale carries its provenance and its placement (per task or end of session).
3. **Fix the moment of asking.** Ask at the task boundary, before any debrief, comparison or replay that could coach the answer; a delayed rating measures memory of the session rather than the task. → done when the questionnaire's position is written into the session script and nothing conversational sits between the task ending and the rating.
4. **Write items that survive being read aloud.** One idea per item, both ends of the scale labelled, consistent direction within a question, and an optional comment field for the reason. → done when no item carries two ideas and no scale is labelled at one end only.
5. **Record per participant and per task, joined to the observation.** Keep the attempt's outcome — independent, assisted, failed — beside the score, with the help given. → done when every row can be traced to a named participant and a recorded attempt.
6. **Read the distribution before the mean.** Report n, the spread and the item-level pattern; an average across six people describes six people and nothing wider. → done when every figure carries its n and range, and the lowest and highest responses are accounted for.
7. **Reconcile the rating against what happened.** High confidence after a wrong result is a finding about misleading confirmation, not about ease; a low rating after a clean success is a finding about expectation. → done when every disagreement between score and observed outcome is written as a conflict rather than averaged away.
8. **Hand on the question, not a verdict.** Pair each low score with the follow-up that would explain it and the task it belongs to. → done when each finding names a next check or is explicitly marked unexplained.

## Output

```md
**Study:** … · **Version:** … · **Tasks:** … · **Instrument:** SUS | SEQ (1–7) | custom
| Participant | Task | Score | Observed outcome | Help given | Comment |
|---|---|---|---|---|---|
| P03 | Change delivery address | 2/7 | failed — edited the billing address | one hint | "I thought those were the same thing" |

**Summary** — per item: n, mean or median, range; per task: the same, plus outcome counts.
**Conflicts** — rows where rating and observation disagree, with the observed behaviour quoted.
```

Acceptable when no score appears without its n, its spread and the attempt it refers to.

## Rules

- A rating is evidence of perception; the attempt's outcome is evidence of performance. Report both, and never present one as the other.
- Keep validated wording intact. Rewrite an item and it becomes a custom item, losing the scale's name and any published benchmark.
- Ask at the task boundary, before discussion, and keep the raw responses.
- Report n and spread with every mean, and the item-level pattern behind any interpretation.
- When a score and an observation conflict, the observation wins and the conflict is published rather than smoothed.
- Never impute a missing response; an unanswered item stays missing and is counted as such.

## Failure modes

- **Satisfaction standing in for success.** A friendly rating used to close a task that failed. Fix: report the score and the outcome as a pair, always.
- **Scale drift under a familiar name.** Items reworded, or a seven-point range swapped in, then compared with published SUS figures. Fix: restore the canonical wording or rename the instrument and drop the benchmark.
- **Asking after the debrief.** The participant has heard the team discuss the design and now rates the discussion. Fix: instrument at the task boundary, in the script.
- **A wall of items.** Fatigue flattens every answer after the first few. Fix: cut to the constructs the decision actually needs and leave the rest for a follow-up.
- **A number as the answer.** A mean ease rating quoted with no task, version or observation behind it. Fix: attach the attempt and the version, or delete the figure.

## Switch or chain

- **Switch to:** [System Usability Scale (SUS) Score](sus-score.md) when measuring whole-system perceived usability with the canonical 10-item scale; [Quantitative Survey](quantitative-survey.md) for standalone population-level polling.
- **Pairs with:** [Usability Testing](usability-testing.md), [Task Completion Rate](task-completion-rate.md), [System Usability Scale (SUS) Score](sus-score.md).

## Source

[AIforPro method article](https://aiforpro.ai/post-test-surveys-prompts/) plus video notes: [the System Usability Scale](https://www.youtube.com/watch?v=UMv_OW9__qY) — why the item polarity alternates and why the instrument belongs at the end of a multi-task session; [SUS versus the Single Ease Question](https://www.youtube.com/watch?v=cWau0aimbjM) — the per-task versus whole-system split, the absence of published SEQ benchmarks, and the rule that observation outranks self-report when they disagree.
