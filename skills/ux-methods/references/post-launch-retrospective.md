# Post-Launch Retrospective

Phase: Implement

Use this when a released change needs looking at rather than moving past: "it's been live two weeks, what happened", "did that actually work", "we shipped and never looked back", "the numbers moved and nobody knows why", "the same problems keep coming back after every release". Open it when a guardrail fired, when feedback contradicts the launch story, or when someone asks for the launch to be declared a success.

Returns: a keep, revise or reconsider decision on the released change, with the predicted-versus-observed record, the confounders, and dated actions.

## Procedure

1. **Recover the pre-launch record before reading any outcome.** The hypothesis, the expected result, the metric that would show it, the guardrails, the rollout groups, and when the baseline was taken. If nothing was recorded, say so and mark the review as after-the-fact reconstruction. → done when the plan states what was predicted, or states plainly that no prediction exists.

2. **Check exposure before interpreting anything.** How many eligible people were actually exposed, over which window, in which cohort, on which build. A change nobody saw has no result. → done when the exposed population and window are stated for every figure.

3. **Compare expected with observed over comparable windows.** Per cohort where the rollout was staged; note every change to instrumentation, release or targeting that sits inside the window. → done when each comparison names its window, population and any change to the measurement.

4. **Pull the incident and support record for the same window.** Errors, contact reasons, accessibility reports, app-store or community complaints. Counts first, quotes second. → done when each theme carries a count and at least one example.

5. **Triangulate before concluding.** Usage, feedback and incidents that point at the same step are a confirmed finding; a metric movement with nothing behind it stays unexplained and is reported as unexplained. → done when every conclusion cites two independent sources or is labelled single-source.

6. **Separate prediction from outcome in the write-up.** What worked, what didn't, what is still unknown. An unpredicted improvement is a bonus, not evidence the hypothesis was right. → done when the three lists exist and no unpredicted result has been claimed retrospectively.

7. **Turn findings into actions that fit one cycle each.** One owner, one due date, one check. → done when every action is small enough to complete inside a cycle and carries an owner and a date.

8. **Book the follow-up and carry what is unfinished.** At the next review, completed actions are checked against the signal that raised them and unfinished ones move forward rather than lapsing. → done when the next review date exists and unfinished actions appear on it.

## Output

```md
**Release:** … · **Live since:** 2026-… · **Window reviewed:** … · **Cohorts:** …
**Predicted:** … · **Success metric:** … · **Guardrails:** …

| Measure | Expected | Observed | Window / population | Source | Confounder |
|---|---|---|---|---|---|
| Activation | … | … | … | analytics, tickets | other release in window |

**Confirmed** — finding · two sources
**Unconfirmed signal** — movement · what would resolve it
**What worked** · **What didn't** · **Unknown**
| Action | Evidence | Owner | Due | Check |
| --- | --- | --- | --- | --- |
| Rewrite the failure microcopy for promo codes | 14 tickets, 2 sessions | … | 2026-… | same task, 5 runs |
```

Acceptable when a reader can see what was predicted, what was observed, and which claim rests on one source. A retro that reads as a list of opinions is not acceptable.

## Rules

- A before-and-after comparison establishes that something changed, not that the change caused it; name the confounders in the same table.
- Predictions are recorded before outcomes are read; no hypothesis is written after the result.
- Name a cause by the system or the step it lives in, never by the person who missed it.
- Every action is small enough for one cycle and carries an owner and a date.
- An unexplained movement is a finding to hand forward, not a gap to fill with a story.
- Where exposure was too low to read, report insufficient exposure instead of a rate.

## Failure modes

- **Hindsight hypothesis.** The goal is rewritten after the result, so every outcome looks intended. Fix: keep the original prediction visible beside the outcome.
- **Causation from a before-and-after.** One number rose, so the release is credited. Fix: list seasonality, other releases, campaigns and instrumentation changes, and downgrade the claim.
- **Blame round.** The review becomes a person-by-person account of what went wrong. Fix: describe the system gap and the step where it surfaced.
- **Opinion dump.** Nothing is checked against data, so the loudest recollection wins. Fix: every theme needs a count or a record before it enters the write-up.
- **Retro that never closes.** Actions are written up, then forgotten. Fix: put them on the next review with owners, and carry the unfinished ones forward.

## Switch or chain

- **Switch to:** [Iteration Planning](iteration-planning.md) when translating retrospective findings into the next sprint; [Adoption Metrics](adoption-metrics.md) when measuring sustained post-launch feature usage.
- **Pairs with:** [Adoption Metrics](adoption-metrics.md), [Behavioural Analytics](behavioural-analytics.md), [Iteration Planning](iteration-planning.md), [5 Whys](5-whys.md).

## Source

[AIforPro method article](https://aiforpro.ai/post-launch-retrospective-prompts/). Video note: [running a retrospective](https://www.youtube.com/watch?v=DOByIy9I8rc) — supplies the four-part shape (set expectations, what went well, what could be improved, action plan), the rule that actions must be small enough to finish inside a cycle, and the carry-forward check at the next review.
