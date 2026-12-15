# AI-Generated Assets

Phase: Prototype

Use this when a prototype needs material it does not have: "write the onboarding copy", "draft an empty-state message", "generate a hero image for this screen", "we need icons for these six features", "replace the lorem ipsum with something plausible", "give me five CTA variants", "mock up the error states with real words". Also the card for a prototype that is being judged on how convincing its content is, where fake-looking text is distorting the test.

Returns: an asset pack — each asset with its brief, the style context and parameters used, the variants generated, the chosen version and why, the claims that were checked, its rights note, and its accessibility treatment.

## Procedure

1. **Write the brief before generating anything.** For each asset name its communication job, the screen state it belongs to, its placement and rendered size, the audience, the tone, and the constraints that bind it — required terminology, banned claims, reading level. Ask for whichever of these is missing rather than inventing a plausible one. → done when every asset has one brief line naming job, placement, final size, audience and tone.
2. **Load style context, not just a prompt.** Where a design system exists, extract its colours, fonts and component style and pass them with two or three shipped screens as reference. Write the standing rules once — "always use the pie chart variant", "sentence case headings" — and keep them attached to every generation in that file, so the set stays coherent across screens. → done when the generation input names the library, the reference screens and the standing rules it must obey.
3. **Fix the parameters the generator would otherwise default.** Aspect ratio, crop, character and word limits, language and register, output format. → done when every parameter appears in the input and none is left to chance.
4. **Generate variants that differ in one dimension.** Three to five per slot, varying tone, length or specificity — not "v1, v2, v3" of the same idea. → done when each variant is labelled by the dimension it varies.
5. **Check what the copy claims.** Read every number, name, price, guarantee and capability against the product. Anything the product does not do, or that nobody has verified, is deleted rather than softened. → done when each surviving factual claim traces to a product fact, and each deletion is noted.
6. **Check the voice against real examples.** Compare with shipped copy or brand examples, and flag where the output drifted into a register the product never uses. → done when every chosen variant carries a one-line reason tied to a real example, or is marked as a proposal still to confirm.
7. **View the asset at final size, in place.** Legibility at rendered dimensions, contrast against its actual background, crop safety at the smallest breakpoint, and whether an image still reads without colour. → done when each asset has been checked in the real layout at real dimensions, with the check recorded.
8. **Settle accessibility when the asset is made.** Decorative → hidden from assistive technology and no description; carrying meaning → alt text that states the point rather than the pixels; chart or diagram → the same data available as text or table. → done when every asset is marked decorative or has alt text that makes sense read aloud without the image.

## Output

### Worked example · editorial simulation

**First-run heading · individual creators, 320 px card.** Generate plain text in the product’s calm voice. Use one action, sentence case and no implied guarantee. Source F3 measures a median of four minutes to connect a calendar across 60 new accounts in May. It contains no productivity results.

|Variant|Claim review|Decision|
|---|---|---|
|Save an hour today|No time savings evidence|Reject|
|Connect your calendar|Matches the verified action in build 7|Use as heading|
|Median connection time was four minutes|Supported by F3 for 60 new accounts in May|Use with that scope when readers need an estimate|
|Connect in four minutes|Turns a median into a promise|Reject|

Use selectable heading text with a separate “Connect” button. Allow wrapping at increased text size. Internally generated copy, no third-party image or likeness. Editorial review pending. Check the narrow layout before shipping.

Acceptable when a developer could place each asset without asking what it is for, and a reviewer can see which claims were verified and which assets still carry an open decision.

## Rules

- Preserve the measured outcome, population and statistic in any quantitative claim. When timing is useful, write “Median setup time was four minutes” with the measured group and period if known. A median alone establishes neither the spread nor a guarantee. Avoid extrapolating to a different benefit.

- Generated text is a proposal, never a fact. Prices, capabilities, numbers and quotes come from the product.
- One style context and one rules file per asset set, applied to every generation — not a fresh prompt per screen.
- A generated image is never presented as a real customer, a real result or a verified product state.
- Keep the trail: brief, inputs, variants and the reason for the choice. Without it the asset cannot be regenerated, defended or replaced.
- Use only inputs you are authorised to feed to the tool, and record where the asset came from.
- Accessibility is decided at creation, not discovered at audit.

## Failure modes

- **Plausible but false.** Copy that reads well and asserts a capability or number nobody checked. Fix: run the claim check before any variant reaches a mock.
- **Style over substance.** A striking asset that competes with the action or fails contrast at its real size. Fix: check at final dimensions and keep one job per asset.
- **Voice drift.** Generic model register replacing the product's own. Fix: supply the library plus shipped examples and write the standing rules.
- **Prompt drift.** Each screen generated from a different prompt, so the set looks assembled from different products. Fix: one shared style context for the whole set.
- **Placeholder that ships.** Generated content surviving into production because no one tracked it. Fix: tag every generated string's status and list the open ones at handoff.

## Switch or chain

- **Switch to:** [UX Writing](ux-writing.md) when rewriting real production interface strings and error messages; [AI Trust & Uncertainty UI](ai-trust-and-uncertainty.md) when designing live AI outputs shown to end users.
- **Pairs with:** [Visual Style Guide](visual-style-guide.md), [Design Language](design-language.md), [Prototyping](prototyping.md).

## Source

[AIforPro method article](https://aiforpro.ai/ai-generated-assets-prompts/) plus video notes: [playbook-based generation](https://www.youtube.com/watch?v=8W87VbGxxYY) — supplies the input-to-output contract behind each generated artefact (declared inputs, an expected output format, a starting playbook rather than a blank prompt); [style context in Figma Make](https://www.youtube.com/watch?v=YqZrVy7-5J8) — supplies extracting a style library once, the persistent natural-language rules file, and the before/after comparison that shows whether the output is on brand.
