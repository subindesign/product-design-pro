# Accessibility QA

Phase: Implement

Use this when a built interface needs accessibility verification: "is this accessible", "we need a WCAG check before release", "a screen reader user can't finish checkout", "audit this flow", "did the new component break keyboard navigation", "our scanner gives 90, are we fine". Open it when a support ticket or a user report describes a barrier, and when a component is about to be reused across screens.

Returns: a barrier report in which each row names the blocked task, the input mode or assistive technology, the criterion it fails, the evidence, the fix and the retest.

## Procedure

1. **Scope one task in one flow, and name the environment.** Standard version (WCAG 2.2), the flow and task in scope, the platforms, the assistive technologies, the build under test, browser and OS versions, and zoom levels. → done when the report header fixes all of these and another person could reproduce the run.

2. **Tab through the task and record what happens.** Focus order, whether focus is always visible, traps, skip links, and whether off-screen content — closed drawers, hidden dialogs, panels outside the viewport — still takes focus. → done when every interactive element is either reached in a sensible order or logged as unreachable, and off-screen focusables are listed.

3. **Read the accessibility tree, not the DOM.** For each control record the computed name, role and state, and whether a state change is announced. Unnamed icon buttons and controls announced as a bare group show up here. → done when every control in the task has name, role and state recorded, and each unnamed control is a barrier row.

4. **Complete the task with one screen reader.** Move by headings and landmarks, listen to alt text rather than filenames, check that dynamically added content is announced — a polite live region for status, assertive only for something urgent — and that focus moves when interaction requires it, staying in place for passive updates. → done when the task is completed under the screen reader, or the exact step of failure is recorded.

5. **Run the visual pass with measurements.** Contrast against the level required for the text size, status not conveyed by colour alone, reflow and text resize, and the emulated vision and forced-colour modes. → done when each failure identifies the element and relevant evidence. Use measured ratios for contrast, viewport and clipping for reflow, and missing cues for colour dependence.

6. **Run the pointer and motor pass.** Target size and the spacing between targets, drag-only or precision-only interactions, and any time limit that cannot be extended. → done when each step can be completed with a coarse pointer and without a countdown.

7. **Use the automated scan as a cross-check, not as the audit.** Run it, then confirm or dismiss every finding by hand. A clean score is not evidence that the task is completable, and scanners miss what only appears under interaction. → done when every automated finding has a manual status and no barrier in the report rests on the scan alone.

8. **Write each barrier with impact and a retest path.** Which task it blocks, for which input mode or assistive technology, how severe, the fix, and the exact check that will close it. → done when each barrier names a blocked task and a retest step someone else could run.

9. **Put the regression check into the build.** The scan or scripted check that fails when the barrier returns, wired into merge. → done when the check runs on every merge and a failure blocks it.

## Output

### Worked example · editorial simulation

**Subscription settings · build 11, Chrome 143 on macOS 15.7, WCAG 2.2 AA.** Record each configuration separately. Evidence below illustrates a partial review.

|Task and mode|Barrier and evidence|Correction and retest|
|---|---|---|
|Review plan at 320 CSS px, 100% zoom|Plan suffix clipped by fixed width, capture S4. Reflow 1.4.10, high.|Allow wrapping. Recheck the full name at that width without horizontal scrolling.|
|Dismiss details by keyboard|Tab enters obscured content after dismissal, trace K2. Focus order 2.4.3, high.|Remove hidden controls from navigation and restore focus to Details. Repeat Tab and Shift+Tab.|

Contrast was not measured. Screen-reader output, forced colours and completion on a physical phone remain untested. No overall pass. Repeat in the same browser and OS versions before comparing builds.

Acceptable when a reader can tell which user task is blocked and how the fix will be proven. A list of lint findings with no blocked task is not acceptable.

## Rules

- Claim only what was tested: name the standard, the level and the criteria exercised, or state that no conformance claim is made.
- Report the blocked task, never a bare tool score.
- Manual and assistive-technology checks are required for any statement that the task can be completed.
- Record the environment for every barrier, or it cannot be reproduced or retested.
- Treat accessibility as part of the definition of done, not a gate at the end of the cycle.
- Where the same barrier will recur, fix it at the component or token level rather than the screen.

## Failure modes

- **Tool-only audit.** A high automated score over a flow that keyboard users cannot finish. Fix: run the task passes and report both numbers and barriers.
- **Page audit instead of task audit.** Every control inspected in isolation and no one ever completes a job. Fix: one flow, start to finish.
- **Screen reader checked by listening, not finishing.** The top of the page announces correctly and the flow is never completed. Fix: complete the task and record where it breaks.
- **Focus disappearing into hidden content.** Closed panels stay in the tab order. Fix: remove hidden interactive content from the tab order and re-test.
- **Claims from a static image.** A screenshot or design file declared accessible. Fix: mark interaction checks `untested` and say what is needed to run them.

## Switch or chain

- **Switch to:** [Accessibility Guidelines](accessibility-guidelines.md) when defining inclusive requirements before screens are built; [Heuristic Evaluation](heuristic-evaluation.md) for broader usability issues beyond accessibility barriers.
- **Pairs with:** [Interface Craft](interface.md), [QA Documentation](qa-documentation.md), [Retesting Criteria](retesting-criteria.md), [Prioritised Fixes (UX Debt)](prioritised-fixes.md), `scripts/contrast.py`.

## Source

[AIforPro method article](https://aiforpro.ai/accessibility-qa-prompts/). Video notes: [accessibility audit walkthrough](https://www.youtube.com/watch?v=cOmehxAU_4s) — supplies the audit order (tab pass, off-screen focus, screen reader, headings and landmarks, contrast, regression test in the build); [accessibility masterclass](https://www.youtube.com/watch?v=2oiBKSjOOFE) — supplies accessible naming through the accessibility tree, live-region politeness, contrast levels, target spacing and the no-timing rule.
