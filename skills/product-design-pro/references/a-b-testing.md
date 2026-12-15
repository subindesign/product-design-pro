# A/B Testing

Phase: Test

Use this when two implementations exist and the decision is stuck: "let's A/B the button copy", "is the new onboarding actually better", "can we prove the redesign caused the lift", "the analytics moved but we don't know if it was us". It answers whether a change caused a difference; it cannot say why, and it is the wrong instrument when traffic cannot support the effect worth finding.

Returns: a pre-registered experiment brief — hypothesis, single change, assignment unit, primary metric and guardrails, minimum detectable effect, sample, window, stopping rule — and a result read once against that rule.

## Procedure

1. **State the hypothesis so that it can fail.** Change X will move metric Y by at least Z for population P, because mechanism M. → done when the statement names the mechanism and the observation that would refute it.
2. **Check that an experiment is the right instrument.** A/B testing establishes causation between a design change and a behavioural metric; it does not explain the behaviour and cannot rescue a question about why people struggle. → done when the brief records why an experiment rather than a formative session was chosen.
3. **Fix the baseline and the smallest effect worth acting on.** Baseline rate plus that effect plus the error rates you will accept determine the sample; the sample is calculated before exposure, from a stated method, and a calculator default is not a decision. → done when baseline, minimum detectable effect, sample size, error rates and run length are written down with the calculation that produced them.
4. **Change one thing and describe both variants precisely.** Control is the design in production; the variant differs by one describable change so that a result can be attributed. → done when a reader could rebuild both variants from the description alone.
5. **Randomise at a stated unit and hold the calendar constant.** Assign by user or by session and state which; run both arms over the same period, because a holiday, a campaign or an outage moves behaviour in ways the design did not. → done when the assignment unit and the exposure window are identical for both arms and recorded.
6. **Pre-register the primary metric, the guardrails and the stopping rule.** One primary metric; guardrails for what a win must not break; ship, reject and inconclusive rules written before the first exposure, including what a flat result means. → done when the decision rule could be applied mechanically by someone who has not seen the data.
7. **Verify the plumbing before reading the outcome.** Split close to the intended allocation, both arms logging the same events, no variant served to the wrong segment, no exposure recorded before assignment. → done when the balance and logging checks are reported beside the result, not in an appendix nobody opens.
8. **Read the result once, against the rule, and check the qualitative signal.** Report the effect with its uncertainty and n, the direction of every guardrail, any segment that moved against the aggregate, and the observation that explains it. → done when the outcome is stated as ship, reject or inconclusive with the pre-registered reason.
9. **Store the learning, including the losses.** Variant, metric, dates, decision and the next test the result implies. → done when the record can be found by the next person who proposes the same change.

## Output

### Worked example · editorial simulation

**Registration E4 · 1 June 2026, activation lead.** Replace only the setup button label. Randomise new accounts equally at first eligible visit, 2–15 June UTC. Measure first completed setup per assigned account within one day. Read once on 17 June after follow-up. May baseline 20%, absolute detectable difference 5 points, two-sided alpha .05 and 80% power. The sample calculator gives 1,094 per arm. Require at least that many in both arms.

Ship if the interval excludes zero in favour of B, observed gain reaches five points and errors remain below 2% in each arm. Reject confirmed harm. Otherwise hold. Invalid assignment or logging voids the read.

|Arm|Assigned and exposed|Completed|Errors|
|---|---|---|---|
|A|1,100|220/1,100 (20%)|11/1,100 (1%)|
|B|1,100|286/1,100 (26%)|11/1,100 (1%)|

Split matches plan, but B emitted completion on opening setup during day two. The nominal six-point difference is unusable. Hold, repair instrumentation and register a fresh run.

Acceptable when the stopping rule predates the data and every number in the result can be traced to the registered plan.

## Rules

- If exposure or outcome logging differs between arms, suspend the decision and investigate. Do not interpret a nominal lift as a valid effect.

- Register the plan before exposure: hypothesis, one primary metric, guardrails, minimum detectable effect, sample, window and stopping rule.
- Compute the sample from the baseline and the effect worth detecting; never adopt a sample size because it is familiar, and never let the observed result set the target.
- Randomise, and keep both arms in the same time window; a sequential comparison is not an experiment.
- Do not stop because a peek looks significant. Stop at the registered point or on a pre-registered rule.
- Guardrails report as loudly as the primary metric, and a null or inconclusive result is recorded with its interval rather than rerun until it clears.
- A winning variant still needs an observation behind it before it is described as better for users.

## Failure modes

- **Peeking to significance.** Watching the dashboard and stopping on the first good day. Fix: fix the window and the stopping rule before launch; analyse at the end.
- **Several variables at once.** Copy, layout and colour changed together, so the cause of any movement is unknown. Fix: one variable, or state that the test is a bundle test and cannot attribute.
- **Seasonality mistaken for design.** A test run across a holiday or a campaign and credited to the variant. Fix: hold the window constant and check the guardrails for external movement.
- **Inconclusive read as a win.** A flat result with a positive point estimate shipped as a success. Fix: state inconclusive and its interval, then decide on other grounds and say so.
- **Ignoring the qualitative layer.** A lift in clicks from a change that also confused the people who saw it. Fix: pair the result with a short observation pass before rollout.

## Switch or chain

- **Switch to:** [Usability Testing](usability-testing.md) when you need to discover why people fail before building two variants; [Funnel Analysis](funnel-analysis.md) when you do not yet know which step leaks.
- **Pairs with:** [Funnel & Conversion Metrics](funnel-conversion-metrics.md), [Key Performance Indicators (KPIs)](kpis.md), [Adoption Metrics](adoption-metrics.md), `scripts/sample_size.py`.

## Source

[AIforPro method article](https://aiforpro.ai/a-b-testing-prompts/) plus video notes: [A/B testing and causal confidence](https://www.youtube.com/watch?v=m000dSSXvDY) — random assignment during the same period as the mechanism that rules out extraneous factors such as a holiday, and the distinction between what analytics shows and what a design change caused.
