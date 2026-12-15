# Funnel & Conversion Metrics

Phase: Test

Use this when a drop is asserted and nobody can say what it is a drop of: "conversion fell after the redesign", "checkout leaks at step three", "what is our sign-up completion rate", "the dashboard and the analyst disagree", "baseline this flow before we test it". The usual failure is not analysis but definition — two teams computing two different rates and then arguing about the difference.

Returns: a dated metric dictionary (unit, eligibility, steps, numerators, denominators, window, exclusions) plus the funnel table it produces and an explicit list of what the numbers cannot say.

## Procedure

1. **Fix the question, the population and the decision.** Write the flow, who is in scope, over what period, and what changes if the number is high or low. → done when one sentence names the flow, the population, the period and the decision.
2. **Fix the unit before any rate.** Distinct users and sessions answer different questions; event volume is not a count of people; pick one unit, state the deduplication rule, and compute every rate in that unit. → done when the unit and the dedupe rule sit above the funnel and no rate mixes units.
3. **Define eligibility and entry.** Who counts as a starter: first arrival at the entry step, new versus returning, account state, internal traffic and bots excluded. → done when another analyst could reproduce the denominator from the written definition alone.
4. **Name every step as one observable event with one success condition.** Land, start, submit, verify, confirm — each an event with a single condition, in order, with micro-conversions kept distinct from the terminal conversion. → done when each step has one event name, one condition and a position in the order.
5. **Set the window, the attribution and the interrupted path.** How long a starter has to finish, what a resumed or returning session does to the count, and what happens to someone who enters the flow twice. → done when each of those cases has a written rule and the rule is visibly applied in the query.
6. **Report step conversion and overall conversion separately, each with its denominator.** A zero denominator means unavailable, not zero per cent, and the overall rate is not the product of the step rates unless the cohort is identical. → done when every cell carries a count and a rate, and no rate is quoted without its base.
7. **Test the instrumentation on four paths before trusting the shape:** a returning user, an abandoned-then-resumed flow, a back-button or refresh, and one device or variant. → done when each path has been run and recorded as pass, fail or not instrumented.
8. **Segment, and compare only like with like.** Device, source, plan, variant; a period comparison needs identical definitions on both sides, and a definition change starts a new series rather than joining the old one. → done when every cut names its segment and its definition version.
9. **Hand each drop to a why-method.** Take the steepest step, state the competing explanations, and pair it with session replay, a recording review or a small qualitative check. → done when every drop hypothesis is marked verified or unverified, and no funnel is presented as the explanation.

## Output

### Worked example · editorial simulation

**Dictionary F3 · 8 June 2026.** New workspaces entering invite setup 1–7 May UTC. Exclude two test tenants before entry. Count each workspace ID once in event order within seven days of opening, including resumptions. A repeated accept event adds no workspace.

|Event|Distinct workspaces|Step rate|Overall rate|
|---|---|---|---|
|invite_open|80|80/80 = 100%|80/80 = 100%|
|invite_sent|60|60/80 = 75%|60/80 = 75%|
|invite_accepted|45|45/60 = 75%|45/80 = 56.25%|

For the partner cohort with no entrants, both rates are unavailable. Check send logs before interpreting the first loss. The counts alone cannot explain why an invitation was ignored.

Acceptable when every rate can be recomputed from the counts beside it and every exclusion is a rule rather than a footnote.

## Rules

- Denominators come before rates. A percentage without its base is not a finding, and a zero denominator is reported as unavailable rather than as zero conversion.
- One unit per funnel, stated at the top. Events counted as people is the most common way a funnel becomes fiction.
- Version and date every definition; a changed step, window or filter starts a new series.
- Segment before concluding: an aggregate funnel can hide two segments moving in opposite directions.
- A funnel describes what happened and never why. Attach an observation before any causal sentence.
- Leave external benchmarks out unless their definitions are published and match yours.

## Failure modes

- **Rate without a base.** A conversion percentage quoted with an unknown denominator. Fix: attach counts for numerator and denominator to every figure.
- **Events read as people.** Four sessions from one user counted as four users. Fix: dedupe to the stated unit and report the dedupe rule.
- **Definition drift mid-series.** A step renamed or a filter added and the line continues as if nothing changed. Fix: version the definition and break the series at the change.
- **One funnel for every segment.** Mobile collapse averaged with desktop growth, so the trend looks flat. Fix: cut by device and source before drawing a conclusion.
- **Funnel as explanation.** The drop is described in detail and the cause is asserted from the same chart. Fix: mark the hypothesis unverified until a replay or a session confirms it.

## Switch or chain

- **Switch to:** [Funnel Analysis](funnel-analysis.md) once definitions are agreed and you are diagnosing a specific drop; [Key Performance Indicators (KPIs)](kpis.md) when selecting higher-level outcome indicators.
- **Pairs with:** [Funnel Analysis](funnel-analysis.md), [Data Analysis Report](data-analysis-report.md), [A/B Testing](a-b-testing.md).

## Source

[AIforPro method article](https://aiforpro.ai/funnel-conversion-metrics-prompts/) plus video notes: [engagement metrics and what they cannot tell you](https://www.youtube.com/watch?v=GqrAZ5vy28M) — the argument that no single metric measures a broad concept, that its meaning varies by product, and that a rise can mean either value or confusion; [the conversion funnel stages](https://www.youtube.com/watch?v=_uY042Dmt6I) — the awareness, interest, desire, action chain that names marketing-side stages before a product funnel begins.
