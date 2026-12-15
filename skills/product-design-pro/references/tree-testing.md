# Tree Testing

Phase: Test

Use this when an information architecture or navigation hierarchy needs quantitative validation before visual design or code begins: "will users actually find invoices in this new menu", "validate our sitemap", "compare two navigation structures", "we ran a card sort, how do we test the IA", "people get lost three levels deep", or whenever a team wants to isolate label clarity and hierarchy from visual layout and search.

Returns: a tree-test plan or scored results table — the tested tree, neutral findability tasks, per-task directness, success rate and first-click distribution, misdirection diagnostics and the structural changes justified by the data.

## Procedure

1. **Freeze the text-only hierarchy under test.** Strip away visual styling, icons, mega-menu layouts and search bars so the test measures labels and grouping alone. If comparing two candidate IAs, keep task sets identical and assign participants cleanly (between-subjects or counterbalanced). → done when the full node tree is written down with unique node IDs and versioned.
2. **Write realistic tasks without leaking node labels.** Frame each task as a concrete user goal ("Find out how to download last quarter's VAT receipt") and avoid reusing exact words from the target menu label; define the one or more acceptable destination nodes in advance. → done when every task avoids label leakage and lists its pre-registered correct destination(s).
3. **Cap task count and randomise order.** Keep sessions concise (typically 8–10 tasks) so fatigue and tree-learning bias do not inflate later tasks, and randomise task order across participants. → done when the task list, order randomisation rule and session cap are recorded.
4. **Pilot the tree and tasks before fielding.** Run 2–3 pilot passes to catch ambiguous phrasing, missing valid destinations or dead-end branches; freeze the tree and scoring key before live recruitment. → done when pilot defects are resolved and the scoring key is locked.
5. **Measure success, directness and first-click separately.** For each task record: `overall success` (reached a correct node), `direct success` (reached it without backtracking), `indirect success` (reached it after backtracking), `direct failure`, `indirect failure` and `first-click distribution` across top-level categories. → done when every task carries raw counts, denominators (`n`) and all three rates.
6. **Diagnose where and why navigation broke.** Inspect first clicks (bad top-level scent), backtracking loops (overlapping sibling labels) and wrong destinations (competing mental models). Flag small samples (`n < 30` per tree) as directional only. → done when every underperforming task names the exact branch where users diverted and the competing label that pulled them.
7. **Turn failures into concrete tree edits and retest.** Rename ambiguous labels, merge overlapping categories or move misplaced leaves — then retest the revised tree on fresh participants using the same tasks to confirm improvement. → done when each proposed IA change cites its failing task, first-click count and retest target.

## Output

```md
**Tree version:** IA-v2 · **Participants:** n=42 (valid completes; 3 excluded for speed-running) · **Date:** YYYY-MM-DD

| Task | Correct node(s) | Overall success | Directness | Top first click (wrong) | Diagnosis & edit |
|---|---|---:|---:|---|---|
| T1 · VAT receipt | Billing → Tax documents | 52% (22/42) | 38% | Account → Settings (40%) | "Billing" scent too narrow; test "Billing & tax" |
| T2 · Revoke API key | Security → Access tokens | 88% (37/42) | 81% | — | Keep placement |

**Comparison (if A/B trees):** Tree A vs Tree B delta with sample size per tree (`scripts/sample_size.py eval`).
**Retest trigger:** Re-run T1 after renaming top-level label; target >= 80% success and >= 65% directness.
```

Acceptable when every rate carries its denominator, first-click misdirections are separated from deep-level confusion, and no tree edit rests on opinion alone.

## Rules

- Never reuse exact menu labels inside task prompts; label leakage produces artificially high success rates.
- Report overall success, directness and first-click distribution together — high success with low directness means users are hunting, not finding.
- Pre-register correct destinations before fielding; do not expand "correct" nodes post-hoc to rescue a weak score.
- Quote raw counts and denominators beside every percentage; treat small runs as directional.
- Tree testing evaluates findability by hierarchy alone, not visual affordance or on-page search; pair with [Usability Testing](usability-testing.md) once screens exist.
- Never fabricate participant runs; if no data has been collected, deliver the frozen tree, neutral tasks, scoring key and pilot checklist.

## Failure modes

- **Label-leaking tasks.** Asking "Find the Billing section" when the menu says "Billing". Fix: rewrite tasks around the user's real goal using everyday synonyms.
- **Averaging away broken branches.** Reporting "78% average success" while a critical checkout/support task sits at 35%. Fix: report per-task metrics and prioritise high-consequence failures.
- **Ignoring first-click scent.** Tweaking level-3 labels when 60% of participants already chose the wrong level-1 branch. Fix: inspect first-click distribution first.
- **Testing the same users twice.** Showing Tree A and Tree B to the same person with identical tasks, letting memory skew Tree B. Fix: run between-subjects or counterbalance across distinct task sets.
- **Treating card sort as validation.** Assuming a [Card Sorting](card-sorting.md) result works in practice without testing top-down findability. Fix: card sort generates hypotheses; tree testing validates them.

## Switch or chain

- **Switch to:** [Card Sorting](card-sorting.md) when you do not yet have a candidate hierarchy and need users to generate groupings; [Usability Testing](usability-testing.md) when visual layout, search or interaction states affect task completion.
- **Pairs with:** [Information Architecture](information-architecture.md), [Mental Model Mapping](mental-model-mapping.md), [Pilot Testing](pilot-testing.md), `scripts/sample_size.py`.

## Source

[AIforPro method article](https://aiforpro.ai/tree-testing-prompts/) plus [NN/g Tree Testing](https://www.nngroup.com/articles/tree-testing/) — supplies text-only IA validation, non-leading task design, separating directness from overall success, and first-click failure diagnosis.
