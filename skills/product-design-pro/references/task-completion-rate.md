# Task Completion Rate

Phase: Test

Use this when the request needs a count of how many people actually finished a task: "what's our task completion rate", "did the redesign improve completion", "how many users get through onboarding", "can we put a number on this test", "benchmark this flow before and after". Open it too when someone quotes a "completion rate" from an analytics dashboard for a task that can be reached several ways — that figure measures a different thing and cannot be compared with a test result.

Returns: a per-task table of eligible attempts, outcome classes and an unassisted completion rate, plus the rule set and version that produced it.

## Procedure

1. **Fix the task and its success criterion before any attempt.** Write one sentence naming the observable end state: a screen reached, a record that persists, a receipt the user can see. Ask for the task wording if it is missing; never infer it from a screen name. Reaching a confirmation screen is not the same as the booking being recorded. → done when the criterion could be checked from a recording without asking the participant what they thought.

2. **Decide where the number can come from.** A linear flow with a fixed sequence — checkout, a booking, an upload — can be counted from analytics, when entry reliably establishes intent and help is observable. Otherwise report path conversion separately. A task with several valid routes, such as finding an article or a setting, cannot: analytics sees a path, not a goal, and has no denominator. That task needs a study. → done when the source of the number is named and its limitation is written beside it.

3. **Write the rule set, date it, and freeze it.** Eligible attempts, time limit, whether help counts as success, whether retries count separately, what counts as complete, and what is excluded — invalid sessions such as a lab outage before the task began. Keep product crashes and genuine comprehension failures in eligible attempts. → done when the rule set is dated and nothing in it changes after the first observation; a later change is a new version of the measure, not an edit.

4. **Classify every attempt while watching, one row each.** `completed unassisted`, `completed with assistance`, `failed`, `abandoned`, or `excluded` with the reason. Record the step where it stopped. → done when every attempt has a class, a step and a one-line observation.

5. **Compute per task over the eligible denominator, and publish counts next to the rate.** Eight of ten unassisted is 80%; the one assisted and the one abandoned stay visible in the same row. → done when the artefact shows numerator, denominator, the excluded list and the rate; a bare percentage is not done.

6. **Read the failures as clusters, not anecdotes.** Group by step, then by what people did: misread the field, could not find the control, entered data the field rejected, gave up at the same label. → done when each cluster names the step, the participants, the observation and a candidate cause.

7. **Match the claim to the sample.** With a handful of participants in a qualitative study, report individual outcomes and quote the failure story; do not publish an average or a rate as if it estimated all users. A rate meant to represent the population needs a quantitative design sized for it. → done when the wording of the finding — "one of five participants" versus "80% of ten attempts" — is consistent with how the data were collected.

8. **Re-baseline before comparing.** Same task, same rules, same criterion, same device and segment, or the difference is not attributable to the design. → done when the two runs differ only in the design under test, and every other change is listed as a confound.

## Output

### Worked example · editorial simulation

**Rule T2 · frozen 3 June 2026.** A successful attempt ends with a saved address within three minutes. Count the first attempt per person. A moderator hint counts as help. Exclude one lab outage before the task appeared.

|Task|Unaided|Assisted|Failed|Abandoned|Eligible|
|---|---|---|---|---|---|
|Save address|9|2|1|0|12|

Nine of twelve finished unaided (75% in this round). Eleven of twelve finished including help. A4 crashed on Save and remains a failure. A5 and A9 needed a postcode hint. Investigate the crash first, then test field guidance. This small round cannot establish the population completion rate.

Acceptable output names the excluded cases and the step of failure. A rate with no denominator, or one with no failure location, is not acceptable.

## Rules

- Keep abandonments and assistance in the record; the rate is computed over eligible attempts, not over the ones that finished.
- Report counts with every percentage, and put the sample size in the same sentence.
- One success criterion per task, written before the test and unchanged during it.
- An empty or zero denominator is reported as "no eligible attempts", never as 0%.
- Compare versions only under identical rules; a changed rule creates a new baseline.
- A number from a qualitative study describes those participants, not the population.

## Failure modes

- **Drifting criterion.** Success is redefined mid-test after watching a participant struggle. Fix: version the criterion and log the deviation as a data-quality note.
- **Assistance absorbed into success.** A participant who was guided is quietly counted as a completion. Fix: keep the assisted class and report both figures.
- **Percentage without a base.** "Completion is 60%" with no denominator and no exclusions. Fix: counts first, rate second.
- **Analytics rate applied to a multi-route task.** A funnel figure is quoted for a task people reach several ways. Fix: use a study task, or state that the figure covers only the linear path.
- **Dropped failures.** Technical failures and misread tasks are deleted rather than classified, inflating the rate. Fix: count failures caused by the product. Exclude only invalid attempts under the frozen rule, with counts and reasons.

## Switch or chain

- **Switch to:** [Usability Testing](usability-testing.md) for planning and moderating sessions that uncover why tasks fail; [System Usability Scale (SUS) Score](sus-score.md) for perceived whole-system usability.
- **Pairs with:** [Usability Testing](usability-testing.md), [System Usability Scale (SUS) Score](sus-score.md), [Post-Test Usability Surveys](post-test-surveys.md), `scripts/sample_size.py`.

## Source

[AIforPro method article](https://aiforpro.ai/task-completion-rate-prompts/). Video notes from the embedded NN/g talks: [completion versus success rate](https://www.youtube.com/watch?v=WuTNcR09Qm0) — supplies the analytics-versus-test split by whether the flow is linear; [metrics inside qualitative studies](https://www.youtube.com/watch?v=aORI0IzMpYo) — supplies the rule that individual values, not aggregated statistics, are reported from a small qualitative sample.
