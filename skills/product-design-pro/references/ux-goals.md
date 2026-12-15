# UX Goals

Phase: Define

Use this when the ask is a feature with no stated value: "add a filter to the list", "redesign onboarding", "we need a dashboard", "turn these research findings into priorities", "what does success look like for this release", or a scoping argument where a business metric and a user problem point in different directions. Open it before a test plan needs something to validate, and when a "definition of done" lists screens rather than outcomes.

Returns: goal statements in "wants to … so they can …" form, each tagged functional or emotional, traced to one observation, with the failure signal that would contradict it and the next artefact that will use it.

## Procedure

1. **Start from the observed friction.** Name the recurring moment in the evidence — a quote, a support theme with its count and window, a test failure — that the work should remove. If the request supplies only a feature, ask what people do instead today and what that costs them. → done when the goal trace cites one evidence item with its source and count.
2. **Rewrite the ask as a change for the person.** Format: someone wants to X so they can Y, in their nouns, with no interface verbs — no "click", "filter", "navigate". Reject task restatements: "upload a document" is a task, and the goal underneath is being sure the paperwork is complete. → done when each goal passes the test "could a different feature achieve this?" — if only one feature can, it is still a task.
3. **Split functional from emotional.** Functional is finishing the job (rescheduling without calling support); emotional is how they should feel while doing it (confident the new time held). Keep them separate because they are measured differently. → done when each goal is tagged one or the other and no goal mixes both.
4. **Attach the failure signal.** For each goal, the observable that would contradict it: the retry, the support call tagged to that job, the abandonment, the double-booking. A goal with no failure signal cannot be evaluated. → done when every goal has a contra-indicator drawn from a real channel.
5. **Keep the number out of the goal.** The goal stays qualitative; targets belong to the key result or KPI that tracks it. Where a target is proposed, mark it `proposed` until a baseline exists. → done when no goal statement contains a target percentage, and each baseline is marked measured or absent.
6. **Rank by evidence, then by cost.** Order goals by how often the friction appears and what it costs — abandonment, support load, rework, time. State the basis of the order next to the list. → done when the ranking carries its basis in one line.
7. **Hand each goal to a decision.** Route every goal to the artefact that will use it: a design direction, a scope cut, a test task, or a metric to instrument. → done when each goal names its next use, and none is left as a statement without one.

## Output

### Worked example · editorial simulation

**Goal review · rescheduling.** Interview set I1–I9, June. Decide what the confirmation must communicate.

|Goal|Evidence|Failure signal|Next use|
|---|---|---|---|
|Functional · wants to change time so they can attend without calling|6/9 described calling, I1–I6|Another call needed to finish|Observe independent rescheduling|
|Emotional · wants to trust the new time so they can stop worrying about two appointments|I2, I5 and I8 described double-booking worries|Person still expects two bookings after confirmation|Test a read-back of the schedule|

A return visit is a proxy. Ask whether it was for directions or reassurance before coding doubt. Check the old slot is released and only one appointment remains.

Acceptable when every goal has evidence and a failure signal, the functional and emotional lines are visibly different in kind, and no goal is a renamed feature.

## Rules

- Each goal traces to a recorded observation; a plausible goal without evidence is labelled an assumption.
- Write goals in users' nouns and verbs; roadmap jargon is not a goal.
- No target without a baseline — a proposed number stays marked `proposed`.
- Keep the goal qualitative and let the key result or KPI carry the number.
- Name the guardrail alongside the goal, so a gain in one place is not paid for by a loss in another.
- A goal that only one specific feature could satisfy is a task in disguise.

## Failure modes

- **Feature in goal clothing.** "Users want a dashboard" recorded as the goal. Fix: ask what they would do with it and write that.
- **Task as goal.** "Upload documents" as the outcome. Fix: write the reason underneath — being sure the paperwork is complete.
- **Metric-only goals.** A percentage with nothing said about what people should be able to do. Fix: restore the qualitative sentence and let the number measure it.
- **Invented baseline.** A target compared with a number nobody measured. Fix: mark `absent` and add collection to the next step.
- **Laundry list.** Fifteen goals, no order, no use. Fix: rank by evidence and cost, route each to a decision, drop the rest.

## Switch or chain

- **Switch to:** [Product Goal Setting](product-goal-setting.md) when aligning a whole product area on one shared outcome; [Problem Statement](problem-statement.md) when framing a specific evidenced user struggle.
- **Pairs with:** [Product Goal Setting](product-goal-setting.md), [Objectives and Key Results (OKRs)](okrs.md), [Key Performance Indicators (KPIs)](kpis.md), [Problem Statement](problem-statement.md).

## Source

[AIforPro method article](https://aiforpro.ai/ux-goals-prompts/). Video notes: [UX goals, OKRs and KPIs](https://www.youtube.com/watch?v=e6C_N1uwa58) — supplies the qualitative-versus-measurable split and the chain from high-level goal to objective, key result and tracked KPI.
