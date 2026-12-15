# 5 Whys

Phase: Define

Use this when a failure keeps recurring and the team already has its explanation: "why do people abandon at step three", "find the root cause of the churn spike", "the team says it's the redesign, is it", "this bug keeps coming back after every fix". The tell is a stated cause offered before any investigation — a redesign, a training gap, a lazy cohort — with no evidence behind it, or a fix shipped twice without moving the number.

Returns: a numbered causal chain with a mechanism and an evidence state on every link, the countermeasure that each root cause justifies, and the reframed problem — not a single declared root cause.

## Procedure

1. **Write the event, not the complaint.** Fix the starting statement to a dated, counted, located event with an artefact behind it: the rate, the population it came from, the window, and the dashboard or export it was read from. A stakeholder's account is an input, not the event; record who said it and mark it unverified. → done when the opening statement carries a date range, a population, a rate and a dashboard reference, and contains no solution.
2. **Find the point of occurrence before asking why.** Work the problem-solving funnel down first: get facts, look at how the work actually happens, then name the direct cause, which is a problem in its own right. Asking why of a vague complaint produces a chain about the complaint. → done when the first link is a direct cause in a specific flow, not the headline metric.
3. **Run one chain per mechanism.** Each answer must name a mechanism that could be true or false and could be checked. When two candidates both fit, branch into two chains instead of picking the tidier story. → done when every link states a mechanism and how it would be checked, and competing explanations exist as separate chains.
4. **Label the evidence state of every link.** Three states: `observed` (log, recording, artefact, verbatim), `stated` (someone's account), `inferred` (your reasoning). An inferred link is allowed; an inferred link presented as observed is not. → done when each link carries a state and every `inferred` or `stated` link names the test that would settle it.
5. **Read the chain backwards as a therefore test.** If the lower link is true, does the one above it therefore follow? A chain that reads downwards but breaks upwards is two stories joined by adjacency. → done when the reverse reading produces no non-sequitur, or the break is marked as a gap.
6. **Stop on the actionable or the unsupported.** Five is not a quota — three or eight is fine. Stop at the first cause you could act on, the first link outside your influence (vendor, policy, upstream process), or the first link you would have to invent. Record which of the three stopped it. → done when the chain ends with a named stopping reason, and its depth equals the number of evidenced links.
7. **Pair each root cause with a countermeasure and a check.** One countermeasure per root cause, the function that owns it, and the observation that would show it worked, with a re-measure date. A countermeasure that cannot fail its own check is decoration. → done when every root cause has a countermeasure, an owning function, a signal and a date.
8. **Reframe the problem without the fix.** Convert the chain into a user-centred problem statement or "how might we" that does not encode the countermeasure, so ideation is not narrowed to the answer you already chose. → done when the reframed statement names a person and a need and could be satisfied more than one way.

## Output

### Worked example · editorial simulation

**Event E1.** In build 4.2, three of twelve print jobs finished without the expected pages. Decide whether to replace the printer.

|Why|Mechanism and status|Test|
|---|---|---|
|1|All three jobs contained selected pages only, confirmed by spool manifest M1|Compare requested and rendered page IDs|
|2a|Two jobs retained the last range, reproduced by reopening the dialog on build 4.2|Print pages 2–3 then open a different document|
|2b|The third may have a malformed range, unknown because its input trace is missing|Repeat with the same document and capture range validation|

Stop at the unverified branch. A retained range explains partial output without requiring a hardware fault. Reset the range on document change and rerun 2a. Investigate 2b separately if pages remain missing.

Acceptable means: a reader can rerun the tests from the artefact column, the branching causes are still visible, and the countermeasure follows from the last link rather than from the first.

## Rules

- Every link is either evidenced or explicitly marked as a hypothesis awaiting a test.
- One chain per mechanism; never merge two explanations into a single sequence to make the story shorter.
- Five is not a quota. A three-link chain that holds beats a five-link chain that is invented at the bottom.
- Name the stopping point and its reason in the artefact, so the next person knows what was not investigated.
- The countermeasure belongs to the root cause, not to the symptom that started the conversation.

## Failure modes

- **Band-aid, or five for the sake of five.** The chain stops at the second why where the fix is cheap, or runs past the last evidenced link to reach the expected depth. Fix: require a stopping reason and reject "it's a UI issue" as a terminal link without evidence.
- **Leading the answers.** The question smuggles the cause: "why did they not see the button". Fix: ask why of the behaviour, then test candidate mechanisms against artefacts.
- **Story promoted to cause.** A plausible narrative is reported as a proven root cause and drives a rebuild. Fix: label the link `inferred` and name the cheapest test before any design work starts.
- **Only looking inside the product.** The chain terminates on an interface fault when the cause sits in policy, operations or a vendor. Fix: allow links outside UX and mark the handoff to whoever owns them.
- **Reframing that keeps the fix.** The new problem statement quietly restates the countermeasure, so ideation has one option. Fix: check that two materially different responses could satisfy the reframed statement.

## Switch or chain

- **Switch to:** [Funnel Analysis](funnel-analysis.md) when the drop-off location itself is not yet measured; [Service Blueprint](service-blueprint.md) when the root cause spans backstage teams and systems.
- **Pairs with:** [Pain Point Analysis](pain-point-analysis.md), [Problem Statement](problem-statement.md), [Post-Launch Retrospective](post-launch-retrospective.md).

## Source

[AIforPro method article](https://aiforpro.ai/5-whys-prompts/) plus video notes: [5 Whys and the causal chain](https://www.youtube.com/watch?v=SrlYkx41wEE) — supplies the problem-solving funnel ordering (facts and observation first, point of occurrence before the whys), the Taiichi Ohno machine example with its strainer countermeasure, the "sometimes three, sometimes eight" depth, and the therefore-chain read back upwards to test the sequence.
