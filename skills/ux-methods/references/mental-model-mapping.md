# Mental Model Mapping

Phase: Define

Use this when the product's structure and people's expectations disagree: "users keep calling the invoice a statement", "they expect closing the editor to save", "back should go one step back", "our navigation doesn't match how they describe their job", or a usability test where people recover badly from something the team thought was obvious. Also open it before renaming an object or reordering a flow, and after a test failure nobody can explain.

Returns: a two-layer map — the user's model (trigger, sequence, vocabulary, beliefs, emotional checkpoints) overlaid on the system model (screens, objects, states, rules) — with each mismatch typed, evidenced and turned into a proposal.

## Procedure

1. **Name the expectation under investigation.** Take it from a test moment, a support theme or a complaint, and write it as the person states it ("closing the editor saves my work", "back takes me one step"). → done when the expectation is written in their words with the observation it came from.
2. **Elicit before showing the interface.** Ask "walk me through how you do X" with no prototype in front of them and none of your product nouns in the question. Where only test recordings exist, read the expectation from where they hesitated or backtracked, not from what they clicked. → done when the elicitation record uses no label copied from the interface.
3. **Record four fields per participant: trigger, sequence, vocabulary, feeling.** Trigger is what starts the job; sequence is the order they describe, even when it differs from the system's; vocabulary is the noun they use for each of your objects; feeling is where confidence rises or falls. → done when every participant has all four fields and the nouns are quoted verbatim.
4. **Build the user layer from eight to ten varied sessions.** Cluster statements into stages and keep the counts behind each cluster. Below that, mark the model provisional and treat it as a lead. Look for intent and triggers, not only order — people narrate looping work as a straight line. → done when the user layer states its evidence base and each cluster cites sessions.
5. **Write the system layer from the product itself.** Objects, states, screens, rules, and the assumption each step makes about what the person already knows. Read it off the build or the flow file, not from memory. → done when every system node names a screen or state that exists.
6. **Overlay and type every mismatch.** Four types: `missing` (the person expects a step the system has none for), `extra` (the system requires a step their model lacks), `renamed` (same object, different noun), `reordered` (same steps, different order). → done when each mismatch carries a type, the participant quote and the system element.
7. **Test each mismatch against experience level.** A first-timer and a daily user hold different models of the same screen; state which segment the mismatch belongs to and how the other differs. → done when every mismatch names its segment.
8. **Propose the smallest change and the check that settles it.** A label, an order, a visible state or a recovery path — the element that changes, and the test that would confirm the model now matches. Do not redraw the flow before the mismatch is typed. → done when each proposal names its element and its confirming test.

## Output

```md
**Expectation:** "back takes me one step" · **Evidence:** 3 sessions + 1 support theme · **Base:** 9 sessions, Feb–Mar 2026
**Segments:** first-time (n=5) · daily (n=4)

| Stage (user) | What they believe / say | System element | Type | Segment | Proposal | Check |
|---|---|---|---|---|---|---|
| Leave the editor | "closing keeps my draft" | Close modal discards it | missing state | all | keep draft, say so on close | 5-person test: reopen after close |
| … | | | | | | |

**User layer** — trigger → stages, quote and session count per stage.
**System layer** — screens and states in the product's own nouns.
**Mismatches** — type · sessions affected · consequence (recovery cost, perceived breakage).
**Provisional** — clusters below the evidence floor, listed as leads for the next round.
```

Acceptable when no mismatch appears without a quote and a system element, and no proposal redraws a flow before its mismatch has a type.

## Rules

- A mental model is belief, not behaviour: record what people expect to happen, then separately what happened.
- Elicit before exposing your interface; your labels contaminate the model you are trying to read.
- Eight to ten varied sessions before a cluster counts as a model; fewer is a lead, labelled as one.
- Quote the vocabulary verbatim — noun mismatches are the cheapest fix and the easiest to miss.
- Classify before proposing; a mismatch without a type becomes a redesign proposal with no target.
- Do not flatten the model into a task flow; triggers and beliefs sit outside the sequence.

## Failure modes

- **Mapping the interface as the model.** Screens redrawn and called a user mental model. Fix: build the user layer from talk before opening the product.
- **Leading questions.** "You'd expect it to save, right?" returns your own model. Fix: ask what happened last time and what they did next.
- **Thin evidence.** Two interviews turned into a stack of stages. Fix: mark provisional, list as a lead.
- **Linear by default.** Step 1 → 2 → 3 imposed on looping work. Fix: keep triggers and recovery loops as their own branches.
- **Fixing before diagnosing.** A redesign with no typed mismatch. Fix: classify first, then change the smallest element.

## Switch or chain

- **Switch to:** [Information Architecture](information-architecture.md) when restructuring menus and sitemaps; [Task Analysis](task-analysis.md) when breaking down the concrete steps inside one multi-step workflow.
- **Pairs with:** [User Interview](user-interview.md), [Information Architecture](information-architecture.md), [UX Writing](ux-writing.md), [Tree Testing](tree-testing.md).

## Source

[AIforPro method article](https://aiforpro.ai/mental-model-mapping-prompts/). Video notes: [mental models and the back button](https://www.youtube.com/watch?v=nAgXISssAws) — supplies the belief-not-fact definition, the modal and new-tab back-button failures, and the recovery cost of a mismatch.
