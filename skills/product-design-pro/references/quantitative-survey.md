# Quantitative Survey

Phase: Empathise

Use this when a decision needs a number rather than another anecdote: "how many users hit this", "what share would pay for it", "is this worth building", "did satisfaction move after the release", "which segment is worst affected", or when someone wants to generalise a handful of interviews to the whole customer base.

Returns: a fielded questionnaire with its sampling frame, a per-item distribution table carrying denominators and segment cuts, and a plain statement of what the data cannot support.

## Procedure

1. **State the decision and the quantity.** A survey answers how much and how many; if the ask is why something happens, or how to fix it, the instrument is wrong and qualitative work comes first. → done when one sentence names the decision, the population and the quantity to be estimated.

2. **Fix the population, the frame and the channel, and name the bias each introduces.** An in-app intercept reaches current users only, a panel reaches people who answer surveys, a customer list reaches people who have not yet left. → done when the frame and its known exclusions are written above the questionnaire.

3. **Draft one concept per item, neutral wording, balanced scale.** No double-barrelled stems, no valence smuggled into the question, five- to seven-point scales with labelled ends, and an explicit do-not-know or not-applicable option so that a non-answer is not read as a zero. → done when no item carries two concepts or a leading valence, and every item has an opt-out.

4. **Anchor recall to a dated window.** Ask about the last specific instance inside a stated period rather than about habits in general; loose recall returns an average of what people wish were true. → done when each behavioural item names the event and the window.

5. **Write the analysis plan, and the sample each segment needs, before launch.** The smallest cell you intend to report sets the sample size; thirty to fifty respondents per key variable is the working floor, and a convenience sample cannot establish prevalence however large it gets. → done when every planned cut names its variable, its expected n, and the result that would change the decision.

6. **Pilot on people outside the team, then revise.** A pilot answers three questions: whether each item was understood as intended, whether an option is missing, and how long completion really takes. → done when each item has been answered by a non-author and every misreading is rewritten rather than explained away.

7. **Analyse within the limits of the design, and check response quality first.** Flag straight-lining, speeding, the drop-off point and item non-response, then report distribution, n and denominator per figure, keep skipped distinct from zero, treat a correlation as a correlation, and compare two waves only where the constructs and the wording match. → done when every figure carries its n, question number and fielding date, and no causal verb appears.

8. **Convert to a decision and name the qualitative follow-up.** Attach the evidence field to each recommendation and state which open question a small number of interviews would settle. → done when each recommendation has its supporting item and segment, and the follow-up that would explain it.

## Output

### Worked example · editorial simulation

**Do returning readers find saved items easier to retrieve?** In-app invitation on 7 June 2026 to readers active that week. Pilot wording with two non-sample readers. One complete response per reader, 100 valid, two incomplete excluded.

“How easy was it to find your saved item between 1 and 7 June?” Five points from very difficult to very easy. Offer “did not try” outside the scale.

|Group|Counts at 1 / 2 / 3 / 4 / 5|Mean|
|---|---|---|
|New, 40|2 / 6 / 12 / 10 / 10|3.50|
|Returning, 60|0 / 4 / 6 / 20 / 30|4.27|
|All, 100|2 / 10 / 18 / 30 / 40|3.96|

Returning readers rate it higher in this sample. No earlier segment data support a change claim. Invite low scorers to demonstrate retrieval before revising the label. Inactive readers are absent.

Acceptable when every figure is traceable to a question number and a date. Reject any percentage without a base, and any causal sentence attached to cross-sectional data.

## Rules

- Reconcile the total with the segment counts and means. State any weights, missing responses and rounding. A pooled baseline alone cannot establish which segment changed.

- Quote the wording as fielded, never a paraphrase; keep each questionnaire version with its fielding dates.
- Put n and the denominator on every figure; a proportion with no base is not a finding.
- Skipped, do-not-know and zero are different values and stay different in the analysis.
- Correlation is not causation, and one wave cannot show a trend.
- A convenience sample describes itself; state the frame wherever a result is reused.
- Report non-response alongside completions, because who did not answer is part of the result.

## Failure modes

- **Leading or double-barrelled items.** "How useful and easy was the new dashboard?" produces a number that cannot be interpreted. Fix: split the item, strip the valence, pretest the wording.
- **Questionnaire before analysis plan.** Data arrives and nobody knows what would have counted as an answer. Fix: write the cuts and the decision threshold before launch.
- **Survey in place of talking to people.** Percentages give the size of a problem and never its mechanism. Fix: pair every headline result with the qualitative question that explains it.
- **Convenience sample sold as the market.** A poll of the newsletter list becomes "customers want". Fix: print the frame on the output and qualify every generalisation to it.
- **Percentages with no base.** "Forty per cent struggle" computed on fifteen respondents. Fix: attach n, denominator, wording and date to every figure.

## Switch or chain

- **Switch to:** [User Interview](user-interview.md) when you do not yet know the right questions or causes; [Post-Test Usability Surveys](post-test-surveys.md) when capturing quick post-task ratings inside a usability session.
- **Pairs with:** [Data Analysis Report](data-analysis-report.md), [KANO Model](kano-model.md), [Pilot Testing](pilot-testing.md), `scripts/sample_size.py`.

## Source

[AIforPro method article](https://aiforpro.ai/quantitative-survey-prompts/) plus video notes: [qualitative versus quantitative research](https://www.youtube.com/watch?v=qvpitkHcIGk) — supplies the division of labour between why and how much, and the replicate-or-not test for what a result is allowed to support.
