# Behavioural Analytics

Phase: Implement

Use this when a live product's numbers need explaining: "where do people drop off", "why is nobody using this feature", "what are users actually doing in this flow", "can we see whether anyone found the new navigation", "the dashboard says engagement is up but we don't know why". Open it when an aggregate rate is presented as a description of behaviour and someone has to say what the behaviour was.

Returns: ordered behaviour paths per comparable segment with the deviation, the qualitative signal, and a hypothesis with the check that would refute it.

## Procedure

1. **Write the question as a behaviour with a comparison.** Who, does what, in which flow, compared with whom, and which decision it informs. "Is the new navigation working" is not answerable; "do returning users reach settings by the drawer rather than search, compared with six weeks ago" is. → done when the question has an actor, an action, a comparison group and a decision.

2. **Define the event that means the job was done, and name the counts you will not report.** The completed journey is the signal; button taps, page views and dwell time are context at best. → done when each metric's event is named and the vanity counts are excluded in writing.

3. **Specify the instrumentation before querying.** Event name, trigger moment, allowed properties, identity rule, and the data that must never be captured — typed content, message bodies, anything personal. → done when a reviewer can check the spec against the live event stream and see it firing where it claims.

4. **Baseline against comparable peers, not the global average.** Same entry route, same device class, same tenure or plan. The comparison is what turns a number into a deviation; a blended average hides the cohort that behaves differently. → done when every segment carries its own baseline and its deviation.

5. **Read the ordered path, not the single event.** Look for retries, loops back to an earlier step, dead ends, long pauses before an action, and exits straight after a confirmation. Compare volume, frequency and sequence against the peer baseline. → done when each pattern is written as an ordered path with the steps named.

6. **Get the why from a different source.** Session replay, an interview, a short in-flow question, a support contact reason. Behaviour shows what happened; only an attitudinal source says why, and a path alone cannot. → done when each pattern has at least one qualitative source attached or is labelled cause unknown.

7. **State the pattern as a hypothesis with a predicted difference.** What would change, in which metric or observation, and what result would mean the hypothesis is wrong. → done when the hypothesis names the observation that would refute it.

8. **Annotate every instrumentation and release change on the series.** A renamed event, a new flow, a moved button: each breaks comparability, and an unannotated break will be read as a user behaviour change. → done when each chart carries the date and the change that explains any jump.

## Output

### Worked example · editorial simulation

**June, mobile build 9 · first search per account.** Compare the same catalogue and week.

|Path|Pattern|Evidence and alternative explanation|
|---|---|---|
|Filter → edit → no matches → exit|30/100 exited after no match|Replay R2 shows a strict size filter. Stock may also be absent.|
|Filter → edit → matches → exit|8/100 exited after a match|Replay R7 shows an unavailable delivery date.|

Test whether relaxing syntax reduces exits by restoring relevant matches for in-stock items. Fewer exits would support the mechanism. Better relevant matches with unchanged exits would weaken it. If matching itself does not improve, the intervention has not tested the hypothesis. Check inventory and delivery eligibility next.

Acceptable when every pattern is a path with an n, a baseline and a named cause or an explicit unknown. A table of event counts is not behaviour.

## Rules

- Write the prediction and the result that would weaken it separately. State how the current observation changes confidence in the narrow claim. If quantity increased but exits held steady under comparable conditions, the simple shortage explanation loses support. Relevance is a separate hypothesis. Test it with matched tasks and suitable inventory before ruling it out.

- Behaviour only: no motive claimed without an attitudinal source, and no attitudinal claim presented as observation.
- Never collect typed content or personal fields by default; if a property is needed for the question, add it explicitly and say why.
- Compare like with like — window, segment, entry route, build — and state the comparison group in the row.
- Put n beside every rate. A small n is a case, not a pattern.
- Write "cause unknown" rather than a plausible guess; the guess becomes a requirement if it is written down.
- Keep the query and the definition with the output, so the read can be repeated after the next release.

## Failure modes

- **Clicks called behaviour.** A dashboard of event counts with no path and no job. Fix: reconstruct the ordered path to completion, then report.
- **One blended average.** Segments that behave differently are pooled into a figure that describes nobody. Fix: split by entry route and device before reading.
- **Intent inferred from a path.** "They abandoned because they were confused", with no source for the confusion. Fix: label cause unknown, then watch a session or ask.
- **Silent instrumentation change.** A renamed event or a moved control resets the series and is read as a drop. Fix: annotate changes at the point of release and split the series.
- **Ending at the chart.** A pattern with no hypothesis and no next check. Fix: every pattern closes with a refutable claim and the observation that would test it.

## Switch or chain

- **Switch to:** [Funnel Analysis](funnel-analysis.md) when isolating step-by-step drop-off across one ordered flow; [User Interview](user-interview.md) when numbers locate the drop but cannot explain user intent.
- **Pairs with:** [Funnel & Conversion Metrics](funnel-conversion-metrics.md), [Adoption Metrics](adoption-metrics.md), [Data Analysis Report](data-analysis-report.md).

## Source

[AIforPro method article](https://aiforpro.ai/behavioural-analytics-prompts/). Video notes: [attitudinal versus behavioural data](https://www.youtube.com/watch?v=IR9zDLxBWKE) — supplies the what-versus-why split and the hesitation example; [choosing a research method](https://www.youtube.com/watch?v=OtUWbsvCujM) — supplies the limits of analytics for questions of findability and comprehension, which need observed tasks; [user behaviour analytics](https://www.youtube.com/watch?v=j29XwVsMW-s) — supplies baseline-and-deviation logic across volume, frequency and sequence.
