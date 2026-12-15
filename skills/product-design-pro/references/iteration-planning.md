# Iteration Planning

Phase: Test

Use this when there are more findings than one cycle can hold: "we have thirty findings and one sprint", "what do we fix first", "turn this report into work", "plan the next iteration", "do we test again or ship". Open it when a test, a retro or a backlog review has produced a list and the next step is a decision about scope rather than more analysis.

Returns: a next-cycle plan in which every item carries its evidence, class, root cause, hypothesis, dependency, owner and retest.

## Procedure

1. **Assemble the candidates with traceable evidence.** Each finding keeps its source, the participant or observation, the task and the date. Anything without evidence is listed separately as an opinion. → done when every candidate change traces to a finding or is labelled unsupported.

2. **Split the scope by flow, and iterate one flow at a time.** Take the steps of a single flow rather than the whole product; a cycle that spans everything produces no attributable result. → done when the cycle names one flow or step as its scope and lists the rest as out of scope.

3. **Classify every item.** Blocker: the task cannot be completed. Shared cause: one root producing several symptoms. Experiment: a hypothesis with no evidence yet. Question: needs evidence before it can be planned. → done when every item has a class and any change of class is logged with its reason.

4. **Group by root cause, not by screen.** Three complaints about the same missing confirmation are one change, not three. → done when each group names its root cause and lists the findings it absorbs.

5. **Write the hypothesis per change.** What changes, what should be observed if it works, in which metric or observation, and what result would show it failed. → done when no change sits in the plan without both a predicted effect and its refutation.

6. **Rank on impact, effort and uncertainty.** Impact on the user's task, the effort to change it, and how unsure the outcome is. State which of the three decided each position, so a high-effort item is not silently promoted by enthusiasm. → done when every ranked item names the criterion that placed it.

7. **Fit the cycle to the real constraint.** What can be built, reviewed and tested inside the cycle; cut rather than compress, and keep the cut items on a next-cycle list. When the calendar is tight, shorten the loop — a smaller change tested sooner beats the full sequence run late. → done when the plan states the cycle length, holds a cut list, and nothing on it is carried silently.

8. **Sequence by dependency, not by rank alone.** A change another change depends on goes first; a change that would be invalidated by a later one waits. → done when every item has a predecessor or is explicitly marked first.

9. **Name the owner, the artefact and the retest.** The retest is run against the original finding, with the same task, and has a stated pass condition. → done when each item has an owner, a deliverable, a retest method and a pass condition.

## Output

### Worked example · editorial simulation

**Cycle 14 · reduce interrupted application loss.** Two engineering days available. Treat causes as provisional until reproduced.

|Evidence and class|Mechanism and proposed work|Owner, dependency and retest|
|---|---|---|
|S1/S4/S6 lost edits after Back, blocker|Suspect navigation clears state. Trace storage before changing autosave.|Editor lead, one day with navigation logs. If stored data survives, inspect restoration instead.|
|S2/S5 missed restored fields, friction|Test a visible restored-draft summary if values exist.|Design lead, one day after trace. Ask returning applicants to locate their last edit.|

Close the blocker only when edits survive Back and reload in the original task. Defer styling requests without evidence. If storage itself fails, pause the summary work and rescope recovery.

Acceptable when each row can be justified from its evidence column and closed by its retest column. A ranked list with no evidence field is not a plan.

## Rules

- Every change carries either evidence or an explicit "experiment — no evidence yet" label.
- One flow per cycle; scope pressure is answered with a cut list, not a longer cycle.
- Nothing is sequenced before its feasibility has been checked with the person who will build it.
- Every cycle ends with a retest against the finding that motivated it, using the same task.
- Loop back to the stage the finding came from; do not restart the whole process because one step failed.
- Unsupported stakeholder requests are recorded as requests, never rewritten as findings.

## Failure modes

- **Volume as progress.** Twenty changes in one cycle, so nothing can be attributed to anything. Fix: cut to what the retest can isolate.
- **Loudest voice wins.** Priority follows seniority or repetition rather than evidence. Fix: rank from the evidence column and record the override where one is made.
- **Fix-shaped findings.** The observation is rewritten to match the change already built. Fix: quote the original observation beside the change.
- **Feasibility checked late.** The plan is committed, then engineering says the work is larger than the cycle. Fix: check each item with its builder before sequencing.
- **No retest.** The cycle ends at "shipped" and the finding is never re-checked. Fix: attach the retest to the item, with a date, before the cycle starts.

## Switch or chain

- **Switch to:** [Prioritised Fixes (UX Debt)](prioritised-fixes.md) when triaging a backlog of usability defects by severity; [UX Roadmap & Product Vision](vision-roadmap.md) when setting multi-quarter strategic direction.
- **Pairs with:** [Post-Launch Retrospective](post-launch-retrospective.md), [Prioritised Fixes (UX Debt)](prioritised-fixes.md), [Continuous Feedback Loop](continuous-feedback-loop.md), [Key Performance Indicators (KPIs)](kpis.md).

## Source

[AIforPro method article](https://aiforpro.ai/iteration-planning-prompts/). Video notes: [iterative design process](https://www.youtube.com/watch?v=SKCd0z-lLKU) — supplies the split into small scopes iterated one user flow at a time, and the creation, testing, evaluation loop with review between rounds; [human-centred design under delivery pressure](https://www.youtube.com/watch?v=JgPppwsocRU) — supplies the short-cycle adaptation and the warning that the full sequence gets skipped whenever the calendar tightens.
