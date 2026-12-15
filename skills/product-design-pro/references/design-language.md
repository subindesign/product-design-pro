# Design Language

Phase: Prototype

Use this when the same idea is expressed differently in different places: "why is it Delete here and Remove there", "the buttons don't match between the app and the web app", "we need a tone of voice", "can we standardise this", or a multi-squad rollout where every team will read the visual and verbal rules its own way. Also when a rebrand or design-system release needs words and visuals decided together, rather than in two documents that contradict each other.

Returns: a design language specification — role-based rules for visual and verbal decisions, each with an example, a counterexample drawn from a real screen, the component that carries it, and its stated exception.

## Procedure

1. **Fix the scope and the surfaces.** Name the products, platforms and themes the language covers. Ask when the request says "the product" and there are several clients or an admin surface. → done when covered surfaces are listed and everything else is explicitly out of scope.
2. **Audit on real screens, not in the component library.** Inventory components and language types in the same pass: buttons, inputs, alerts; calls to action, errors, confirmations, empty states, onboarding. Record each occurrence with the screen it appears on and its exact wording. → done when the inventory has a row per occurrence and none is taken from a mock or placeholder.
3. **Cluster the repeated concept and lay the variants side by side.** Three labels for one action, two colours for one role, four ways of saying something failed. Name what each split costs: a misread, a wrong click, a support question. → done when every cluster names the concept, the variants and the consequence of the split.
4. **Decide the rule by role, not by appearance.** For visuals: role, token, usage, prohibition. For language: term, meaning, the word it replaces, the case it must never cover. Remove detaches; Delete destroys — the meaning decides the style, not the reverse. → done when every rule states the role it governs and the case it forbids.
5. **Pair every rule with an example and a counterexample.** Take both from the audited screens so the boundary is real, and name the component that carries the rule. → done when no rule sits without a pair and no example is invented.
6. **Test in a flow, then across platforms and themes.** Apply the rule end to end to one real flow including its error and empty states, then to the second theme and the other platform. → done when each rule names the surface where it held and the surface where it broke, or is marked untested.
7. **Record exceptions with a reason and an owner.** A rule without exceptions becomes folklore; an exception without a reason becomes a precedent. → done when every exception names its case, why it exists and who decides when it changes.
8. **Publish it as a living document with a review path.** Date the version, name the owner, and keep the change record beside it. → done when the document states its version, its owner and the trigger for the next revision.

## Output

### Worked example · editorial simulation

**Transfers · mobile and web, v2.1.** Payments design owns terminology. Apply the following rules to the activity list and transfer detail.

|Role|Use|Reject|Exception|
|---|---|---|---|
|Committed success|Use status.success with “Delivered” when receipt is confirmed (T3)|Green “Complete” after debit alone (T1)|If settlement is final but receipt is unavailable, name the verified event only|
|Pending delivery|Use status.pending with “Sent, awaiting delivery” after debit (T2)|“Queued” once funds have moved|If status cannot be read, show “Checking transfer”|

Pair colour with text. For a confirmed rejection say “Transfer declined. Review the account details.” For an empty list say “No transfers yet.” Verify each term against the event feed before reuse.

Acceptable means a designer joining next quarter can settle a new case from the rules without asking, and a writer can check a string against the term table in under a minute.

## Rules

- Decide meaning before styling; a uniform look cannot repair two words for one concept.
- One term per concept, one role per token, and every rule names the case it forbids.
- Record tokens as roles, not just values: a colour assigned to a role cannot be reused elsewhere for looking similar.
- Every rule comes from an observed screen or string; a rule imported from best practice stays a hypothesis until a flow tests it.
- Write the exception into the rule, or it will be invented at the point of use.
- Date the document and keep it revisable; a language that cannot change is a screenshot with a title.

## Failure modes

- **Style guide as gallery.** Screenshots of tidy components with no usage rule. Fix: add role, example, counterexample and exception to each entry.
- **Synonym drift.** Remove, Delete, Discard and Hide all doing the same job. Fix: one term per concept, with the alternatives listed and what they are not for.
- **Visual uniformity, verbal chaos.** Perfect spacing over five different words for failure. Fix: audit language with the same rigour as components.
- **Locked before tested.** Rules fixed before a flow exercise, then defended against the evidence. Fix: mark rules provisional until a real flow exercises them.
- **Isolated documentation.** A file nobody opens, disconnected from the components in use. Fix: put the rule where the component is chosen, and link back to it.

## Switch or chain

- **Switch to:** [Visual Style Guide](visual-style-guide.md) when codifying typography, colour and visual specimens; [Design System / Component Use & Adoption](design-system.md) when governing reusable code and component adoption.
- **Pairs with:** [UX Writing](ux-writing.md), [Visual Style Guide](visual-style-guide.md), [Design System / Component Use & Adoption](design-system.md).

## Source

[AIforPro method article](https://aiforpro.ai/design-language-prompts/) — supplies the visual-plus-verbal scope, the audit-on-real-screens sequence, tokens as flexible atoms that allow local adaptation, testing in real flows rather than static libraries, and the warning that a Figma file alone is not a language.
