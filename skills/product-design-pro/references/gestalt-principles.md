# Gestalt Principles

Phase: Prototype

Use this when a label, value or action may be read against the wrong object: "the price looks like it belongs to the plan above it", "people click the wrong row action", "the error sits next to the wrong field", "why does this screen feel cluttered", "group these settings", or a form where required and optional fields blur together. Also when a dense table or card list needs its groups to be legible before anyone reads a word of it.

Returns: a grouping rationale per screen — the association at risk, the perceptual cue currently carrying or contradicting it, the adjustment with its measurement, and a before/after a reviewer can re-check.

## Procedure

1. **Fix the association, not the look.** Name the objects that must read together or apart: field to label, action to row, price to plan, warning to control. Ask for the screen and the observed misread when either is missing. → done when each intended group is written as a set of elements, in the order they should be perceived.
2. **Read the screen with copy and colour stripped.** Greyscale it, and replace text with bars if the tool allows. Record the groups you perceive and the order you perceive them in. → done when the perceived grouping is written down before any judgement about whether it is correct.
3. **Trace which cue is doing the work.** Proximity (the gap), alignment (the shared edge), similarity (shape, weight, colour), common region (a card or border), continuity and closure (an implied line), figure-ground (what reads as foreground). → done when every perceived group is attributed to a cue with a value — 8px inside, 24px between — rather than to an impression.
4. **Set the spacing inside and between the groups.** Proximity is the cheapest and strongest cue: tighten within, open between, and only then reach for borders, fills and dividers. → done when the ratio between the largest within-group gap and the smallest between-group gap is stated, and no relationship rests on a single cue.
5. **Recheck against real content.** Longest label, wrapping, translation expansion, empty and error states, 200% zoom, and the densest real record. → done when the grouping holds in the longest and worst case, not only in the seeded demo row.
6. **Make the visual order agree with the semantic order.** Focus order, reading order and the accessibility tree must follow what the eye traverses, and grouping must never be carried by colour alone. → done when keyboard traversal and screen-reader order both match the visual grouping.
7. **Test the read, not the taste.** Give the task the screen supports — "find the action for this row", "which price belongs to this plan" — and record which object the person attaches the label to. → done when at least one response is recorded, or the layout is explicitly marked unvalidated.
8. **Record the change with the cue that moved.** One row per adjustment: principle, measurement before, measurement after, the misread it was meant to remove. → done when a reviewer can reproduce the change from the numbers without opening the file.

## Output

### Worked example · editorial simulation

**Plan comparison · narrow view.** The fee appears closer to the next heading than to its own plan. The intended reading order is plan, monthly fee, limits, then Choose.

|Relationship|Before|Proposed after|Supporting cue|
|---|---|---|---|
|Plan and price|20 px apart|8 px apart|Align left edges|
|Price and next plan|12 px apart with a shared border|24 px apart|Move border to enclose the correct plan|

The within-to-between gap ratio changes from 20/12 to 8/24. Spacing is primary, alignment and enclosure reinforce it. Ask which fee belongs to the Starter plan before and after wrapping its heading. No association test has run.

Acceptable means a person who has not seen the design can name every group from the after column, and every spacing value is a number rather than "more breathing room".

## Rules

- Group by relationship first; spacing and styling only serve a relationship you can state.
- Choose one primary cue per relationship and reinforce it with consistent secondary cues. Two cues that disagree — a border around two fields with a bigger gap between them — produce the misread.
- Prefer proximity over enclosure, enclosure over colour, and colour never on its own.
- Never ship a layout without re-testing the longest content and the zoom level; grouping that fails at 200% was never grouping.
- Visual grouping and semantic grouping must agree. If the markup cannot express the group, the design is wrong, not the screen reader.
- Stop when the association is unambiguous; restyling a screen that already reads correctly is decoration.

## Failure modes

- **Similarity flattening.** Everything styled alike so nothing stands out, or every element unique so nothing groups. Fix: hold one dimension constant within a group and vary it between groups.
- **Decoration in a principle's clothing.** Spacing changed for beauty with no relationship named. Fix: tie each adjustment to an association from step 1 or drop it.
- **Misleading enclosure.** A card drawn around elements that behave differently, or a divider that splits one control. Fix: enclosure follows behaviour, not tidiness.
- **Demo-data grouping.** Validated on short seeded labels, then broken by a real 60-character name. Fix: re-run with the longest real record and the translated string.
- **Colour-only grouping.** Tinted sections that vanish in greyscale, high contrast or for a colour-blind reader. Fix: add proximity or a text label, and check the greyscale view.

## Switch or chain

- **Switch to:** [Interaction Design Principles](interaction-design-principles.md) when the ambiguity is in control feedback or transitions rather than visual grouping; [Heuristic Evaluation](heuristic-evaluation.md) for a full usability audit.
- **Pairs with:** [Interface Craft](interface.md), [Wireframing](wireframing.md), [Visual Style Guide](visual-style-guide.md).

## Source

[AIforPro method article](https://aiforpro.ai/gestalt-principles-prompts/) plus video notes: [gestalt principles](https://www.youtube.com/watch?v=DwR0SZTBMTU) — supplies the whole-shape account of perception, the framing of the laws as heuristics rather than rules, and the point that placement, whitespace and styling are what determine whether a user grasps the grouping without effort.
