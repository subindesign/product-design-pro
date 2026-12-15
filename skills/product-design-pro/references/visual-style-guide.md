# Visual Style Guide

Phase: Prototype

Use this when the interface has stopped looking like one product: "the new screens don't match the old ones", "which button do I use here", "the type hierarchy is flat", "we need a style guide", "the second team is shipping its own version of the brand". It also fits the moment before a redesign, when the real problem is that nobody can say which of the four existing greys is the intended one.

Returns: a role-based specimen set — type, colour, spacing, imagery, density and voice — demonstrated on real content in compact and expanded layouts, with limits, named exceptions and the maintenance path.

## Procedure

1. **Audit a deliberate sample before prescribing anything.** Dense and sparse screens, empty and full states, product and marketing, one legacy flow. Record the values actually in use with a count and the screens they appear on. → done when the audit shows every distinct value, its frequency and where it occurs.
2. **Write the intended reading order per screen.** What the eye should take first, second, third — and which element currently competes with that order. → done when each sampled screen has a stated order and the competing element is named.
3. **Assign roles, not values.** Type roles (display, heading, subhead, body, caption, numeric), colour roles (surface, content, action, feedback), spacing steps, imagery roles and density levels. → done when every role holds one value and every audited value is either mapped to a role or listed as an exception.
4. **Give each scale a floor, a ceiling and a rule for beyond.** Type sizes with line heights, the colour ramp steps, the spacing progression, and what happens at the ends: wrap, truncate, clamp. → done when every scale states its limits and the behaviour when a value would exceed them.
5. **Demonstrate on real content, never on swatches.** Real strings at their longest, real amounts and names, light and dark if both exist, compact and expanded layouts, plus hover, focus, disabled and error states. → done when every rule has a specimen and at least one shows the longest realistic string breaking or wrapping.
6. **Define voice beside the visuals, for the states that carry risk.** Error, empty, confirmation, destructive action and onboarding: what to say, what never to say, and one do/don't pair each. → done when every high-risk state has a pair and a rule that decides the next new message.
7. **Publish the exceptions with an expiry.** Where a product has to diverge, name the screen, the reason and the date the exception ends, so divergence stays a decision rather than a leak. → done when no rule is silently broken in the sample and every exception has an owner and an end date.
8. **Fix the maintenance path.** A style guide is one component of a design system, not a one-off deliverable: name the token source, the owner and the review date. → done when the guide states where values live, who changes them and when it is next reviewed.

## Output

### Worked example · editorial simulation

**Appointment summary · compact and expanded web.** Style owner Design Systems, June edition. The same roles resolve independently in each theme.

|Role|Compact|Expanded|Limit|
|---|---|---|---|
|Title “Follow-up appointment”|24/30 semibold|32/40 semibold|Wrap fully, no ellipsis|
|Primary “Confirm time”|Full row, 16 px inset|Content width, 24 px inset|White on #111111 in light, inverse in dark|
|Clinician portrait|Omit decorative photo|48 px beside name|Name always remains text|

Use 8 px between related details and 24 px between groups. Keep one decision per group. For conflict say “That time was taken. Choose another.” Allow a second line for translations. Review rendered contrast and focus in both themes before approval. Record exceptions in the component change log.

Acceptable when a designer facing a case the guide did not anticipate can still reach the right decision from the rules, and a reader can see which values are canonical.

## Rules

- A role has one resolved value per theme, state and breakpoint. Keep the semantic role stable when only its theme value changes.
- Every rule is shown on real content at its worst case. A specimen built from short placeholder text proves nothing.
- Colour is approved in composition, across text, icons and every state. Isolated swatches are unverified.
- Visual and voice belong in one document, cross-linked: to the reader they are the same decision.
- Exceptions are named, dated and expiring. An unnamed divergence becomes the new pattern.
- The guide is a child of the design system and needs an owner and a review date. Undated guidance quietly becomes folklore.

## Failure modes

- **Swatch approval.** A palette signed off in isolation, then failing on the first real screen. Fix: approve only rendered pairs, in every state.
- **Catalogue without hierarchy.** A tidy list of values that never addresses the flat reading order that started the work. Fix: begin from reading order and let the roles follow it.
- **Specimen-only rules.** Beautiful examples with no test for the case in front of the reader. Fix: each rule needs the decision it settles, written as a test.
- **Content silo.** Voice guidelines in one document and visuals in another, so error copy ships in the wrong register. Fix: one page per high-risk state carrying both.
- **Static deliverable.** The guide is right on the day it ships and wrong two releases later. Fix: name the token source, the owner and the review date inside the document.

## Switch or chain

- **Switch to:** [Design Tokens (Prototyping & Specs)](design-tokens.md) when codifying token primitives and semantic mappings for engineering; [Design System / Component Use & Adoption](design-system.md) when governing reusable interactive components.
- **Pairs with:** [Design Tokens (Prototyping & Specs)](design-tokens.md), [Design System / Component Use & Adoption](design-system.md), [Interface Craft](interface.md), [UX Writing](ux-writing.md), `scripts/contrast.py`.

## Source

[AIforPro method article](https://aiforpro.ai/visual-style-guide-prompts/) plus video notes: [style guides, pattern libraries and design systems](https://www.youtube.com/watch?v=5BgKwkpJQdE) — it separates a style guide from the design system that contains it, splits brand from content guidance, and makes continuous maintenance and a named owner part of the definition.
