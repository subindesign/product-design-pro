# Version Control & Change Logs

Phase: Prototype

Use this when the question is what actually changed between two states of an interface and nobody can answer it precisely: "what changed since the last release", "which file is the reference", "the build doesn't match the design", "why did this component change", "write the changelog entry for handoff", or a developer working from a screenshot of unknown age. Also when one design-system change reaches several squads and each of them will ask the same question.

Returns: a dated change record for one version — the baseline, itemised behaviour changes with what, why and who, a breaking/additive/cosmetic class per row, a migration and reversal for every breaking row, and the consumer actions that follow from it.

## Procedure

1. **Fix the artefact, the baseline and the consumers.** Name the file, flow or component, the exact baseline version and date it is compared against, and the people who consume the record. If no baseline is supplied, ask for one; never take the newest file and call it the baseline. → done when the header cites one baseline another person can re-open, and the consumer list is closed.
2. **Write changes as behaviours, not pixels.** Record the before state, the after state and the trigger that produces each. A dismiss gesture that now keeps the draft is a behaviour change; a two-pixel padding shift is not. → done when every row can be retested by someone who never opened the design file.
3. **Classify by what it costs a consumer.** `breaking` when an existing flow, test, contract or documented behaviour stops holding; `additive` when a new state appears and nothing existing changes; `cosmetic` when only appearance moves. → done when every row carries one class and every breaking row names the consumer it breaks.
4. **Give every breaking row a migration and a reversal.** State the step the consumer must take and the route back if it fails — restore the previous version, flag off, re-merge. Where the platform cannot undo the action, say so and cite the restore point instead. → done when no breaking row lacks both.
5. **Resolve divergence against the reference before recording it.** When the working copy has drifted, list the conflicts one by one, choose the reference or the branch for each with a reason, and confirm the set in one pass. → done when every conflict has a chosen side and a reason, and none was settled by whichever file was open last.
6. **Write the entry in the consumer's language.** Date, author, version, what changed, why (test result, bug, decision), who is affected, implementation note. Replace internal shorthand with the label the interface actually shows. → done when a reader who missed the discussion can act without a follow-up question.
7. **Propagate to the consumers you listed.** For each, name the action: test to rewrite, ticket to open, doc line to change, note to add to release copy. → done when every consumer from step 1 has a named action or an explicit `no action` with a reason.
8. **Check the record against the artefact once.** Re-open the version history, find the merge or release point, compare it with the entry. → done when version and date match the checkpoint and any mismatch is corrected before sharing.

## Output

```md
**Artefact:** … · **Baseline:** v2.0.0 (YYYY-MM-DD, file ref) · **Version:** v2.1.0 · **Author:** … · **Consumers:** design · engineering · QA · support

| # | Before → after | Trigger | Class | Breaks | Migration | Reversal |
|---|---|---|---|---|---|---|
| 1 | Dismiss cleared the draft → dismiss keeps it | Close, Back, Escape | breaking | QA draft-recovery tests | rewrite the three tests | restore v2.0.0 |

**Why:** one line of evidence per row — test round, bug reference, decision record.
**Consumer actions:** consumer · action · owner.
```

Acceptable means a developer can implement from the record without opening the design file, and QA can rewrite the failing test from the same row. Prose beyond two lines per breaking change means the table is carrying too little.

## Rules

- Date and attribute every entry; an undated record cannot be diffed against anything later.
- Keep the observation and the reason in separate columns — the reason is never visible in the artefact and must be quoted from its source.
- A new version supersedes the old one; the old one stays retrievable and is never overwritten in place.
- A screenshot diff supplements the record and never replaces it: it misses focus order, screen-reader output, timing and state.
- Any action that cannot be undone names its restore point in the same entry.
- Stop at the record. Whether the change should ship is a review decision, not a changelog line.

## Failure modes

- **Changelog as memory.** "It was discussed in the thread" instead of an entry. Fix: one entry per version, written before handoff, with the thread cited as evidence only.
- **Pixel diff sold as a change list.** Spacing and colour documented while a reversed dismiss behaviour goes unrecorded. Fix: enumerate behaviours and states first, visual deltas second.
- **Baseline moved silently.** The reference file is edited in place and the previous state is unrecoverable. Fix: new version, old one archived and citable.
- **Breaking change with no consumer.** A component contract shifts and QA keeps testing the old behaviour. Fix: every breaking row names its consumer and action, or the record is unfinished.
- **Tooling before habit.** An elaborate changelog setup nobody updates. Fix: one shared document plus the version history the tool already keeps; automate only after the habit exists.

## Switch or chain

- **Switch to:** [Release Notes](release-notes.md) for user-facing launch communication; [Design Rationale](design-rationale.md) for explaining why a contested decision was made.
- **Pairs with:** [Design Rationale](design-rationale.md), [Developer Handoff Checklist](developer-handoff.md), [Release Notes](release-notes.md).

## Source

[AIforPro method article](https://aiforpro.ai/version-control-change-logs-prompts/) plus video notes: [version control systems](https://www.youtube.com/watch?v=2ReR1YJrNOM) — supplies the repository-as-history model (who changed what, when and why) and revert-to-an-earlier-state as the reason the practice exists; [branching in Figma](https://www.youtube.com/watch?v=tbNCGEC2G1E) — supplies the branch-and-review cycle, conflict resolution before merge, the review description surfacing in version history, and the warning that a merge cannot be undone while a prior version can be restored at its checkpoint.
