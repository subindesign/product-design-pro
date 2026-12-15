# Pilot Testing

Phase: Test

Use this when a study is about to run and has never been run: "we're testing tomorrow", "check the script works", "the prototype links might be broken", "run a practice session first", "do these tasks make sense", "we've never done this remotely before", or a plan where the task wording, the recording and the timing all exist only on paper.

Returns: a readiness record — the protocol as it was run, every defect with the moment it appeared and the repair, a go/no-go decision per item, and a statement of what changed between the pilot and the main study.

## Procedure

1. **Write the protocol as it will actually run.** Intro script, consent and recording request, think-aloud instruction, task prompts, probes, breaks, closing questions, and who does what. → done when the protocol is one runnable document with the intro in full, and nothing is left to be decided on the day.
2. **Recruit one or two participants from outside the design work.** A colleague from another team or a recruited proxy who has not seen the script and does not know the hypotheses, and record how close each one is to the project. → done when every pilot participant's distance from the project is written down.
3. **Rehearse the intro, not just the tasks.** Purpose ("we are testing the design, not you"), voluntary participation and the right to stop, think-aloud with a worked example, note-taking and quietness, occasional intervention, and consent for audio, screen and camera. → done when the intro has been delivered end to end and every consent item was said and acknowledged.
4. **Run it exactly as the real session will run.** Same tool, same device, same environment, same moderator, no shortcuts and no helpful explanations invented on the spot. → done when the run used the production setup and every deviation is logged with its reason.
5. **Watch the moderator as closely as the participant.** Note where you intervened, rephrased a task, answered a question the design should have answered, or filled a silence the participant needed. → done when every intervention is logged with its timestamp and the prompt that caused it.
6. **Log each defect at the moment it appears.** A task read two ways, a broken prototype link, a missing state, a transition where the participant lost the thread, a recording or note-taking failure. → done when every defect has a timestamp, the step, and whether it belonged to the participant, the prototype or the moderator.
7. **Repair, then re-run the changed part.** Fix the wording, relink the prototype, add the state, then run that segment again with the same participant or a second pilot. A repair that was not re-run is a hope. → done when every defect is `fixed and re-run`, `accepted with reason` or `open`, and none is left unclassified.
8. **Decide readiness per item and freeze the protocol.** Go or no-go for script clarity, task realism, prototype integrity, recording, timing and analysis consistency; then state the protocol version and what changed from the pilot. → done when the go/no-go list is complete and each session in the main study can be traced to a protocol version.

## Output

### Worked example · editorial simulation

**Pilot · booking web build 7, 6 June 2026.** Two rehearsal participants. Protocol v2 uses the same moderator, remote setup and capture sheet planned for the main study.

Opening — “We are testing the booking flow. You can stop at any time. May we record your screen and voice? Tell us what you are looking for as you go.” Rehearse think-aloud and explain note-taking before starting.

|Moment|Defect and evidence|Repair and readiness|
|---|---|---|
|P1, 03:10|“Use Edit” gave away the path, transcript T1|Change to “You now need Friday instead.” P2 completed the rehearsal without a hint. Go for wording.|
|P2, 05:04|Screen recording stopped during confirmation, log L2|Restore capture and rerun the full path. No-go pending review.|

Move to v3. Keep pilot responses separate from main data. Retain or erase recordings under the agreed consent terms. Launch only after capture and scoring have been rehearsed successfully.

Acceptable when the main study can be run from the record by someone else, and every change between pilot and study is visible with its reason.

## Rules

- Keep pilot data separate from main-study results when the protocol changes. Document retention and disposal under the agreed consent terms.

- A pilot is the real session with a rehearsal participant whose consent covers the pilot: same setup, same script, same moderator behaviour.
- Change the protocol between runs, never mid-run, and record which version each session used.
- Pilot data does not join the main sample when the protocol changed. If it must, say which version produced it.
- Internal participants are a bias, not a disqualification: state their distance from the project and treat their reactions as a check on the instrument rather than evidence about users.
- Consent, recording and the right to stop are rehearsed, not assumed; the pilot is where that wording gets tested.
- Stop repairing when the remaining defects are about the product rather than the study — a pilot that keeps finding usability problems has become a usability test.

## Failure modes

- **Skipped pilot.** Straight to booked participants with an untested script. Fix: one session with a proxy before any real participant is scheduled.
- **Performance, not rehearsal.** A casual run with ad-libbed tasks and a moderator who helps. Fix: run it exactly as the study will run and log every deviation.
- **Repair without re-check.** The task reworded and assumed to be clear. Fix: re-run the changed segment and record the result.
- **Silent protocol change.** The script edited after the pilot and both rounds pooled into one sample. Fix: version the protocol and state the version behind every session.
- **Proxy treated as a user.** A colleague's confusion reported as a usability finding. Fix: log it as an instrument defect unless a real participant reproduces it.

## Switch or chain

- **Switch to:** [Usability Testing](usability-testing.md) for executing the full study once the script is verified; [Retesting Criteria](retesting-criteria.md) when checking whether a shipped fix resolved a known bug.
- **Pairs with:** [Usability Testing](usability-testing.md), [Tree Testing](tree-testing.md), [Quantitative Survey](quantitative-survey.md).

## Source

[AIforPro method article](https://aiforpro.ai/pilot-testing-prompts/) plus video notes: [introducing the participant](https://www.youtube.com/watch?v=bcfqmx2hnUQ) — supplies the intro as a rehearsable script: the session framed as testing the design rather than the person, voluntary participation and the right to stop, think-aloud with worked examples, disclosure of note-taking and occasional intervention, and recording consent across audio, screen and camera.
