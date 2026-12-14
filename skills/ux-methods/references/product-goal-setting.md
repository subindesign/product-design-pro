# Product Goal Setting

Phase: Define

Use this when a team needs one outcome to organise around before initiatives get chosen: "set goals for this quarter", "everyone has a different definition of success", "we keep shipping features and nobody can say if it worked", "turn the strategy into something the team can act on", "draft OKRs for the product area", "the roadmap has twelve priorities and no goal". The tell is a goal list made of deliverables — ship onboarding V2, launch the dashboard — with no behaviour named and no baseline.

Returns: one product goal (outcome, user behaviour, measure, baseline, window), three to five supporting design goals each traced to it, a not-now list, and the signal plus review point that would show each goal was met or missed.

## Procedure

1. **Fix the window and the decision the goals serve.** State the period and what choosing these goals changes: what gets funded, what stops, what gets deferred. → done when the window and the decision are one line each, and the goals can be rejected for failing to serve that decision.
2. **Label each goal product or process before writing it.** A product goal is a destination — short-term, oriented to finishing a piece of work, judged by whether that work landed. A process goal is a journey — longer-term, built on routine, judged by growth in capability. Both are legitimate; the label decides how the goal is written, measured and reviewed, and mixing them produces a goal nobody can score. → done when every goal carries its label and its review rhythm matches that label.
3. **Move from output to outcome.** Ask what user behaviour or business state should change, not what should be built. A second collaborator invited in week one is an outcome; an invite screen is an output. → done when no goal sentence contains a deliverable, and each names a person or a business state that changes.
4. **Ground each goal in evidence from both sides.** Cite the research or benchmark behind the user need, and the business goal behind the business side. Where the stakeholder's view and the research disagree, say so rather than averaging them. → done when every goal cites its user evidence and its business rationale, or is marked as unvalidated on one side.
5. **Define the signal and the baseline before any target.** Metric, current value, source, segment, window, and who reads it. A target without a baseline is a wish; a goal without a source cannot be checked later. → done when every goal shows baseline, signal, source and window, and no goal is stated as a direction alone ("increase engagement").
6. **Add the counter-metric.** Name the thing that could get worse while the goal improves — speed for completion, volume for quality, signups for activation. → done when each goal has one named counter-metric with its own baseline.
7. **Prioritise and cut explicitly.** Use a stated method to rank the goals, then write the not-now list with reasons, so the goals hold when a new request lands mid-quarter. → done when one goal is primary, the rest are supporting, and every excluded goal has a reason a stakeholder can read without offence.
8. **Pressure-test each goal with a sceptic's question.** The question a sales lead or an engineer would ask, and the cheapest evidence that would answer it. → done when every goal has one falsifying question and the data that would answer it.

## Output

```md
**Window:** Q? YYYY · **Decision served:** … · **Primary goal:** …
**Method for ranking:** … · **Review point:** date and forum

| Goal | Type | Behaviour or state that changes | Signal + source | Baseline | Target | Counter-metric | Traces to |
|---|---|---|---|---|---|---|---|
| Team activation | product | An account has 2+ collaborators and has started a first workflow within 30 days | % multi-seat accounts completing onboarding · product analytics | … | +20% within 1 week | Invites sent per new workspace (spam risk) | Business goal G1, research R4 |

**Supporting design goals** — each with the journey stage it touches.
**Not now** — excluded goal, reason, what would reopen it.
**Sceptic's questions** — goal, question, evidence that would answer it.
```

Acceptable means: every goal states a change in people or the business rather than a delivery, carries a baseline that predates the work, and has a counter-metric that could catch the goal being gamed.

## Rules

- A goal names an outcome. If it can be completed by shipping something, it is a task, not a goal.
- Baselines are measured or sourced, never estimated to make the target look reasonable.
- One primary goal. Several primaries is the absence of a goal.
- Every goal has a counter-metric, because every metric can be improved in a way that hurts.
- Keep the not-now list in the artefact; it is the record that protects the goals.
- Review at the stated point with the stated signal. Goals not revisited are decoration.

## Failure modes

- **Output as goal.** "Launch the redesigned onboarding" with no behaviour attached. Fix: ask what people should be able to do after it launches, and write that instead.
- **Delight and cleanliness.** Goals like "make it cleaner" or "delight users", which cannot be scored or falsified. Fix: anchor to an observable behaviour and a denominator.
- **Tech-led prioritisation.** Goals that follow what is easiest to build, with user value assumed. Fix: require the user evidence column to be filled before ranking.
- **Mixed goal types.** A six-week delivery target and a year-long capability goal reviewed in the same weekly meeting. Fix: label the type, and review each on its own rhythm.
- **Target without baseline.** A number chosen because it sounds ambitious, with no current value beside it. Fix: measure or source the baseline first; hold the target until then.

## Switch or chain

- **Switch to:** [Objectives and Key Results (OKRs)](okrs.md) when formatting quarterly objectives and key results; [UX Goals](ux-goals.md) when translating a single feature request into a user outcome.
- **Pairs with:** [UX Goals](ux-goals.md), [Objectives and Key Results (OKRs)](okrs.md), [Key Performance Indicators (KPIs)](kpis.md), [UX Roadmap & Product Vision](vision-roadmap.md).

## Source

[AIforPro method article](https://aiforpro.ai/product-goal-setting-prompts/) plus video notes: [product goals versus process goals](https://www.youtube.com/watch?v=Gm04s3wWWnM) — supplies the destination-versus-journey distinction, the short-term versus habit-building time horizon, and the different definitions of success that follow from each type.
