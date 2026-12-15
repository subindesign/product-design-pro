# Design Heuristics

Phase: Prototype

Use this when the same design argument keeps being re-litigated and the team needs rules rather than opinions: "what is our rule for destructive actions", "the spacing is inconsistent between screens", "review this against Nielsen's heuristics", "which of these is worse", or a design review that turns into a debate about taste. Also when a design-system update needs a stated principle behind it.

Returns: a short set of house heuristics — each with trigger, instruction, exception and two worked components — plus a findings table from applying them, every finding carrying an observation, a severity and the rule it is measured against.

## Procedure

1. **Name the repeated decision.** Identify the choice that recurs across screens and gets settled ad hoc each time: how a save is confirmed, where an action sits in a list, what a destructive control looks like. Take it from review comments, inconsistency reports or the design system's issue list. → done when one sentence names the decision, the screens it appears on and the cost of deciding it differently each time.
2. **Fix the governing set before evaluating anything.** Inherited rules first — Nielsen's ten usability heuristics, or the platform's own guidelines for a native app — then the house rules this product needs beyond them. One set across the review, so findings stay comparable. → done when the set is listed and each rule is one sentence, not an adjective.
3. **Write each house rule with its trigger, instruction and exception.** Keep explicit requirements intact. A narrower trigger needs approval and evidence. The trigger is the situation the rule fires in and the instruction is what to do; the exception names the competing heuristic that wins and when — error prevention overriding consistency, for example. → done when a developer could apply the rule to an unseen screen and reach the same decision.
4. **Demonstrate the rule on two components.** One that follows it and one at the boundary where it nearly breaks, so the edge of the rule is visible rather than implied. → done when both examples sit beside the rule in the document and neither needs a narrative to be understood.
5. **Walk the flows screen by screen against the set.** Record the element, the state and the exact copy you saw before writing any verdict. Work the key flows only; ten rules across twenty screens produces fatigue, not coverage. → done when every screen in scope has a row per rule, and unreviewed screens are listed as out of scope rather than left blank.
6. **Tag severity against a local threshold.** `blocker` when the task cannot be completed, `major` when it is completed with risk or repeated effort, `minor` when it costs a detour, `cosmetic` when it is appearance alone. → done when every severity is justified by the observation on the same row, and any row without an observation is deleted.
7. **Cluster by root cause, then triage.** Ten screens missing the same status message are one issue with one fix. Order the clusters by risk to the user, frequency, impact and ease of fix. → done when each cluster has one root cause, one fix and a rank another designer could argue with.
8. **Handle deliberate violations as exceptions, not accidents.** Where the design knowingly breaks a rule, record why, what evidence supports it, and which test would show it was wrong. A rule of thumb allows few exceptions, and none of them should be assumed to apply to this design. → done when every violation is either fixed or listed as an exception with the evidence it will be judged on.
9. **State the limit of the method.** Heuristics are grounded in how interfaces generally work, not in what these users actually did. Route each open question to a test that would answer it. → done when every finding that needs user evidence carries a proposed test, and no finding is presented as a usability result.

## Output

### Worked example · editorial simulation

**Editor feedback rules · review build 16, 12 June.** Decide where to communicate operation status.

|Rule and trigger|Two applications|Exception|
|---|---|---|
|H1 Show progress by the affected object during a wait|Save beside document title, upload beside attachment|If leaving with unsaved changes use H2|
|H2 Warn on departure with unsaved changes, including pending or failed saves|Warn before closing an unsaved draft or leaving an incomplete upload|Allow immediate exit once the latest version is confirmed saved|

|Observed in build|Severity and rule|Correction and check|
|---|---|---|
|Save spinner appears only in footer, editor E2|Medium, H1|Place Saving by title and confirm Saved follows acknowledgement|
|Close discards pending image, editor E3|High, H2|Offer Stay and verify upload continues|

These observations justify checks. Whether people miss the footer still needs observation.

Acceptable means every finding can be re-observed on the stated screen, every fix names the rule it satisfies, and the document survives a handover to someone who was not in the review.

## Rules

- Anchor every rule in an observed decision, never in a preference. A rule with no example on a real screen is a slogan.
- Keep the observation and the verdict in separate columns; a severity with no observation is deleted, not softened.
- Apply the same rule set to every screen in the review, including the ones the designer considers finished.
- Name the exception and the competing heuristic when a rule is broken deliberately; silence turns an exception into an inconsistency.
- Never present a heuristic finding as user evidence. It is a hypothesis with a plausible mechanism, and it needs a test.
- Stop at findings and fixes; priority beyond a defensible ranking belongs to whoever owns the roadmap.

## Failure modes

- **Rules as taste.** A set of adjectives — clean, modern, intuitive — that cannot be applied twice. Fix: rewrite each as trigger, instruction and exception, and test it on two components.
- **Mechanical application.** Every rule enforced everywhere, including where error prevention or accessibility should win. Fix: attach the exception to the rule, and record deliberate violations with their evidence.
- **Rule of thumb treated as law.** Assuming this design is one of the rare justified exceptions without testing it. Fix: if the design breaks a heuristic, schedule the test before launch and say so.
- **Sweeping the whole product.** Twenty screens against ten rules, ending in an unusable list. Fix: scope to the flows where friction costs most, and declare the rest out of scope.
- **Findings without priority.** A long list with no root-cause clusters and no rank. Fix: cluster by cause, rank by risk, frequency, impact and effort, and drop duplicates.

## Switch or chain

- **Switch to:** [Heuristic Evaluation](heuristic-evaluation.md) when auditing a concrete screen or flow rather than defining house design principles; [Design Language](design-language.md) when standardising vocabulary and interaction idioms.
- **Pairs with:** [Heuristic Evaluation](heuristic-evaluation.md), [Design Rationale](design-rationale.md), [Design System / Component Use & Adoption](design-system.md).

## Source

[AIforPro method article](https://aiforpro.ai/design-heuristics-prompts/) plus video notes: [heuristic evaluation](https://www.youtube.com/watch?v=6Bw0n6Jvwxk) — supplies the definition of a heuristic as a broad rule of thumb with few exceptions, the warning not to assume your design is one of them without substantial user testing, and the point that the ten heuristics endure because they rest on the basics of human behaviour.
