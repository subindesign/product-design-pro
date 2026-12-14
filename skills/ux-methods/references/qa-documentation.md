# QA Documentation

Phase: Prototype

Use this when design and engineering disagree about what counts as finished: "QA says it's broken and design says it matches", "write the acceptance criteria for this flow", "the build shipped with the wrong spacing", "nobody knows which version is final", "we need a checklist for QA before Monday", "the strings are wrong in German", or a handoff where the prototype and the build have quietly diverged.

Returns: a reproducible QA record per flow or screen — precondition, action, expected, observed, evidence reference, status, owner and build — plus the red-route list, a separate content list, and the open items with dates, kept in the tracker the engineers already use.

## Procedure

1. **Name the red routes first.** Sort flows by consequence: money, account creation, submission, anything that can lose work. Those get strict coverage; name what you are deliberately not documenting. → done when every critical flow is listed with its consequence and every excluded flow has a one-line reason.
2. **Fix the environment contract once.** Build number, device and OS, browser, viewport, account state, starting data, feature flags. A case without these cannot be re-run or believed. → done when the header holds all of them and every case inherits it.
3. **Write each case in the same five fields.** Precondition, action, expected, observed, evidence. Expected is an observable response — "the banner reads X", "the field keeps the typed value", "focus returns to the trigger" — never "looks right". → done when every case has all five fields and no expectation contains an evaluative adjective.
4. **Cover the states the happy path hides.** Empty, loading, error, partial data, permission denied, slow network, autofill, keyboard only, right-to-left, smallest supported width. → done when each state is a case or is marked `not applicable` with the reason.
5. **Walk the build yourself, while it is still being built.** Take your own screenshots in the demo environment rather than relying on the engineer's, and pair the final design with the current build screen by screen, each cycle rather than once at the end. → done when every case carries a screenshot dated against a build number and taken by the reviewer.
6. **Keep content in its own list.** Headline, body, button label, error string, translation and truncation are QA items, not footnotes to a layout bug; a string that runs long in one language is a defect even when the layout is correct. → done when content items have the same fields as design items and are checked against the approved copy.
7. **Log where the fix will happen, and make the record close itself.** One ticket per screen or flow carrying the design, the annotated build screenshot and the item list, with an owner and a status the engineer can set. Design verifies and closes, not the engineer alone. → done when every item has an owner, a status other than blank, and a next action; no unrun case is recorded as passed.
8. **Version and date the record.** Append to the existing document instead of starting a parallel one, and stamp late changes with their date and reason so a post-freeze change is visible rather than silent. → done when every entry names the build it was verified on, and each change after sign-off is dated.

## Output

```md
**Flow:** checkout · red route · build 2026-02-12.3 · iOS 18 / Safari / 390px · returning account, saved card · 1 item, AU address
**Record:** JIRA QA-214 · design verifies · engineering fixes · opened 2026-02-12

| # | Precondition | Action | Expected | Observed | Evidence | Status | Owner |
|---|---|---|---|---|---|---|---|
| Q1 | save in progress | tap Back | edits retained; return shows draft | edits lost | QA-214/shot-03 (build .3) | fail | eng |
| Q2 | card declined | submit | inline error under the field; cart retained | inline error, cart retained | QA-214/shot-04 (build .3) | pass | — |
| Q3 | right-to-left locale | open summary | amounts mirrored, labels aligned | not reached | — | not run | design |

**Content:** string · shipped text · approved text · language · truncation at 320px
**Deferred:** item · reason · agreed date · owner
```

Acceptable when an engineer can reproduce a failure from the row alone, a reader can tell a pass from an unrun case, and the record sits where the fix will actually be tracked.

## Rules

- `pass`, `fail` and `not run` are three different states. A blank or assumed pass is a defect in the document.
- Expected behaviour is observable and tied to a build. "Matches the design" is not a test.
- Test the build, not the prototype. Where the two differ, the difference is the finding.
- Screenshots carry no personal data: mask names, emails, card digits, addresses and avatars before attaching.
- Documentation is memory, not ceremony: one page per flow, appended to the existing record, with dates and owners, beats a fresh document nobody maintains.
- Write in the tool the implementers already open. A QA record outside their workflow is not read and not closed.

## Failure modes

- **Vague expectation.** "Should look right" or "matches Figma". Fix: rewrite as the observable response with the value, text or state named.
- **End-of-build QA.** Everything checked once, after the engineers call it done, when nothing can be fixed cheaply. Fix: review against the demo environment during the build and re-check the same rows each cycle.
- **Unrun counted as pass.** Paths nobody opened reported as working. Fix: three states only, with a reason for every `not run`.
- **Documentation for its own sake.** An exhaustive edge-case list nobody will execute, or a second parallel document. Fix: cover red routes and known breakpoints, and append to the record that exists.
- **Design-only QA.** Copy and translations left out, so the shipped strings are wrong in every language. Fix: run the content list with the same fields before release.

## Switch or chain

- **Switch to:** [UI Specifications](ui-specifications.md) before implementation begins; [Retesting Criteria](retesting-criteria.md) when writing closure proof for a single fixed defect.
- **Pairs with:** [UI Specifications](ui-specifications.md), [Developer Handoff Checklist](developer-handoff.md), [Accessibility QA](accessibility-qa.md), [Retesting Criteria](retesting-criteria.md).

## Source

[AIforPro method article](https://aiforpro.ai/qa-documentation-prompts/) plus video notes: [QA while the build is in progress](https://www.youtube.com/watch?v=yfmbKVJ4NVI) — supplies the demo-environment screenshot pass, design-left and build-right annotation, content QA as a first-class list, and moving the record into the engineers' own tracker so items get closed; [lightweight UX documentation](https://www.youtube.com/watch?v=zzH_I2jl1fo) — supplies the organisational-memory case, the one-page plan before work starts, and appending changes to existing documents instead of creating new ones.
