# Release Notes

Phase: Implement

Use this when a shipped change has to be communicated to the people who will meet it: "write the release notes for this build", "announce the new export flow", "users don't know the feature exists", "turn this changelog into something readable", "we're staged-rolling — what do we say and when". Open it when a support or sales question is really a documentation gap, and when a note is due before a staged rollout widens.

Returns: a user-facing note per release, organised by task, in which every change states what is different, who is affected, what action is required and what is not yet available.

## Procedure

1. **Confirm the build and who can see it.** Version, release date, platforms, rollout stage and entitlements. During a staged rollout the audience in the note is the group that has it, not the whole base. → done when the note names its version and the audience for which it is true.

2. **Cut the internal list down to user-visible change.** For each item, what is different for the person using the product, not which service was refactored or which ticket closed. → done when every line answers "what can I now do, or what will I notice."

3. **Write the change and its reason, in the user's terms.** The problem it addresses and the resulting behaviour, with internal names and identifiers removed. A reader who never saw the ticket must be able to tell whether the item affects them. → done when every item has both a what and a why, and no jargon survives.

4. **Group and order by task or area, and open with the one that matters most.** Headings for each group, and a contents list once the note is longer than a screen. → done when the note can be skimmed in one pass and each group is findable by heading.

5. **State required action and transition support.** What stops working, what migrates, what the person must do, and where to get help. → done when every breaking change carries an action or an explicit "no action needed".

6. **State known limitations and what is not in this release.** The "not yet" list, and the rollout caveat with its date. → done when the note identifies current availability and limitations without disclosing internal plans or unannounced dates.

7. **Add a visual and a route to detail.** A before-and-after, a short clip or an annotated screenshot for each substantial change, with alt text, and a link to the documentation for the depth the note leaves out. → done when each major item has an image or a documentation link, and every image has alt text.

8. **Invite one response and name where it goes.** One or two specific questions, the channel, and what will happen with the answers. Where the previous note asked for feedback, say what came back and what was done with it. → done when the note ends with a route into the feedback loop rather than a generic invitation.

9. **Check every claim against the released build.** Each "now you can" is exercised on the version being announced, in the audience receiving the note. → done when the claims are verified against the build and anything unverified is removed rather than softened.

## Output

### Worked example · editorial simulation

**Web 4.3 · 12 June 2026 · Team accounts with the new report menu**

### Download selected rows

You can now choose rows before downloading a report, so you can share a subset without editing a second file. Select the rows, open Download and choose Selected rows. Existing scheduled reports continue unchanged.

This update is rolling out on the web. If you still see the previous menu, you can download the full report as usual. Selected rows are unavailable on mobile in this release.

For details open Help → Reports → Download options. Did the file contain the rows you expected? Send the report type through Help → Feedback. The reporting team reviews replies weekly.

**Editorial check outside the note.** Verify both web menus, the help path and scheduled reports on the released build. Withhold any claim that cannot be checked. Keep internal mobile dates out of the note.

Acceptable when a reader can decide in one pass whether the release affects them and what to do about it. A changelog of internal items is not acceptable.

## Rules

- Describe only what is in the released build, for the audience that has it.
- Keep internal names, ticket identifiers and unreleased plans out of the note.
- Give every change a consequence for the user; "improved performance" alone says nothing.
- During a staged rollout, say who has the change and who does not yet.
- Required actions and known limitations belong in the note, not in a follow-up.
- Put the version and the date on the note; without them it cannot be trusted later.

## Failure modes

- **Changelog dump.** "Fixed bug, improved performance, misc updates" with no user consequence. Fix: rewrite each line as a change in behaviour.
- **Technical where it does not matter, vague where it does.** Stack detail in place of value. Fix: lead with the user problem, link out to the technical depth.
- **Universal claim during a staged rollout.** The note reads as if everyone has the change. Fix: name the stage and date, and split the wording by audience.
- **Wall of text.** No headings, no contents, nothing findable, so nothing is read. Fix: group by task and add headings before adding sentences.
- **Interrupting the work.** An in-product announcement that blocks the task the person came to do. Fix: deliver at a task boundary, and make it dismissible.

## Switch or chain

- **Switch to:** [Version Control & Change Logs](version-control-change-logs.md) for internal design-file and spec diffs; [Post-Launch Retrospective](post-launch-retrospective.md) for evaluating whether the release achieved its outcome.
- **Pairs with:** [Version Control & Change Logs](version-control-change-logs.md), [UX Writing](ux-writing.md), [Adoption Metrics](adoption-metrics.md).

## Source

[AIforPro method article](https://aiforpro.ai/release-notes-prompts/). Video note: [writing release notes](https://www.youtube.com/watch?v=hqDdDN1Iew0) — supplies the failure of over-technical, unscannable notes, the skim test, per-platform filtering, the value statement per change, images and documentation links, and the cost of an in-app announcement that interrupts work.
