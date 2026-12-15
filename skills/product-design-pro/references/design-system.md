# Design System / Component Use & Adoption

Phase: Prototype

Use this when a flow is about to be drawn or built and the system may already contain the parts: "can we reuse what we have", "does the design system cover this", "is this a new component or a variant", "why does this flow look different from the rest of the product", "the team wants to build a custom table". It also fits a review where several screens use the same pattern with small unexplained differences.

Returns: a per-chunk reuse decision — reuse, compose, extend or create — each with the component and variant named, the deviation documented, and any genuine gap written up as a system proposal with a second consumer and a cost.

## Procedure

1. **Cut the flow into interaction chunks.** Entry, decision, transition, completion, recovery — the smallest units that could each map to a component. → done when every step of the flow belongs to one chunk and each chunk lists the states a person can reach.
2. **Inventory what exists before drawing anything.** Component, supported variants, documented states, tokens, and where it is already used in production. → done when each chunk has a named candidate, or `no component` is recorded against it.
3. **Check the component itself, not its name.** Open it, switch the variants, and test it in context: long content, dark mode, mobile, keyboard, empty and error states. → done when each candidate is confirmed against its real states and every unsupported state is written down.
4. **Decide each chunk in one order: reuse, compose, extend, create.** A different arrangement of existing parts beats a new variant; a new variant beats a new component. → done when every chunk has exactly one decision and one line of justification tied to the task, not to taste.
5. **Write the reuse case before the extension.** Who else needs the slot or variant, and what it costs to add and to maintain. → done when the proposal names a second consumer, or is rejected as single-use.
6. **Document the deviation where it will be found.** What the component does here, where it departs from its default, why, and what happens in states the system does not cover. → done when a developer could implement the chunk from the note plus the component, and knows what to do when the system has no answer.
7. **Use the system's own vocabulary.** Take property names, variant names and token names from the system and its code, rather than inventing local synonyms for the same idea. → done when no new name is introduced where an existing system term applies, and any genuine new term is recorded as a proposal.
8. **Return the gaps upward and stop there.** Log each gap with the evidence, the proposed narrowest extension and an owner; do not quietly build a local pattern that only this flow will use. → done when the gap list carries a status per item and the flow ships only with patterns the system owns or has accepted.

## Output

### Worked example · editorial simulation

**CSV import v5 · system review, 9 June.** Inventory the import flow against Library 3.

|Chunk|Decision and component|Evidence or gap|
|---|---|---|
|Select file|Reuse FilePicker single|Accepts one CSV and reports type errors|
|Preview|Compose Table compact and Alert warning|Shows rejected rows without a new variant|
|Recover|Scoped proposal for failed-row download|Existing Alert has no action slot|

Import is the only confirmed consumer. Estimate one day for a separate adjacent Download button versus three for a shared variant. System owner reviews the local composition before release. Block if users cannot recover their rows by keyboard. Test long filenames and narrow screens. Reconsider a shared slot if bulk invites need the same behaviour.

Acceptable when every chunk's decision is traceable to a named component or a recorded gap, and no deviation exists without a stated reason.

## Rules

- Design inside the system from the first sketch; a deviation earns a reason, a preference does not.
- Reuse before composition, composition before extension, extension before creation.
- Only the states the component actually supports count as covered; everything else is a gap, not an assumption.
- One vocabulary across design and code: property and token names come from the system.
- Require a second consumer and cost for shared extensions. For a necessary single-use state, escalate a scoped composition or local exception to the system owner. Block release if the task cannot recover safely.
- Gaps leave with evidence and an owner; a local pattern that never returns upward is debt taken on silently.

## Failure modes

- **System as afterthought.** The flow is designed freely and retrofitted to the library at handoff. Fix: inventory the system first and draw inside it.
- **Assumed support.** A component "should" handle the state, so nobody checks. Fix: open it, switch the variant, test it in context, log the gap if it fails.
- **Override by taste.** Spacing and colour are tweaked per screen with no recorded reason. Fix: tie each override to a task or user need, or remove it.
- **Opinionated monolith.** One component grows a slot for every request until the system team is the bottleneck. Fix: keep components generic with slots and containers, and let teams compose.
- **Docs nobody finds.** Components exist but are undocumented, unsearchable or unlinked. Fix: document states, usage and accessibility with real product examples, cross-linked from the component.

## Switch or chain

- **Switch to:** [Design Tokens (Prototyping & Specs)](design-tokens.md) when values like colour and spacing are drifting across themes; [Visual Style Guide](visual-style-guide.md) when defining visual roles and specimens before componentisation.
- **Pairs with:** [Design Tokens (Prototyping & Specs)](design-tokens.md), [UI Specifications](ui-specifications.md), [Developer Handoff Checklist](developer-handoff.md), [Interface Craft](interface.md).

## Source

[AIforPro method article](https://aiforpro.ai/design-system-component-use-prototyping-specs/) plus video notes: [design system adoption at scale](https://www.youtube.com/watch?v=5P1CPwJdlsQ) — supplies the consistency of property names between design and code, the warning that over-opinionated components make the system team a bottleneck, and the documentation and release practices that keep reuse from decaying.
