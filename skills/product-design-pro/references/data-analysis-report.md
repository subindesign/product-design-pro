# Data Analysis Report

Phase: Empathise

Use this when a decision is waiting on numbers someone supplied: "here's the export, find what matters", "we need hard numbers for the prioritisation meeting", "is the drop-off real or noise", "summarise these 1,200 survey responses", "did the redesign move the KPI", "compare mobile and desktop completion". Also when a qualitative read is being argued against and the argument needs a denominator rather than another opinion.

Returns: a findings report where every number carries its denominator, window and segment split, every statement is labelled data, finding or insight, and every recommended action points at the row that supports it — plus what the data cannot answer.

## Procedure

1. **Pin the decision and the questions before touching the data.** Keep the question set short and write it down, each question with the decision it informs and the value that would change that decision. If the ask is only "analyse this", ask what someone would do differently if the number came back high. → done when each question has a decision attached and a stated threshold that makes it actionable.
2. **Document the dataset's shape and limits first.** Rows, columns, date range, unit of analysis (user, session, event, response), missing fields, instrumentation changes inside the window. Ask for the data dictionary instead of inferring what a column means. → done when the report opens with the dataset's shape and the boundaries that follow from it.
3. **Clean, and count what you removed.** Deduplicate, drop internal and test accounts, fix the time zone, define the window, and record every exclusion with a count and a reason. → done when each exclusion has a number, and one eligibility definition and the resulting counts for each segment are recorded.
4. **Give every rate its n and at least one segment split.** A percentage without a denominator is not a finding. The comparison that matters is usually between segments — mobile against desktop, new against returning, one plan against another — not the aggregate. → done when no percentage stands alone, and any cell resting on a small n is marked as too thin to report.
5. **Use the method the question needs and name its limit.** Frequency distribution, cross-tab, or correlation; state what each can and cannot support. Two variables moving together is a hypothesis about mechanism, not a mechanism. → done when every stated relationship names its method and its known limit.
6. **Hold the three levels apart.** Data is the unanalysed observation; a finding is a pattern in it that still lacks context; an insight explains the pattern against the product's context and business goal. Most drafts stop at findings and label them insights. → done when every line is labelled data, finding or insight, and no insight is a percentage restated with a verb.
7. **Select up to five supported signals.** Drop vanity counts — page views, signups that never activate, downloads — and anything that does not attach to the decision in step 1. Keep the rest in an appendix rather than the lead. → done when at most five signals lead the report and each one is tied to a decision.
8. **Write the action with its evidence row.** Every recommendation names the finding it rests on and the check that would confirm it is working after the change. → done when no action exists without an evidence reference and a follow-up measure.
9. **State the unknowns explicitly.** Tracking gaps, populations with no data, self-selection in the sample, and the qualitative probe that would close each gap. → done when the report ends with a named-unknowns list rather than a limitation paragraph nobody reads.

## Output

### Worked example · editorial simulation

**Should we prioritise tablet upload failures?** Jobs export on 8 May 2026, first production upload per account, 1–7 May UTC. Remove four test accounts from 204. No missing outcomes.

|Level|Record|Interpretation|
|---|---|---|
|Data D1|Tablet 18/60 failed (30%), laptop 14/140 (10%)|32/200 overall (16%)|
|Finding F1|Tablet failure is 20 percentage points higher|Descriptive comparison, device mix uncontrolled|
|Insight I1|Large scans may exceed the size limit|Hypothesis only, file sizes absent|

Investigate before redesigning. Join D1 to rejection codes by job and stratify by file size. If the difference persists within size bands, inspect the tablet picker instead.

Acceptable means: a reader can recompute any row from the stated denominator and window, the segment differences are visible rather than averaged away, and the actions follow from the insights rather than from the loudest number.

## Rules

- Never report a rate without its denominator, window and segment split, or a count without its source and extraction date.
- Label the difference between what the data shows, what you infer from it, and what you recommend doing.
- Keep eligibility consistent. Show each segment’s own numerator and denominator and explain any change of base.
- Correlations and cohort differences are hypotheses until a test names the mechanism.
- Keep small-n cells visible but flagged; deleting them hides the segment that may matter most.
- Stop at the decision in step 1. Analysis that continues past the question produces findings nobody asked for and confidence nobody earned.

## Failure modes

- **Vanity dashboard.** Charts of page views and downloads that no decision depends on. Fix: delete every metric that cannot change a choice, and lead with the ones that can.
- **No segmentation.** An aggregate rate reported for a population that behaves in opposite directions. Fix: split by the dimension most likely to differ, then report the aggregate with the split attached.
- **Finding promoted to insight.** "72% dropped off on mobile" presented as the conclusion. Fix: add the context that explains it, or label it a finding and say what is still unknown.
- **Correlation as cause.** A behavioural predictor of satisfaction written up as the thing to build. Fix: state the mechanism as a hypothesis and attach a test.
- **Silent cleaning.** Rows removed without a count, usually the ones that did not fit the story. Fix: log every exclusion with its number and reason at the top.

## Switch or chain

- **Switch to:** [Funnel Analysis](funnel-analysis.md) for step-by-step flow abandonment; [Behavioural Analytics](behavioural-analytics.md) for longitudinal path and cohort patterns.
- **Pairs with:** [Quantitative Survey](quantitative-survey.md), [Funnel & Conversion Metrics](funnel-conversion-metrics.md), [Key Performance Indicators (KPIs)](kpis.md), `scripts/sample_size.py`.

## Source

[AIforPro method article](https://aiforpro.ai/data-analysis-report-prompts/) plus video notes: [data vs findings vs insights](https://www.youtube.com/watch?v=-bn2euyKhJo) — supplies the three-level distinction, the reason raw data should never drive a decision, and the contact-support example that turns a click pattern into an opportunity statement with a business consequence attached.
