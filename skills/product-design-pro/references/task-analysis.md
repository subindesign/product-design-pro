# Task Analysis

Phase: Define

Use this when a multi-step job is described as painful: "this flow takes forever", "people give up at step 2", "they keep a spreadsheet open alongside the app", "support ends up doing it for them", or a request to redesign, spec or instrument a workflow — onboarding, checkout, claims, returns. Open it when the ask names a screen, because the real task usually starts before that screen and ends after it.

Returns: a hierarchical task map for one scenario — actions in time order with intent, system response, prerequisites, what must be carried between steps, friction with its evidence, and a disposition per step.

## Procedure

1. **Write the scenario as an outcome, not a feature.** One sentence naming the actor, the starting state and the finish line ("a returning customer disputes a charge and has the money back"), with no screen or feature nouns. If the request names a screen, ask what the person was trying to finish when they opened it. → done when the scenario states actor, start and finish, and contains no interface noun.
2. **Fix the observation source.** One real attempt beats any description: a session recording, a support call, a diary entry, or a walkthrough where you ask "show me how you do it today". Ask them to ignore the product you are designing and watch the fallback tools — spreadsheets, notes, chat threads — because the workaround is where the task really lives. With no access, mark the map `reconstructed` and every step unverified. → done when each step records its source: observation date, recording reference, or `reconstructed`.
3. **Record actions in time order, one row each.** Verb-first action, the intent behind it, what the system showed, and what the person had to look at or remember. Include the waits, the re-entry of data and the moments they left the screen. → done when every action has its intent and system response, and off-screen work appears as steps rather than gaps.
4. **Add prerequisites and decisions.** For each branch, the condition that must hold before the step can start (account, document, permission, prior approval) and the choice the person has to make. Where both novice and expert routes exist, record where they diverge. → done when every decision lists its options and every option its prerequisite.
5. **Mark what is carried between steps.** Reference numbers, documents, amounts, states held in memory or in a second window. This is where a multi-step task accumulates its hidden cost, and where a step gets skipped or re-entered. → done when each step lists what it hands the next, and those items sit in one visible column.
6. **Annotate friction with its evidence.** Delays, repeated entry, dead ends, errors and recovery loops; each with the quote, timestamp or call note that supports it. A friction mark without evidence is deleted. → done when every friction cell carries an observation reference and none says only "confusing".
7. **Count from the map, not from memory.** Steps, screens, tools, hand-overs, re-entry events and waits; drop-off only where the data exists, never estimated. → done when the summary line derives its numbers from the rows above it.
8. **Decide what to remove and what to keep.** Mark every step `keep`, `merge`, `automate` or `remove`; leave any check that prevents an irreversible or safety error even when it looks like friction. → done when every step has a disposition and each `remove` names the risk it does not create.

## Output

### Worked example · editorial simulation

**Replace a lost membership card · current task.** Member already signed in with access to email. Walkthrough W2, 6 May.

|Step and intent|System response|Carry and evidence|Decision|
|---|---|---|---|
|1.1 Find member ID|Portal directs member to email|Remember message subject, W2 00:20|Avoid channel switch|
|1.2 Retrieve ID|Email displays eight digits|Copy digits back, W2 01:05, second lookup at 01:30|Test account lookup|
|2 Confirm address|Portal displays delivery address|Verify address, W2 02:10|Keep confirmation|

Two handovers, portal to mail and back. Verify identity requirements before removing the lookup. A postal fulfilment step from the process chart remains reconstructed and has no observed friction.

Acceptable when every friction claim carries its evidence, the carries-between column is populated, and a reader can count the hand-overs without recounting the narrative.

## Rules

- One scenario per map; a second scenario gets a second map, because merged maps hide the branch where people actually fail.
- Record what people did, not what the process diagram says they should do — the gap between the two is the finding.
- Keep reconstructed steps visible and unverified. Record friction only with an observation reference.
- Keep necessary checks — identity, payment, irreversible actions — even when they cost steps.
- Reconstructed maps stay labelled `reconstructed`; they are a hypothesis list for the next observation.
- Count steps, tools and hand-overs from the map, never from memory.

## Failure modes

- **Interview instead of observation.** Asking people to describe the workflow and recording the description as fact. Fix: ask for a walkthrough, and mark anything described rather than seen.
- **Vague scenario.** "Improve checkout" with no start or finish, producing a map with no boundaries. Fix: actor, start, finish, written before mapping begins.
- **Frontstage only.** Steps that stop at the screen, missing the spreadsheet, the phone call, the colleague. Fix: include every tool and hand-off, inside and outside the product.
- **Novice and expert flattened.** One flow for both, so a fix helps one group and slows the other. Fix: mark divergences, or map twice.
- **Optimising away the check.** Cutting the verify or confirm step to reduce the count. Fix: name the risk each removal does not create, and keep the ones that do.

## Switch or chain

- **Switch to:** [Customer Journey Mapping](customer-journey-mapping.md) for cross-channel lifecycle stages; [Edge Case Mapping](edge-case-mapping.md) for system failures and interruptions along those steps.
- **Pairs with:** [Mental Model Mapping](mental-model-mapping.md), [Wireframing](wireframing.md), [Usability Testing](usability-testing.md), [Edge Case Mapping](edge-case-mapping.md).

## Source

[AIforPro method article](https://aiforpro.ai/task-analysis-prompts/). Video notes: [task analysis through observation](https://www.youtube.com/watch?v=Z8wYKy3fl5s) — supplies the "show me how you do it today" framing, the workaround and shadow-spreadsheet evidence, and mapping each task step to the screen that supports it.
