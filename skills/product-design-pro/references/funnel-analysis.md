# Funnel Analysis

Phase: Empathise

Use this when a number in a meeting implies people are leaving: "completion drops at payment", "where do people abandon onboarding", "the signup funnel is leaking", "why did conversion fall after the redesign", "pull the funnel for last month", "mobile converts worse than desktop, find out why", or a percentage quoted without a single step-level count behind it.

Returns: a step table — event definition, eligible cohort and unit, distinct units in and out of each step, step conversion and loss since the previous step — with data-quality notes, the segments that differ, competing explanations ranked against their evidence, and the change or instrumentation task that follows.

## Procedure

1. **Define the flow as ordered events, in writing.** For each step: the event name, the property that identifies the unit, and the order requirement. Front end and analytics must use the same name for the same event. → done when each step has one event name, one definition and the property that ties it to a person, account or session.
2. **Fix cohort, unit and window before counting.** Who is eligible (new or returning, plan, region), what counts as one unit (account, session, device), the window, and how long someone has to finish. → done when the header states cohort, unit, window and completion deadline; changing any one of them makes it a different funnel.
3. **Audit the data before reading the drop.** Duplicates, missing steps, late events, bot traffic, internal and test accounts, and client-side steps that a slow network can swallow. → done when every step is marked `clean`, `approximate` or `unusable`, with the reason and the volume affected.
4. **Count distinct units through the steps in order.** Not event totals: someone who returns to step 2 is counted once, and someone who jumps ahead has not converted the step they skipped. → done when each step holds units in, units out, step conversion and loss, and the numbers reconcile from the top of the funnel to the bottom.
5. **Reconcile the last step against the system of record.** Compare the same cohort, period and distinct unit on both sides. Trace unmatched identifiers before attributing a discrepancy. Repeated events for the same identifier cannot inflate a correctly deduplicated count. A payment is not failed until the order table or the server says so; a confirmation page firing is not proof of a charge. → done when the final step agrees with the backend or finance figure, and any difference is explained or flagged.
6. **Split by segment before theorising.** Device, browser, network, new versus returning, acquisition source, plan, locale. A blended rate hides the segment that is actually broken. → done when the largest segment differences are shown with their volumes, and any segment below the working threshold is marked directional rather than reported as a finding.
7. **Walk the worst step yourself.** Open the screen, the form, the error states and the network requests; look for what a number cannot show — a field that resets, validation that fires late, a spinner without a timeout. → done when every step with a material drop has a dated observation from a walked build attached.
8. **Rank explanations and name the test that separates them.** Two to four per major drop — design friction, a broken state, intent mismatch, tracking defect, seasonality — each with the evidence for and against. → done when every explanation has a disconfirming observation named, and no cause is stated as proven by the funnel alone.
9. **Hand forward.** A change list ordered by expected lift against effort, or — where the events do not exist — an instrumentation spec with the event names, properties and steps to add. → done when each change names its step, the lift it expects, the cost and the measure that will show whether it worked.

## Output

### Worked example · editorial simulation

**Export flow · first-time workspaces, 1–7 June 2026 UTC.** Join on workspace ID in order within 24 hours. Exclude test tenants. Repeated events count once.

|Event transition|In → out|Conversion|Loss|Data quality|
|---|---|---|---|---|
|open → configure|500 → 400|80%|100 (20%)|Clean|
|configure → submit|400 → 300|75%|100 (25%)|Clean|
|submit → ready|300 → 270|90%|30 (10%)|Provisional|

Ready fired 278 times for 270 workspaces. Job records show 268 distinct successful workspaces, all matched. Investigate the two client-only IDs before reporting success. Eight repeat events explain raw volume only.

Configuration loss is 60/120 on tablets versus 40/280 elsewhere. A 9 June walkthrough showed the format menu off-screen on a tablet. Test that obstruction first, then compare file eligibility across devices if moving the menu fails to reduce abandonment.

Acceptable when every number can be recomputed from its definition, and the reader can see which causes are hypotheses and what would settle each one.

## Rules

- A funnel locates friction; it does not name the cause. Every cause stays a hypothesis until something outside the event data supports it.
- No definition, no number. Event names, unit, cohort and window are part of the result, not an appendix.
- Count units in order, once each. Event totals and unique units are different quantities and mixing them invents a drop.
- Reconcile the money step with the system of record before reporting it as lost.
- Below the article's working threshold of 100 users the numbers are directional, and should be reported that way.
- Walk the step you are about to blame, and date the walk.

## Failure modes

- **Event soup.** Steps defined by whatever tracking happened to fire. Fix: write the definitions, mark the step `approximate`, and fix the instrument before the next read.
- **Blended funnel.** One rate across every device and cohort, hiding the broken segment. Fix: split by segment and show volumes beside each rate.
- **Drop read as cause.** "54% lost at payment, so the form is bad". Fix: rank competing explanations and name the check that separates them.
- **Small-sample confidence.** A funnel over a few dozen people reported in precise percentages. Fix: state the volume, call it directional, and go qualitative.
- **Guess instead of instrument.** A funnel demanded where no events exist, answered with invented numbers. Fix: deliver the event spec and the questions it would answer.

## Switch or chain

- **Switch to:** [Funnel & Conversion Metrics](funnel-conversion-metrics.md) when teams disagree on event definitions and denominators before analysing drops; [Behavioural Analytics](behavioural-analytics.md) for non-linear retention and path exploration.
- **Pairs with:** [Funnel & Conversion Metrics](funnel-conversion-metrics.md), [User Interview](user-interview.md), [A/B Testing](a-b-testing.md), [Edge Case Mapping](edge-case-mapping.md), `scripts/sample_size.py`.

## Source

[AIforPro method article](https://aiforpro.ai/funnel-analysis-prompts/) plus video notes: [the funnel technique in interviews](https://www.youtube.com/watch?v=2wF9tWSugm4) — supplies the questioning order for the interviews that explain a drop: broad open questions first, then narrower open follow-ups, then closed detail, repeated for each guide question, so the follow-up research does not prime the person explaining the loss.
