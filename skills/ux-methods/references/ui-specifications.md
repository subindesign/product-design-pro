# UI Specifications

Phase: Prototype

Use this when implementation is about to start and the behaviour lives only in someone's head: "the developer keeps asking what happens if it fails", "write the spec for this screen", "what should the button do while it is saving", "can I navigate away mid-upload". It also fits a handover where several developers work asynchronously on the same flow and each will otherwise invent their own version of the pending state.

Returns: a state-by-state contract per control — states, triggers, system response, copy, token roles, layout limits, focus behaviour and the open questions engineering has to answer.

## Procedure

1. **Fix the vocabulary and the address first.** One name and one stable identifier per screen, region and component, used in every ticket and thread. "Card" means three different things across design, product and code until this exists. → done when every element in the spec has one name and one ID, and no synonym appears in the document.
2. **Trace from the prototype, not from intent.** Read the states and transitions out of the referenced design and log every place where the design and the written description disagree; the design wins and the disagreement becomes an open item. → done when the spec cites a design reference with a version and date, and every discrepancy is recorded.
3. **Enumerate states before behaviour.** For each control: default, hover, focus, active, disabled, pending, success, error, empty, loading and partial data. Missing states are where implementations diverge. → done when every control has a state list and each state points to a visual or is marked `undefined`.
4. **Write the transition table per control.** Trigger → immediate visible feedback → system call → success → failure → retry → cancellation, plus what is preserved if the person navigates away mid-flight. → done when every state has an entry and an exit, and no transition is left as "obvious".
5. **Specify the strings, not the lorem.** Final copy for labels, helper text, validation, confirmation and empty states, with error text saying what happened and what to do next. → done when no placeholder text survives and every message a person can see appears verbatim.
6. **Bind values to token roles and name the limits.** Token names rather than hexes or pixel literals, with any untokenised value flagged as a system gap; then the layout rules — what wraps, truncates or collapses, at which width, with the longest realistic string and at large text. → done when every visual value maps to a token and every text-bearing region has a long-content behaviour.
7. **Write the accessibility and focus-preservation contract as part of the spec.** Tab order, focus on open (non-committing control first on consequential dialogs), modal `inert`, focus preservation across state re-renders and async fallbacks, focus return on dismiss, visible inline errors paired with accessible associations (never `sr-only`-only errors), polite vs assertive live-region announcements, sticky-bar unsticking on narrow/zoomed views (WCAG 2.4.11), `lang` attributes on foreign strings, valid HTML nesting, and contrast on both text (`>= 4.5:1`) and control borders (`>= 3:1`). → done when a keyboard-only pass and a screen-reader pass can both be run from the document alone.
8. **Walk it with engineering and log what design cannot answer.** Duplicate submits, timeouts, concurrency, offline behaviour and API guarantees are engineering's to settle; they become open items with an owner, not silent assumptions. → done when the spec carries a version log, the walkthrough date and an open-items list with owners.

## Output

```md
**Screen:** Booking step 2 (SCR-220) · **Design:** file v14, 2026-02-12 · **Spec:** v3
**Control:** Date picker (CMP-31)

| State | Trigger | Visible | System | Recovery |
|---|---|---|---|---|
| default | mount | placeholder DD/MM/YYYY | prefill if known | — |
| pending | submit | input retained, spinner, button disabled | POST /booking | timeout keeps input, offers retry |
| error | 409 | inline message under field | — | retry after reload only |

**Copy:** empty "Choose a date"; error "That date is taken. Choose another."
**Tokens:** border.input · surface.raised · text.critical
**Keyboard:** input → month toggle → day grid; Esc closes, focus returns to input.
**Open:** duplicate-submit guarantee — owner engineering, unresolved.
```

Acceptable when a developer can build the failure path without asking a question, and every remaining question is written down with a name against it.

## Rules

- States before behaviour. A happy path without its pending, empty and error states is a picture, not a specification.
- Copy is specification. Placeholder text in a spec becomes placeholder text in production.
- Tokens and roles, never literals; an untokenised value is a design-system gap to record, not to smuggle in.
- Accessibility belongs in the spec: focus order and announcements specified at build time are cheap, at QA they are rework.
- Anything the design cannot guarantee — latency, concurrency, offline, duplicate submission, or server-vs-client `200` state mismatches — is an open item with an owner, and mutation controls stay locked during unknown or revoked states until reconciled.
- Scale the depth to the team that will build it: a team working inside the design file needs call-outs and token names, a team without file access needs the values written out. Neither needs both.

## Failure modes

- **Mock-up as spec.** A linked screen with no behaviour, so each developer guesses the pending state. Fix: add the state table before handoff.
- **Missing async and empty.** Only the success path is documented. Fix: walk every control through loading, empty, partial and failure.
- **Over-documentation.** Every pixel redlined, so the parts that matter are buried. Fix: annotate decisions and exceptions; let the design file carry the rest.
- **Assumed shared understanding.** "The card" or "the flow" means something different to each reader. Fix: agree names and IDs first, then use only those.
- **Hidden API assumption.** The spec implies an instant, idempotent save that the backend does not offer. Fix: list it as an open item with an owner and a decision date.

## Switch or chain

- **Switch to:** [Edge Case Mapping](edge-case-mapping.md) when failure and interruption handling has not yet been decided; [Developer Handoff Checklist](developer-handoff.md) when assembling the complete multi-artefact engineering packet.
- **Pairs with:** [Interface Craft](interface.md), [Edge Case Mapping](edge-case-mapping.md), [Developer Handoff Checklist](developer-handoff.md), [Accessibility QA](accessibility-qa.md), [UX Writing](ux-writing.md), `scripts/contrast.py`.

## Source

[AIforPro method article](https://aiforpro.ai/ui-specifications-prompts/) plus video notes: [design-to-development handoff](https://www.youtube.com/watch?v=F3w_GwBwhYE) — it supplies the communication, clarity, shared-concepts and consistency tests, addressable screens the team can cite, and the rule that the deliverable scales to the receiving team's fluency.
