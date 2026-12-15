# Competitor Feature Analysis

Phase: Ideate

Use this when the request needs to know how other products solve the same job: "what do competitors do for X", "where are the gaps", "benchmark this flow", "what should we build differently", or a roadmap/differentiation decision where the alternative is assumed rather than observed.

Returns: a feature-by-task matrix over 2–4 products, an evidence log, and opportunity statements — not a feature list.

## Procedure

1. **Name the decision and the job.** Write the single user job being compared and the decision the matrix must inform, in the user's own words where they exist. → done when the brief holds one sentence of the form "decide X by comparing how these products do Y".
2. **Fix the competitor set before looking.** Two to four products: the closest direct rivals first, then one aspirational or innovator. With no direct rival, compare the substitute that solves the same need — a spreadsheet, a phone call, doing nothing. → done when every product has a one-line reason for inclusion and the set is closed; products are not added mid-analysis because an interesting screen appeared.
3. **Choose the evaluation mode, and state its bias.** *Competitive review* — an expert scores each product against a rubric written before scoring; fast, needs no participants, biased when there is no user data behind it. *Competitive testing* — realistic tasks run on your design and theirs, observing behaviour; objective, but needs recruitment, a plan, and two to three products per participant at most. → done when the mode, its cost and its known bias are recorded at the top of the output.
4. **Run the same tasks in every product.** Two to three core tasks, one scenario, comparable account tier or plan, and the same entry point. For competitive testing, randomise the order per participant. → done when every product has an entry for every task; an unobservable step is recorded as `inaccessible`, never left blank or guessed.
5. **Score against the rubric, per task.** Reuse the criteria set in step 3 across all products: discoverability, control and reversibility, feedback, error prevention, and effort (steps, waits, re-entry of data). Record the score and the observation that justifies it. → done when each cell carries both a score and a one-line observation; a score with no observation is deleted.
6. **Separate what you saw from what you concluded.** Three columns of truth: observed (step, screen, text, timing), stated (the product's or the user's claim), inferred (your interpretation). → done when no inferred claim sits in an observed column, and every inference is labelled as one.
7. **Cluster, then synthesise.** Group by job stage (onboarding, navigation, feedback, recovery) and mark each pattern `standard`, `differentiated`, or `poorly executed`. → done when every cluster ends in an insight sentence that names a user expectation, not a product.
8. **Convert to opportunities and a position.** Turn each insight into a problem-centric "how might we" that does not presume a feature, then name what to copy as convention, what to adapt, and what to reject, each tied to your own constraints. → done when every opportunity traces to an insight, and every keep/reject decision states its reason.

## Output

### Worked example · editorial simulation

**Should we invest in export history?** Same owner task and sample file, 6 June 2026. Score 2 for independent completion, 1 with a workaround and 0 for observed failure. U means inaccessible.

|Task|Pine Basic|Cedar Basic|Evidence|
|---|---|---|---|
|Find yesterday’s export|2, Recent|1, search email|Recordings P1 and C1|
|Recover its settings|2, Reuse|U, premium screen|P2 and C2|

Pine supports both tasks in this tier. Cedar’s paid capability is unknown. Do not total unequal task coverage. Four of six support interviews describe repeating settings. Test reusing them before copying either history layout. Request a licensed Cedar walkthrough if parity matters.

Where the user wants a specific artefact instead (comparison table, gap list, pro/con list, persona synthesis), keep the same evidence discipline and produce that artefact.

## Rules

- Keep inaccessible tasks unscored. Report missing coverage before comparing totals and distinguish absence of access from an observed feature gap.

- One job, one scenario, one tier across products. A different account plan silently changes the comparison.
- Date every observation and keep the screenshot or file reference that supports it. Undated comparison evidence cannot be re-verified.
- `Absent` and `inaccessible` are different findings. Collapsing them turns a paywall into a product gap.
- Parity is not demand, and a gap is not an opportunity — the opportunity earns its place from user evidence, not from a rival's missing button.
- Aim to beat the pattern, not to copy it. Copy conventions only where they reduce learning cost.
- In competitive testing, randomise the order and ask for a final comparison at the end of the session; do not present which product is yours until they have used all of them.

## Failure modes

- **Feature dumping.** A list of what each product has, with no intent, flow or consequence. Fix: every row must answer "so what changes in our design decision".
- **Surface UI only.** Judging colours and layout while ignoring flow, feedback and recovery. Fix: score per task, not per screen.
- **No synthesis.** Findings end at observation. Fix: no insight may be accepted without an opportunity statement attached.
- **Naming a winner.** Reporting which design "won" instead of what to change in yours. Fix: close with a position and the next check.
- **Inventing the comparison.** Presenting a plausible matrix for products you did not actually open, or users you did not observe. Fix: state `inaccessible` and, if the matrix cannot be grounded, deliver a comparison plan instead of results.

## Switch or chain

- **Switch to:** [Competitive Analysis](competitive-analysis.md) when the question is strategic positioning rather than how rivals execute one task; [Usability Testing](usability-testing.md) before treating a rival pattern as proven.
- **Pairs with:** [Competitive Analysis](competitive-analysis.md), [Sketching Concepts](sketching-concepts.md), [Presenting Design Alternatives](presenting-design-alternatives.md).

## Source

[AIforPro method article](https://aiforpro.ai/competitor-feature-analysis-prompts/). Video notes from the embedded NN/g talks: [competitive usability evaluation](https://www.youtube.com/watch?v=-QcXA-he-no) and [competitive evaluation](https://www.youtube.com/watch?v=Rz_sgo4JBFo) — they supply the review-versus-testing split, the 2–4 product limit, per-participant ordering and the no-direct-rival substitution case.
