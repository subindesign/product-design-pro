# Peer Feedback

Phase: Ideate

Use this when a concept needs critique before it meets users or a stakeholder: "review this before I take it further", "can you get a second opinion on this flow", "run a critique on these screens", "the team has opinions but nothing is landing", "what is wrong with this before I present it". It also fits a review that produced a pile of comments nobody can act on.

Returns: a critique log — each comment typed as observed, preference, question or constraint, anchored to a screen and a version, clustered into themes with reviewer counts, and closed with a decision per theme.

## Procedure

1. **Set the stage before asking for anything.** The objective, the stage, what has been tested and what has not, the known tensions and the decisions still open. → done when a reviewer with no project context can read the brief and know what kind of critique is useful.
2. **Scope the artefact to one or two deliverables.** Name the screens in scope and, where the flow is long, disclose it a segment at a time in task order rather than presenting the whole file at once. → done when each review pass covers one segment with its own question attached.
3. **Ask specific questions instead of an open floor.** Where does the path break; which label misleads; what would you cut; what is missing to finish this task; does this contradict another part of the experience. → done when every request names a region and the kind of answer wanted.
4. **Record who said it and what they saw.** Reviewer role, artefact version, date, and the screen or element referenced; keep at least one reviewer from outside design when the claim is about usability or alignment. → done when no comment in the log is unattributed or version-less, and the reviewer set covers more than one discipline.
5. **Type every comment on entry.** `observed` if it points at a behaviour or a string; `preference` if it is taste, with the reason; `question` if it needs evidence; `constraint` if it is feasibility. Where a comment is evaluative, ask why once and anchor it to a task. → done when each item has a type, a location and one sentence of rationale.
6. **Cluster into themes and count reviewers, not comments.** One person repeating a point five times is one reviewer; five people raising it once is a pattern. → done when each theme states how many distinct reviewers raised it and holds the clearest example.
7. **Decide per theme: accept, defer, test or reject.** Accept means change the design; defer means a trigger and a date; test means it needs user evidence first; reject means a stated reason. → done when every theme carries one decision, an owner, and the evidence that would reopen it.
8. **Send the decisions back to the reviewers.** What changed, what did not, and why — including the comments that were refused. → done when the same reviewers can see their contribution's outcome before the next round.

## Output

### Worked example · editorial simulation

**Invite dialog v6.** Decide which error treatment to build. Ask reviewers to inspect a rejected address and the recovery route.

|ID and reviewer|Type and location|Comment|Disposition|
|---|---|---|---|
|C1 E1 engineering|Observed, address field|Error disappears on edit|Recovery theme, retain until valid|
|C2 E1 engineering|Question, submit|Can an invalid address still submit?|Recovery theme, verify rejection|
|C3 E2 engineering|Constraint, error banner|Server returns field codes|Recovery theme, map codes inline|
|C4 D1 design|Preference, footer|Prefer a shorter label|Copy theme, defer|

Recovery has two reviewers across three comments. Copy has one. Return decisions to E1, E2 and D1. Test correction with an actual invitee before describing any user benefit.

Acceptable when every theme can be traced to named comments, and no peer opinion has been promoted to a user finding.

## Rules

- Use stable reviewer IDs alongside roles. Report reviewer count as unknown if the records cannot distinguish individuals.

- Context precedes critique: objective, stage, what is tested, what is open, what decision is pending.
- Specific questions get specific answers; a general invitation produces general opinions.
- Every comment is typed and located; an untraceable comment is not actionable and does not enter the log.
- Count reviewers rather than repetitions, and keep peer opinion labelled as peer opinion.
- Every theme ends with a decision and an owner, including the rejected ones.
- Progressive disclosure: show one segment at a time, because a whole artefact invites judgement of the parts that are not ready.

## Failure modes

- **Context-free critique.** Reviewers judge polish against a goal nobody stated. Fix: lead with objective, stage and open decisions, then ask.
- **Opinion as evidence.** "This doesn't feel right" becomes a finding with no user behind it. Fix: type it as a preference and route it to a test.
- **Defending instead of listening.** The review turns into a pitch and the useful comments stop. Fix: present, then stop; answer only what blocks a reviewer.
- **Comment dump.** Forty-two notes, no themes, no decision. Fix: cluster to themes with reviewer counts and close each one.
- **No follow-up.** Nothing visibly changes and reviewers stop contributing. Fix: send the decisions and the reasons back before the next round.

## Switch or chain

- **Switch to:** [Heuristic Evaluation](heuristic-evaluation.md) for a structured usability inspection against principles; [Usability Testing](usability-testing.md) when team opinions cannot substitute for watching real users.
- **Pairs with:** [Design Rationale](design-rationale.md), [Presenting Design Alternatives](presenting-design-alternatives.md), [Interface Craft](interface.md).

## Source

[AIforPro method article](https://aiforpro.ai/peer-feedback-prompts/) plus video notes: [getting feedback that is useful](https://www.youtube.com/watch?v=YFCistZV8wY) — supplies the staging rules: state the objectives and decision points, ask specific questions, tie subjective comments back to that objective, and disclose the work a piece at a time.
