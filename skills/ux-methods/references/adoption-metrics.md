# Adoption Metrics

Phase: Implement

Use this when a feature is live and someone needs to know whether it is used for its job: "is anyone using this", "adoption is flat", "we shipped it three weeks ago, how's it doing", "what should we track for the new dashboard", "activation looks fine but nobody comes back". Open it also when the only available figure is a click count or a page view that has been promoted to adoption.

Returns: an adoption specification — funnel stage, defined metric, eligible population, window, guardrail, and the qualitative signal that explains each number.

## Procedure

1. **Name the behaviour that counts as adopted, as a completed job.** One sentence: an eligible person did X, without help, within a window. A tap on the feature button is not adoption; successfully reusing a saved filter on a later visit is. → done when the metric reads aloud as "eligible people who did X within Y", with no UI control in the sentence.

2. **Split eligibility from exposure.** The denominator is the people who could have adopted: they had the feature, the entitlement and an occasion to use it. Accounts created before the feature, or on a plan without it, are not failures to adopt. → done when the eligible count and the exposed count are reported separately and no unexposed account sits in the denominator.

3. **Place the number on the four-stage funnel.** Exposure, activation, usage, repeated usage. Say which stage the question is about: a low figure at exposure is a discovery problem, a low figure at repeated usage is a value problem, and the two need different fixes. → done when every reported metric is tagged with its stage and that stage is the one the decision needs.

4. **Pick the dimension the question asks for.** How many (rate), who (breadth across segments), how often (depth), how fast (time to adoption), how long (duration of adoption). Ask which one the decision turns on rather than reporting all five. Where the organisation already runs a framework such as AARRR or HEART, place the metric in its existing slot instead of inventing a parallel vocabulary. → done when each metric carries one dimension, a framework slot if one exists, and a sentence on the decision it informs.

5. **Write the event specification before the dashboard.** Event name, the moment it fires, the properties, the identity rule, and what must never be captured. → done when a second person could implement the event from the spec and confirm it firing in the live build.

6. **Compare cohorts on equal ground.** Same window, same eligibility rule, same entry route. A cohort read at seven days against one read at thirty is not a comparison. → done when every cohort shares the window and definition, and any segment difference is stated as a hypothesis rather than a finding.

7. **Attach a reason to every number you report.** In-flow feedback, open text, support contact reasons or interviews — at least one qualitative source per pattern, kept beside the figure. Carry the outlier instead of smoothing it away; an unusual report often marks the edge case that will spread. → done when each pattern has a quote or an observation next to it and no figure stands alone.

8. **Add the guardrail and the re-read date.** Something that would show harm — support contact volume, error rate, a neighbouring task that got slower — and the date the same read runs again. → done when the spec carries one guardrail metric and a dated re-read.

## Output

```md
**Feature:** … · **Decision:** … · **Window:** 2026-… to … · **Eligible:** n · **Exposed:** n
| Stage | Metric | Definition (event, condition, window) | Value | n | Guardrail | Qualitative signal |
|---|---|---|---|---|---|---|
| Activation | Set up a saved search | First save completed unaided | 62% | n | contacts flat | "didn't realise it existed until week 3" |
| Repeated usage | Reuse an alert | Alert used more than twice in the month | 24% | n | — | "wish I could pause alerts for holidays" |

**Not measured** — the stage, event or segment the data cannot answer, and what would be needed.
```

Acceptable when every figure names its stage, its window and its denominator, and each pattern carries one qualitative signal.

## Rules

- The denominator is the opportunity to adopt, never "all accounts".
- A metric that cannot be computed from instrumented events is not reported; say the event is missing instead.
- Repeat usage is a success criterion only where the job recurs. A one-off job — a migration, a single export — is judged on completion and time, not on return visits.
- Every figure carries its window, build and cohort definition; undated adoption numbers cannot be compared later.
- Clicks, page views and downloads are excluded from the headline. At best they measure exposure.
- State what would count as failure before the numbers arrive.

## Failure modes

- **Exposure mistaken for adoption.** Anyone who saw the feature is counted as a user of it. Fix: separate the stages and report exposed and activated counts together.
- **All-accounts denominator.** Inactive or ineligible accounts dilute or flatter the rate. Fix: derive eligibility from entitlement and occasion.
- **Unequal windows.** One cohort read at a week, another at a month, then compared. Fix: re-pull both on a matched window before drawing a conclusion.
- **Number without a reason.** A drop with no qualitative signal, so the team guesses the cause. Fix: hold the figure open and label the cause unknown until a source exists.
- **Vanity instrumentation.** Hover events and page views promoted into the adoption definition. Fix: re-specify on the completed job and delete the rest.

## Switch or chain

- **Switch to:** [Behavioural Analytics](behavioural-analytics.md) when diagnosing where live users drop or diverge inside a flow; [Key Performance Indicators (KPIs)](kpis.md) when selecting a balanced executive scorecard.
- **Pairs with:** [Funnel & Conversion Metrics](funnel-conversion-metrics.md), [Post-Launch Retrospective](post-launch-retrospective.md), [Iteration Planning](iteration-planning.md).

## Source

[AIforPro method article](https://aiforpro.ai/adoption-metrics-prompts/). Video notes from the embedded Userpilot explainer: [feature adoption metrics](https://www.youtube.com/watch?v=uVcUKQwgCU4) — supplies the exposure, activation, usage and repeated-usage funnel, and the five dimensions (rate, breadth, depth, time to adoption, duration) that the article folds into "usage rates".
