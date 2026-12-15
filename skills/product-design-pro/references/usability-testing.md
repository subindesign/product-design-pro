# Usability Testing

Phase: Test

Use this when a flow has to be watched before it ships: "test this prototype with users", "find where people get stuck", "validate the checkout before we build it", "we have the funnel but no idea why people leave". Reach for it when the question is about behaviour on a specific design, not about how many people do something, what they say they prefer, or how a competitor does it.

Returns: a session script with an observable success state per task, a per-attempt evidence table, and issues that each trace to named participants and a recorded behaviour.

## Procedure

1. **Write the research question as a behaviour.** "Can a returning customer change a booking without losing the original slot" is testable; "is it intuitive" is not. → done when each question names an action, an object and a person.
2. **Define success, help and failure before writing the scenario.** Independent completion, assisted completion, failure, and what counts as help — a hint, a restated task, a pointer at the screen. → done when every task has one end state per participant and the help rule is written down.
3. **Write neutral scenarios in the participant's words.** The goal and the constraint, with no interface nouns, no step order and no evaluative adjectives. → done when no scenario names a control, a label, a menu or a sequence.
4. **Recruit for the behaviour, not the demographic.** People who actually do the job, spread across experience and device; the article's working range is five to eight participants per round, which buys coverage of a flow rather than statistical power. → done when each participant has a stated reason for inclusion and the round's limits are recorded.
5. **Script the session.** Consent and recording, a warm-up, the think-aloud instruction, the task order, neutral probes, and the rule that the facilitator does not teach the interface. → done when the script carries no evaluative wording and every planned probe asks what the participant is doing, expecting or looking for.
6. **Record each attempt as it happens.** Outcome, path taken, time on task, first action, quotes, help given. → done when every attempt has an outcome and a path, and silence is never recorded as success.
7. **Probe after the attempt, not during it.** Ask what they expected to happen, what they read, and what they would have done next; keep the question open and the interpretation out of the room. → done when each probed moment holds the participant's own explanation in their words.
8. **Separate observation from interpretation, then count across participants.** Findings cite who did what on which task; six participants give six cases, not a percentage of a population. → done when no finding is written as a rate and every finding names its participants and task.
9. **Turn findings into issues with a next check.** Each issue carries the observation, the task, the participants affected, a severity and the retest that would close it. → done when every issue traces to evidence and the follow-up question is named.

## Output

### Worked example · editorial simulation

**Moderator script · move a class to Friday.** Confirm consent and recording preferences. “You can stop at any time. We are trying the service. You have a class on Wednesday but can now attend only on Friday. Show what you would do.” Ask “What did you expect next?” after the attempt.

Success requires one Friday booking and no Wednesday booking. A pointer counts as assistance. For planning only, leave the observation sheet empty until sessions run. The following rows illustrate a completed round.

|Participant|First action and outcome|Evidence|
|---|---|---|
|P1|Opened schedule, unaided, 48 s|R1 shows one Friday entry|
|P2|Opened new class, assisted, 92 s|R2 needed a pointer to existing bookings|

P2’s route risked a second booking. Test access to Change from the schedule. Cancellation was outside the session.

Acceptable when a reader can tell, for every issue, who hit it, on which task, and what they did instead.

## Rules

- Observation first. A quote or a behaviour is evidence; a facilitator's summary of it is not.
- Nothing in the scenario names the interface, the step order or the expected answer.
- Help converts an attempt from independent to assisted. Never record an assisted success as a success.
- Keep the round small and the record complete: five to eight participants, three to five core flows, and counts of participants and tasks rather than percentages, each with its denominator.
- Date every session and keep the recording or notes it came from; an undated finding cannot be rechecked.
- Stop at evidence. An issue that no one demonstrated is a hypothesis, and is labelled as one.

## Failure modes

- **Leading the participant.** "Did you see the button at the top?" installs the answer. Fix: neutral probes only — what are you looking for, what did you expect, what would you do next.
- **Too many tasks.** The later ones get a tired participant and produce noise. Fix: three to five core flows per round, and a second round for the rest.
- **A test plan delivered as findings.** The script, the tasks and the participant list handed over with no observations. Fix: for a planning request return the runnable script and blank observation sheet. Findings require actual per-attempt outcomes.
- **Percentages from a handful.** A failure rate quoted from six people. Fix: report the count and the task; state that the round describes the flow, not the population.
- **Transcript instead of synthesis.** Every quote kept and nothing grouped. Fix: cluster into issues, keep one representative quote per issue, and mark the rest as supporting.

## Switch or chain

- **Switch to:** [Heuristic Evaluation](heuristic-evaluation.md) for a fast expert pass before recruiting people; [Tree Testing](tree-testing.md) for pure navigation findability without visual layout.
- **Pairs with:** [Pilot Testing](pilot-testing.md), [Task Completion Rate](task-completion-rate.md), [System Usability Scale (SUS) Score](sus-score.md), [Prioritised Fixes (UX Debt)](prioritised-fixes.md).

## Source

[AIforPro method article](https://aiforpro.ai/usability-testing-prompts/) plus video notes: [what usability testing is for](https://www.youtube.com/watch?v=n8MnoJyl3W4) — the facilitator-and-participant shape of a session, and the framing of testing as finding where people get stuck and where the design can improve rather than confirming that it works.
