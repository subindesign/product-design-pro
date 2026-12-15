# Card Sorting

Phase: Empathise

Use this when the request is about where things belong: "people can't find their invoices", "should this live under Billing or History", "our menu labels aren't what customers call things", "we're restructuring the help centre", or a content-heavy redesign where the categories are an internal guess. Open it also when someone wants a sort to prove an existing navigation is fine — that is the case this method cannot answer.

Returns: a sort plan plus a grouping table over the item set — modal group and agreement per item, contested items, participant-generated labels with counts, and navigation hypotheses for tree testing.

## Procedure

1. **Fix the decision the sort must inform.** Name the open decision in one sentence (a label, a top-level group, the home of one disputed item) and what would change if the sort contradicts the current structure. Ask for the current menu or taxonomy; if none exists, record `none` and run the sort as discovery. → done when the brief holds a decision sentence and the current structure or `none`.
2. **Choose discovery or evaluation, then the sort type.** Open sort when the category scheme itself is in question and participants create the groups; closed sort when the category set is fixed and you are testing fit; hybrid when a provisional scheme exists but deviation is allowed. Sorting is a discovery method — to judge a navigation that already exists, use tree testing or usability testing. → done when the type and its reason are recorded, and evaluation-only requests are redirected with the alternative named.
3. **Write the item set in plain language, with no category clues.** Ten to thirty items, each naming something a person would recognise and want. Strip internal names, tool names and words that name their own destination ("Settings", "Tools", "Reports", "Misc"). If the inventory is unknown, ask for it rather than inventing items. → done when the count is 10–30 and no item contains a category name or internal code.
4. **Set the segments and their sample size.** A segment is a group whose vocabulary or task differs — role, region, experience level. Five to ten participants per segment; below five, label the result directional. → done when each segment carries a participant count and the analysis is set to report per segment rather than pooled.
5. **Capture the rationale, not just the piles.** In a moderated sort, ask why each contested card went where it did; in an unmoderated one, read the comment field and the placement record rather than only the final piles. → done when each contested item has a recorded reason, or the absence is logged.
6. **Analyse co-occurrence in code.** State how many groups each person could choose per item. For single placement, reconcile totals with valid sorters before interpreting agreement. For multiple placements count each person once per group and flag overlap. Build an item × group table, report agreement as the number of participants choosing the modal group out of the segment total, and list items with no majority. Keep minority groupings that recur across participants even when they are not modal. → done when every item has an agreement figure and the no-majority items are listed separately.
7. **Harvest labels from the participants.** Collect the names people gave their groups, merge near-duplicates with a count, and split labels that mean different things ("Reports" as exports versus analytics). Keep per-region preferences where they differ. → done when each proposed group carries candidate labels with counts and any regional split.
8. **Convert to navigation hypotheses.** A sort shows where items belong conceptually, not whether people find them in a live hierarchy. Phrase each implication as a testable statement with the tree test that would settle it. → done when every implication is a hypothesis with a named test, and no sitemap is offered as the finding.

## Output

### Worked example · editorial simulation

**Library navigation.** Six returning borrowers (P1–P6) each placed twelve cards once in an open sort. Here are three contested items. Combine “My books” and “My loans” after checking both rationales. Keep “Account” distinct.

|Item|Leading group|Other placements|Reason|
|---|---|---|---|
|Extend loan|My loans 5/6|Account 1/6|P2 wanted to start from the book|
|Pay late fee|Account 4/6|My loans 2/6|P4 expected the charge beside the loan|
|Find receipt|Account 3/6|My loans 3/6|P6 searched by book|

The 18 placements shown reconcile. Receipt has no majority. Four suggested “My loans” and two “My books”. Try a receipt link from each branch in a tree test. Keep both routes provisional until first choices are observed.

Acceptable when every group line cites participant counts, the contested items stay visible rather than averaged away, and nothing claims the menu now works.

## Rules

- Items come from the real inventory and use participants' words; an invented item set produces a taxonomy for a product that does not exist.
- Report agreement as counts out of the segment total; with five participants or fewer, a percentage reads as consensus the sample cannot support.
- Keep five participants per segment as the floor and label anything below it directional.
- Carry the rationale lines with the groups — a grouping with no stated reason cannot survive a design review.
- Preserve minority groupings and regional labels; merging them into one consensus set deletes the disagreement that matters.
- Sorting answers where items belong, never whether a hierarchy is findable. Route that question to tree testing.

## Failure modes

- **Sorting to validate.** Using a sort to confirm an existing menu, so participants only sort inside your categories. Fix: open sort for discovery, tree test for evaluation.
- **Category clues in item text.** Cards like "Analytics reports" that announce their group. Fix: rewrite every card to user-facing wording and re-read the set.
- **Counting piles, ignoring talk.** Group names with no reasons behind them. Fix: attach one participant rationale to each contested item.
- **Segments pooled.** Regions or roles merged into one label set. Fix: per-segment counts, and label the result directional.
- **Sitemap as deliverable.** A menu handed over as the finding. Fix: deliver hypotheses plus the tree test that settles them.

## Switch or chain

- **Switch to:** [Tree Testing](tree-testing.md) when validating an existing or proposed navigation hierarchy rather than generating categories; [Information Architecture](information-architecture.md) when turning sort output into a full sitemap.
- **Pairs with:** [Information Architecture](information-architecture.md), [Tree Testing](tree-testing.md), [Mental Model Mapping](mental-model-mapping.md).

## Source

[AIforPro method article](https://aiforpro.ai/card-sorting-prompts/). Video notes: [card sorting as discovery research](https://www.youtube.com/watch?v=B0IT9gJWpnw) — supplies the discovery-versus-evaluation boundary and names tree testing and usability testing as the evaluation alternatives.
