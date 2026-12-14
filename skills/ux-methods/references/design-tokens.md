# Design Tokens (Prototyping & Specs)

Phase: Prototype

Use this when a value keeps drifting: "the same grey is three different greys", "our dark theme is a mess", "set up variables before handoff", "this button is blue here and teal there", "we are adding a second brand and everything breaks". It also fits the case where a component library exists in name but components hold raw values, so a rebrand becomes a search-and-replace across every file.

Returns: a primitive and semantic token set, a migration map from every audited literal, the theme-and-state test record, and the design-to-code diff.

## Procedure

1. **Audit values with their site and their job.** For every colour, type size, space step, radius and shadow in the sample: the value, where it appears, and what it is doing there. → done when every audited value has at least one usage site and a role note.
2. **Build primitives as the raw scale.** One token per value, meaning attached to none of them: `blue.100`, `orange.80`, `space.4`. → done when every audited value resolves to a primitive and no component is left filling a gap in the scale with a literal.
3. **Layer semantics over primitives as aliases.** `action.primary.surface`, `content.heading`, `border.input` each alias exactly one primitive and carry no literal value. A new colour then lands as a re-pointed alias, not a hunt through every instance. → done when no semantic token contains a literal and every one resolves to a primitive in every theme.
4. **Group by purpose, not by value.** Two roles may share a primitive and still be different decisions; one role may resolve to different primitives per theme. → done when every semantic token names a purpose rather than a component or a colour.
5. **Name for retrieval.** The name is the string someone types when hunting, so `input.border` beats `checkbox.border.2`; split by component only where the component genuinely diverges in role or value. → done when no two tokens differ only by component name.
6. **Split composite values.** Gradients and shadows are rarely single tokens in a design tool, so express them as per-stop or per-layer tokens plus the composition rule, and say so. → done when every composite visual is reproduced from tokens and a stated order.
7. **Exercise each theme and every state, in pairs.** Pair each surface token with its foreground and focus tokens, then render default, hover, pressed, focus, disabled and error in each theme. Check the rendered pair, never the swatch. → done when every theme × state row is rendered and failing pairs are listed with the measured ratio.
8. **Write the migration map, then emit and reconcile.** One row per usage: literal → semantic → primitive → value per theme; then export in the format the codebase consumes and diff it against the code. → done when a developer can replace every literal from the map alone, and every diff line is recorded as `missing in code` or `unused in design`.

## Output

```md
**Scope:** light + dark · 148 audited usages · **Exported:** 2026-02-12

| Semantic | Alias | Light | Dark | Pair with | Failing states |
|---|---|---|---|---|---|
| action.primary.surface | blue.100 | #1A73E8 | #7FB2FF | content.onAction, 4.6:1 | dark: disabled at 2.4:1 |

**Primitives** blue.10–100 · orange.20–80 · gray.10–100 · space.1–8
**Migration** `<literal>` → `<semantic>` → `<primitive>`, one row per usage site.
**Composites** `gradient.primary.top` + `.bottom` + angle; `shadow.raised` split into offset, blur and colour tokens.
**Diff** 12 tokens exist in design and not in code; 3 in code and not in design.
```

Acceptable when the table explains every rendered value, the migration map needs no design consultation, and the diff is short enough to close rather than to live with.

## Rules

- Semantics alias primitives. A literal inside the semantic layer defeats the layer.
- One purpose, one token: if two tokens resolve to the same primitive for the same role, they are one token.
- A component may never hold a raw value. If no role fits, add the role before adding the colour.
- Names are search terms, not descriptions. Optimise for the query someone will actually type.
- Test pairs in context, per theme and per state. A palette approved on swatches is unverified.
- The export is the contract: a token that exists only in the design tool is a note, not infrastructure.

## Failure modes

- **Literal in a component.** A hardcoded hex or pixel that bypasses the system. Fix: replace with the alias; if none exists, define the role first.
- **Alias to the wrong layer.** A semantic token pointing straight at a hex after a manual edit, so the theme no longer moves it. Fix: re-point to the primitive and re-run the theme check.
- **Token per component.** `checkbox.border`, `input.border`, `select.border` for one visual role. Fix: collapse to one role and keep the component exceptions in the component.
- **Swatch approval.** Colours signed off in isolation, then text or icons fail on the real surface. Fix: approve only rendered pairs in every state.
- **Design-only tokens.** The set never emitted, so code holds its own values and the two drift within a sprint. Fix: treat the diff as the deliverable.

## Switch or chain

- **Switch to:** [Visual Style Guide](visual-style-guide.md) when establishing visual hierarchy and specimen rules first; [Design System / Component Use & Adoption](design-system.md) when deciding component reuse and governance.
- **Pairs with:** [Visual Style Guide](visual-style-guide.md), [Design System / Component Use & Adoption](design-system.md), [Accessibility Guidelines](accessibility-guidelines.md), `scripts/contrast.py`.

## Source

[AIForPro method article](https://aiforpro.ai/design-tokens-prototyping-specs/) plus video notes: [primitive and semantic layers in Figma](https://www.youtube.com/watch?v=1O2sROtE3uI) — it shows the alias structure, splitting a gradient into stop tokens and naming groups by purpose; [tokens versus variables](https://www.youtube.com/watch?v=AtMVxP0UMII) — it separates a token from a variable that merely represents it, and maps token sets and themes onto collections and modes.
