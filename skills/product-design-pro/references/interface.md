# Interface craft: a task-first review

## Establish the visual hierarchy

Identify what a person must notice first, what they must compare and what they can ignore until later. Trace that order in a narrow viewport (`320 px`) and in the reading order, not just on the widest canvas (`1440 px`). Use one decisive signal per level: size, contrast, position or separation. A boxed section, large heading, coloured icon and shadow communicating the same grouping are candidates for removal.

Start with existing components and type roles. Give headings a clear visual scale (`h1` visibly above `h2`) rather than repeating the same size for page and section titles. Align the things people compare: numbers by place value, row labels to a stable edge and actions to their scope. Use consistent gaps inside a group and visibly larger gaps between groups. Reserve colour for meaning and give status a text or icon equivalent. Check actual colour pairs in each theme — both text (`>= 4.5:1`) and interactive control borders/focus rings (`>= 3:1`, WCAG 1.4.11); run `python3 scripts/contrast.py` to verify rather than guessing. Do not introduce a new component merely to change appearance.

## Anchor actions and protect narrow viewports

Keep the primary decision action reachable beside or sticky within the summary/decision column — never stranded below a long list of secondary or read-only items at desktop width. On narrow viewports (`320 px`) and at `200%` zoom, verify zero horizontal overflow (`scrollWidth <= clientWidth`), clean wrapping of long localised labels without truncation, and no orphaned punctuation or breadcrumb separators (`/`, `·`) dangling on a line of their own.

## Pick structure by work, not fashion

| Task | Default | Reconsider when |
|---|---|---|
| Compare many like items | Table with persistent labels and units | Narrow view: prioritise a few fields and reveal details without losing row identity. |
| Complete a low-risk edit | Inline control with immediate, legible feedback | Several dependent fields require explicit review. |
| Commit an irreversible or high-impact change | Review consequences in plain language, exact object and specific action | If reversible, consider undo instead of repeated confirmation. |
| Show system codes to non-specialists | Plain-language summary by default with an opt-in code/technical toggle | When the audience is exclusively technical and acts directly on raw keys. |
| Find an item in a large list | Search plus visible active filters and result count | If the set is small and stable, showing all items may be faster. |
| Make a complex choice | Comparable options with the differences near the decision | Do not use a carousel if simultaneous comparison matters. |

## Specify the transitions and state locks

Start with a single path. For each meaningful branch, name what changes visually, what persists and how someone continues. Missing data, no results, lack of permission and service failure are different: respectively offer a first action, clear filters, explain access or provide safe recovery. A pending request is not a failure.

- **Approval previews for irreversible actions:** Always render the full verifying identifiers (such as recipient name, bank IBAN/account, exact amount or target ID) verbatim inside the approval preview — never ask a confirmation checkbox to attest to details that are absent from the preview.
- **Unknown write outcome (`500` / timeout) and partial batch failure (`207`):** Reconcile authoritative state before allowing any retry. Lock mutation controls per affected item (keeping `sent` and `unknown` rows locked until reconciled while allowing unrelated `not_started` items to remain actionable cleanly, rather than freezing an entire batch unnecessarily), and keep submit/confirm controls disabled — including after subsequent edits or keyboard activation — until reconciliation completes. Offer a safe way to copy or preserve the unsaved draft if the service stays unreachable.
- **Survive a reload:** Persist the draft, the idempotency key and any locked unknown-outcome state (for example in `localStorage`) so a refresh during or after a timeout restores the lock instead of inviting a second send.
- **Confirmed response reconciliation (`200`):** Do not show success before the system confirms it, and compare the server's returned state against what the client predicted. If they differ, surface the discrepancy plainly instead of claiming the unconfirmed prediction succeeded.
- **Revoked permission (`403`) and stale conflict (`409`):** Update the visible actor/record state immediately, preserve the user's draft, forbid silent overwrite, and make rebasing onto the latest server revision an explicit two-step review rather than an automatic write.
- **Predictable dismissal and motion:** Ensure system Back, Escape and closing a dialog preserve a predictable state and return focus to the invoking control. When opening a confirmation dialog for a consequential action, focus the dialog heading or cancel/review element first — not the committing submit button. Motion should explain a relationship; provide an equivalent without motion.

## Check in the actual medium

- **Web & DOM hygiene:** Use native controls, valid HTML5 nesting (never place block elements such as `<p>` or `<div>` inside `<label>`), explicit `type` on every `<button>`, and `lang="..."` on foreign-language labels (WCAG 3.1.2). Run `python3 scripts/a11y_check.py <file> --strict` to catch static HTML/JSX violations automatically before claiming DOM hygiene. Pair every validation error with both a visible inline message beside the field and an accessible association (`aria-describedby` / live region) — never announce a form error through `sr-only` text alone. Walk the task without a pointer. Preserve focus and open `<details>` across state re-renders and async fallbacks (such as clipboard copy). Unstick sticky summary/action bars on narrow viewports (`< 1024 px`) and at `200%` zoom so they never occlude focused controls (WCAG 2.4.11). Check focus visibility, dialog entry and return, modal background `inert`, polite vs assertive live regions (never wrap `role="status"` inside `aria-live="assertive"`), error associations, zoom and reflow. Verify hidden and disabled controls are handled correctly.
- **Mobile:** Verify content around the keyboard, safe areas, system navigation and larger text. Put essential actions within reach. Provide discoverable alternatives to gestures. Check interrupted sessions and lost connectivity.
- **Prototype scaffolding stays out of the way:** Keep simulation toggles, sample-data pickers and debug bars collapsed by default and below the product UI. Open a prototype on the real first state (for example an empty first run), not a pre-filled sample, and check that the product heading and primary action are visible in the first `320 px` viewport.
- **Editable long values:** Give editable fields that hold long names or addresses room to wrap (a multi-line control or `rows="2"` textarea) rather than clipping them in a single-line input at `320 px`.
- **Content:** Try a long realistic label, localised date, large amount, missing image and plural forms. Check the action still names the result. Avoid decorative placeholder text when evaluating fit.
- **Honest verification boundaries:** A screenshot supports a visual critique, not a conclusion about actual semantics, contrast without measured values, assistive technology or successful task completion. When checking conformance, consult the applicable [WCAG 2.2 criteria](https://www.w3.org/TR/WCAG22/) and record the checks actually performed versus left untested.

## Example: redesign an order history row

Before: three equally prominent actions, an unlabelled green dot and the same heading repeated for each item. After: align order date, reference and total in comparable columns. Write the status in words. Keep the frequent action adjacent to its order, label it with that order in the accessible name and move uncommon actions into a named menu. When space contracts, retain identity, status and the primary action before collapsing supporting data. Verify the correct order can be identified and opened by keyboard with the longest realistic reference.
