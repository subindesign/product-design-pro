# Platform Guidelines

Phase: Prototype

Use this when one experience has to hold together across web, iOS and Android: "how should this behave on Android", "do we use the native back gesture", "can we just reuse the same screen everywhere", "why does the sheet feel wrong on iOS", "we need one spec that both mobile teams can build from". It also fits a review where the design follows neither convention and nobody can say which platform it is pretending to be.

Returns: a platform delta table — one row per element, the behaviour on each platform, the reason for any divergence, and whether it is native, custom work, or still unverified.

## Procedure

1. **Fix the platform set and the shared outcome.** Which platforms and which minimum versions; then the one sentence every platform must deliver, stated as an outcome for the person rather than a layout. → done when the platforms, versions and shared-outcome sentence are written before any screen is compared.
2. **Baseline each platform's convention before proposing anything.** Navigate, go back, request permission, take input, handle safe areas and scale text the way that platform expects. Take the behaviour from the platform's current guidance or the running system; never from memory. → done when each platform has a row of observed conventions, each sourced to guidance or to a device, or flagged `verify`.
3. **Build the delta table element by element.** For each element: behaviour per platform, the reason if it differs, and what the divergence buys the person. → done when no cell says "normal" or "standard", and every cell names a state, a transition or a feedback.
4. **Map gestures to the platform's vocabulary, with a second route.** Swipe, long-press, back gesture, ripple and hover mean different things per platform; any gesture that is not self-evident gets a discoverable alternative. → done when every hidden gesture has a visible alternative or a documented blocker awaiting a fix.
5. **Specify the per-platform edges.** Keyboard and focus order on web, permission timing, safe areas, dynamic type and font scaling, dark mode, and what the system does to the layout when text grows. → done when each edge lists its rule per platform and the failure it prevents.
6. **Separate what the platform gives free from what must be built.** Walk the rows with engineering: native control, configured, or custom work. → done when no row claims a behaviour engineering has not confirmed, and custom rows carry an estimate owner.
7. **Decide divergence deliberately.** Keep the outcome shared and let the pattern differ where the platform's expectations are stronger than the consistency gain; record why the divergence is worth the cost. → done when every divergence has a one-line rationale a user could feel, not a preference.
8. **Send the unverified rows to device testing.** Each `verify` item becomes a test with a device, an OS version and an expected result. → done when every unverified behaviour has an owner and a test, and the table carries a status column.

## Output

### Worked example · editorial simulation

**Dismiss an optional tip · web and native phone builds.** Shared outcome is dismissal for this session. These are proposed behaviours pending device checks.

|Element|Web|Phone|Reason and evidence needed|
|---|---|---|---|
|Close|Visible native button named Dismiss tip, Enter or Space|Visible platform button with the same name and optional swipe|Touch lacks hover. QA tests tap with no gesture knowledge.|
|After dismissal|Move focus to next relevant action if it was inside the tip|Move accessibility focus to the next item|Avoid stranded focus. Test keyboard and screen reader separately.|
|Return|Keep tip hidden in this session|Same behaviour after rotation|Check state across navigation on each build|

Use the shared close action if the custom swipe conflicts with scrolling. Platform lead records OS, build and outcome before approving the gesture.

Acceptable when an engineer on each platform can build from their column alone, and no behaviour in the table is asserted without a source or a verification task.

## Rules

- Preserve outcomes, not pixels: the person must be able to finish the same job, not see the same frame.
- Never write that something "behaves normally"; name the state, the transition and the feedback.
- Quote platform guidance only from the current source; an unverified convention is flagged, not asserted.
- Every divergence from native needs a reason a user would experience, and every custom behaviour needs an owner.
- One element, one row: a table a mobile engineer can read by column beats a prose spec.
- The depth of the pass follows how well defined the item is — less defined earns exploration and device testing, better defined earns a build-ready spec.

## Failure modes

- **Too generic.** "Behaves normally on iOS" tells the developer nothing and invites a guess. Fix: state the state, the timing and the visible response per platform.
- **System assumed.** A reused component is trusted to carry a platform variant it never had. Fix: open the component, switch the variant, run it in context before specifying.
- **Hardcoded behaviour.** The spec assumes the native library does what the drawing shows. Fix: mark each row native, configured or custom with engineering.
- **Identical layout everywhere.** Three platforms, one pattern, and every platform feels foreign. Fix: hold the outcome and let the interaction follow local convention.
- **Guidance from memory.** A rule quoted from a half-remembered guideline enters the spec. Fix: link the current source or set the row to verify on device.

## Switch or chain

- **Switch to:** [Design System / Component Use & Adoption](design-system.md) when checking internal component reuse; [Accessibility QA](accessibility-qa.md) when auditing platform assistive-technology behaviour.
- **Pairs with:** [Interface Craft](interface.md), [UI Specifications](ui-specifications.md), [Developer Handoff Checklist](developer-handoff.md).

## Source

[AIforPro method article](https://aiforpro.ai/platform-guidelines-prompts/) plus video notes: [design thinking inside an agile cycle](https://www.youtube.com/watch?v=n397Pv46Ouk) — supplies the effort rule: how well defined the backlog item already is should set how much of the platform work is exploration and device testing versus build-ready specification.
