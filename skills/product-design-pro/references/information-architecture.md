# Information Architecture

Phase: Prototype

Use this when people cannot find things and the fix is being argued as a nav tweak: "users can't find the receipts", "restructure the nav before we add forty pages", "should this be a tab or a section", "the intranet is five levels deep and everyone is lost", "we have card sort results, build the IA", "two menus both look like the right place". Also when a new product area has to be placed inside an existing structure.

Returns: a sitemap with parent/child relationships and a label for every node, the evidence behind each grouping, the labels rejected and why, and a tree-test task set that could falsify the structure before visual design starts.

## Procedure

1. **Name which of the three layers is being changed.** Visible navigation is front stage: menus, links, breadcrumbs, accordions — the slice a person can see at one time. The IA structure is backstage: the full map of key screens and their relationships, which the team uses to decide where content goes. Taxonomy and metadata are the concept map used to describe content, usually broader, more technical, and only partly surfaced as tags or filters. → done when the request is assigned to navigation, structure or taxonomy, and the artefact changes only that layer.
2. **Inventory the content before rearranging it.** Every screen, page, feature and data object, with its current path and owning team. → done when every item appears once, with its existing location, and nothing is added from memory.
3. **State the evidence for each grouping.** Open card sorting reveals groupings people make themselves; closed sorting tests a set you already have. Search logs and support tickets show the words and routes people attempt. Where no evidence exists, mark the grouping as a hypothesis to be tested rather than presenting it as a finding. → done when every group names its evidence or is flagged as untested.
4. **Choose one mental model and say whose it is.** Novice and expert users often group the same content differently, and internal team structure is not a user model. Pick the primary model, name the segment it disadvantages, and record the hybrid option. → done when the primary model, its segment and the segments it disadvantages are written at the top.
5. **Draw the structure to a stated depth.** Parent and child relationships, key paths, and cross-links. Burying important content under layers is the standard failure: set a depth limit per content type before drawing. → done when no key task sits deeper than the stated limit and every node has exactly one parent.
6. **Label in the language people use.** Take labels from search queries, card-sort names and support phrasing; drop internal jargon and near-duplicates — Reports, Insights and Analytics in one menu means none of them is findable. → done when every label has a source, and no two siblings could be confused for each other.
7. **Tree-test the hierarchy before design.** Give tasks phrased as goals without menu words — "find out what you paid last March" — and have people navigate the bare tree. Record where they first click, whether they arrive, and how directly. → done when every top task has a per-participant pass or fail and the failing branches are named.
8. **Iterate, then log what changed.** Revise the branches that failed, retest the changed paths, and keep the diff against the tested version. → done when the delivered sitemap carries a change log and the retested branches show their before-and-after result.

## Output

### Worked example · editorial simulation

**Reading app · navigation only.** Limit depth to two choices below Home. Interview language from I1–I5 and search terms Q1.

- Home
  - Library (I1, I3)
    - Saved (I1, Q1)
    - History (I3, I4)
  - Account (I2, I5)
    - Notifications (I5, Q1)

Drop “Journal” because I3 used it for writing. In the first text-tree round, “Find yesterday’s article” led 3/5 to Library and 2/5 to Account first. Two reached Library → History directly, one after backtracking and two failed. Test “Recently read” next. For “Stop weekly emails” the target is Account → Notifications, still untested. Keep both routes provisional until the second round.

Acceptable means: every node has one parent and a user-sourced label, the failing branches are visible rather than smoothed over, and the task set could be rerun by someone else unchanged.

## Rules

- Structure follows evidence about people, never the internal org chart or a stakeholder's department.
- One parent per node, and one name per concept. Synonyms at sibling level are a defect, not a nuance.
- Taxonomy may be precise and technical; navigation must follow the user's mental model. Do not let one dictate the other.
- Every grouping and label carries its source, and untested ones are marked as such.
- Test with tasks, not with opinions about the diagram. A structure nobody has navigated blind is a proposal.
- Stop restructuring when the retest shows tasks passing at the level you set; further reshuffling is churn.

## Failure modes

- **Org chart as IA.** Sections mirror the departments that own the content. Fix: regroup by the user's goal, and keep ownership in the metadata instead.
- **Over-nesting.** Content pushed four or five levels down to keep the top level tidy. Fix: enforce the depth limit and promote the tasks people actually come for.
- **Synonym siblings.** Reports, Insights and Analytics side by side, or Trips next to Bookings. Fix: merge or disambiguate, then test comprehension of each label.
- **Untested launch.** The sitemap ships because it looks logical to the team. Fix: run the tree test on the bare hierarchy and report per-task pass rates.
- **Layer confusion.** A taxonomy problem treated as a navigation problem, or a label rewrite expected to fix a structural fault. Fix: name the layer first and check the fix matches it.

## Switch or chain

- **Switch to:** [Card Sorting](card-sorting.md) when you need users to propose groupings first; [Tree Testing](tree-testing.md) when validating whether people can find targets in the hierarchy.
- **Pairs with:** [Card Sorting](card-sorting.md), [Tree Testing](tree-testing.md), [Mental Model Mapping](mental-model-mapping.md), [Wireframing](wireframing.md).

## Source

[AIforPro method article](https://aiforpro.ai/information-architecture-prompts/) plus video notes: [three IA models](https://www.youtube.com/watch?v=v39z0JPeIc8) — supplies the front-stage navigation versus backstage structure split, the sitemap-as-blueprint framing, and the taxonomy distinction where logical precision matters more than the user's grouping.
