# Heuristic Evaluation

Phase: Test

Use this when a screen or flow needs an expert pass before people are brought in: "critique this flow", "what's wrong with this screen", "review it before we test with users", "audit the dashboard", "is this ready for the demo", "give me a UX review of the checkout", or a design that has had no inspection and is about to be shown to stakeholders as finished.

Returns: an inspection record — one row per finding with its task, step and element, the observation, the heuristic it touches, the predicted user consequence, severity, confidence, and the cheapest check that would confirm or kill it — plus the preferences that are not violations and the states that could not be reached.

## Procedure

1. **Fix the task set before opening the interface.** Two or three core tasks with an entry point, a goal and a start state, drawn from real use rather than from the feature list. → done when each task names its entry screen, goal and starting data, and no task is a tour of features.
2. **Fix the heuristic set at the top of the record.** Nielsen's ten named in full, or the product's own principles where they exist, so every finding cites from a closed list. → done when the header lists the heuristics applied and no finding cites a principle that is not on it.
3. **Walk each task from entry to exit at a user's pace.** At every step record what state is shown, what control was used, what response came back and what the interface assumes the person remembers. → done when every step of every task has an observation, including the steps where nothing went wrong.
4. **Log each finding where it happened.** Task, step, screen, element, and what you saw: "step 3, Apply, no pending state for four seconds". A finding without a location cannot be fixed or re-checked. → done when every finding names task, step, screen and element.
5. **Separate violation from preference.** Ask of every finding whether a person would be blocked, slowed or misled, or whether you would simply have designed it differently. Keep the second list, but out of the violation set. → done when each row is marked `violation` or `preference`, and no preference is dressed as a breach.
6. **Rate severity from consequence, then record confidence.** Blockage, reach (how many people, how often) and recoverability set severity; confidence says whether the finding was observed in the build or predicted from the design. → done when every row carries a severity built from those three inputs plus a confidence value, and no predicted row is worded as observed behaviour.
7. **Synthesise before reporting.** Merge duplicates, re-walk any disputed step to resolve contradictions, and state how many independent evaluators saw the same interface — one reviewer's list is not a consensus. → done when duplicates are merged, contradictions carry a resolution note, and the evaluator count and their domain distance are stated.
8. **Attach a check to every finding.** The cheapest thing that would confirm or kill it: a short task test, session replay, a build observation, a screen-reader pass. Where the design breaks a heuristic on purpose, record the intent and the user testing that will pay for the exception. → done when every row names its next check and every deliberate deviation names the test that justifies it.

## Output

```md
**Scope:** signup → onboarding, steps 1–4 · **Tasks:** create account · resume after error · find saved draft
**Heuristics:** Nielsen's ten, listed in full · **Evaluators:** 3 (2 product, 1 outside the domain) · **Build:** 2026-02-12.3

| # | Task/step | Element | Observation | Heuristic | Consequence | Severity | Confidence | Next check |
|---|---|---|---|---|---|---|---|---|
| H1 | 2 email | Continue | no pressed state; 3.8 s with no feedback | visibility of system status | people tap again, duplicate submissions | high | observed in build | replay 20 sessions |
| H4 | 3 verify | birth date | field arrives pre-filled with today | error prevention | invalid age submitted by default | high | observed in build | short task test |

**Preferences (not violations):** … (kept for the design conversation, not counted)
**Unreached states:** state · why it could not be reached · what to observe next
**Deliberate deviations:** heuristic · intent · test that will justify it
```

Acceptable when each row can be argued from its observation rather than the reviewer's taste, and a reader can tell which findings were seen and which were predicted.

## Rules

- Heuristics are rules of thumb, not laws. A finding is a hypothesis about user cost until a person is observed; say which it is.
- Every finding carries its location and its consequence. A severity number without both is decoration.
- Judge the task, not the screenshot: a clean-looking screen can strand someone at step 3.
- Review the build or prototype you were actually given. If a state cannot be reached, record it `inaccessible` rather than inferring it is missing.
- Report only findings you can point at. Ten heuristics do not entitle you to ten findings.
- Do not present expert prediction as user behaviour. Experts predict; users demonstrate.

## Failure modes

- **Taste dressed as heuristics.** "I would have done this differently" wearing a heuristic's name. Fix: mark it `preference` and drop it from the violation list.
- **Heuristic bingo.** One finding per principle whether or not the interface breaches it. Fix: keep only rows with an observation and a consequence.
- **Screenshot review.** Judging static frames with no task and no state change. Fix: walk the task and record what the interface does between screens.
- **Severity by volume.** The longest list ranked first. Fix: rate on blockage, reach and recoverability.
- **Prediction reported as evidence.** "Users will be confused", with no user in the room. Fix: label it `predicted` and attach the cheapest check.

## Switch or chain

- **Switch to:** [Usability Testing](usability-testing.md) when you need observed user behaviour rather than expert risk identification; [Accessibility QA](accessibility-qa.md) for dedicated WCAG 2.2 keyboard and assistive-tech audits.
- **Pairs with:** [Interface Craft](interface.md), [Prioritised Fixes (UX Debt)](prioritised-fixes.md), [Usability Testing](usability-testing.md), [Accessibility QA](accessibility-qa.md).

## Source

[AIforPro method article](https://aiforpro.ai/heuristic-evaluation-prompts/) plus video notes: [usability heuristics as rules of thumb](https://www.youtube.com/watch?v=6Bw0n6Jvwxk) — supplies the rules-of-thumb framing with its exception test (a design that violates one of the ten needs a lot of user testing), and the reading of status visibility for auditory interfaces, where the status must be available and noticeable even when it arrives as sound.
