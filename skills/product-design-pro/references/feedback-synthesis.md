# Feedback Synthesis

Phase: Test

Use this when the sources disagree and someone has to say what is true: "support says the flow is broken, the test said it was fine", "we have two hundred survey comments and six session recordings", "the exec wants the top three themes by Friday", "satisfaction went up but the tickets got worse". Also when a round of testing is finished and the notes need to become decisions rather than a transcript.

Returns: a dated evidence table carrying source, segment and kind for every item, themes with counts, denominators, dissent and confidence, and one triaged next check per theme.

## Procedure

1. **Fix the question and the corpus.** Which sources, which date range, which sessions and segments, and what is missing from the set; record the gap before reading, not after. → done when the corpus list shows a count and a date range per source and names what was excluded.
2. **Normalise before counting.** One event, one task, one version, one segment per item; duplicates of the same event collapse into one row carrying a count, and the channel stays attached because each channel selects a different population. → done when every item carries source, date, task and segment.
3. **Keep four kinds of evidence in four fields:** what people said, what they did, what they expected, and what the numbers show. → done when no stated preference sits in an observed field and no number sits in a quote field.
4. **Triage every item as act, persuade or clarify.** Act: the evidence and the fix agree. Persuade: the feedback contradicts the design intent or you disagree with it, so a case is needed before acting. Clarify: unintelligible, missing context, or a request that needs a question first. → done when nothing is untriaged and every clarify item has the question it needs.
5. **Cluster by task and job stage, not by department.** Name each theme after the user's goal and write what belongs in it and what does not. → done when each theme has a definition and a member list.
6. **Search for the evidence against each theme.** Look for the participants and sources that contradict it, and keep the dissent visible rather than averaging it into the theme. → done when every theme records its counter-examples or states that none were found.
7. **Size each theme with its denominator, and keep the critical single case beside the frequent one.** A one-off failure that loses data or blocks a payment is not a minor theme. → done when each theme shows participants out of total per source, and one-off critical items are flagged.
8. **Convert each theme into an insight and a next check.** The form is "we heard X, which means Y", with the confidence, the observation that is still missing, and the check that would settle it. → done when every theme ends in a dated next check with an owner.

## Output

### Worked example · editorial simulation

**Can new admins tell whether import finished?** Build 12, 1–7 June 2026. No event logs for retries.

|Source and task|Evidence and disagreement|Confidence and action|
|---|---|---|
|Six first-import sessions S1–S6|Four expected a receipt and reopened the file list. S5 noticed the existing banner. S6 made no comment.|Medium. Clarify what participants looked for in the list.|
|Support queue Q1, same period|Seven of 30 tickets mention missing import status. Two reference the same job, leaving six jobs. Customer overlap unknown.|Medium. Act on missing job identifiers in the history.|

The shared theme is completion visibility. Keep ticket and session counts separate. On 10 June the research lead will test locating the last job without reopening the file. Escalate any verified duplicate import separately.

Acceptable when a reader can trace any theme back to the items that produced it and see the evidence that argues against it.

## Rules

- Never pool counts across channels as one sample. A survey, a support queue and six sessions have different selection effects and different denominators.
- Said and did stay separate. A stated preference does not become an observed behaviour by repetition.
- A theme keeps its dissent. Removing the participant who disagreed is how synthesis turns into advocacy.
- Frequency ranks work; it does not rank harm. Critical single cases stay in the output whatever their count.
- Every theme ends in a next check with a date and an owner, or it is a note rather than a finding.
- Date the corpus and keep the source reference on every row so the synthesis can be re-audited.

## Failure modes

- **Summarising too early.** The first three notes become the themes and the rest is read as confirmation. Fix: read the whole corpus, then cluster; the item table keeps every row visible.
- **One big sample of everything.** Ticket counts added to interview counts and reported as a total. Fix: keep the source and the denominator on each row, and report themes per source.
- **Frequency-only ranking.** The loudest annoyance tops the list and the rare blocker falls off it. Fix: flag critical one-off items and carry them regardless of count.
- **Themes too broad to act on.** "Usability" or "trust" as a theme, with no task attached. Fix: name the theme after the goal and the step where it breaks.
- **The clarify pile abandoned.** Unclear feedback is filed and never asked about. Fix: each clarify item carries the specific question and the person to ask.

## Switch or chain

- **Switch to:** [Affinity Mapping](affinity-mapping.md) when starting from one unclustered pile of interview notes; [Continuous Feedback Loop](continuous-feedback-loop.md) when setting up an ongoing intake-to-release workflow.
- **Pairs with:** [Pain Point Analysis](pain-point-analysis.md), [Theme Clustering](theme-clustering.md), [Prioritised Fixes (UX Debt)](prioritised-fixes.md).

## Source

[AIforPro method article](https://aiforpro.ai/feedback-synthesis-prompts/) plus video notes: [empathy mapping and the says/thinks/does/feels split](https://www.youtube.com/watch?v=9HwpR3Njq00) — the four quadrants as a way to keep stated, believed, done and felt evidence apart, and diverge-then-converge as the clustering discipline; [sorting feedback into act, persuade and clarify](https://www.youtube.com/watch?v=AS6-2YJ3PQg) — the triage categories and the case-building step for feedback you disagree with.
