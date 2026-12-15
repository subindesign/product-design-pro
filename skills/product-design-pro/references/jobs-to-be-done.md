# Jobs-to-be-Done (JTBD) Mapping

Phase: Define

Use this when a team is defining users by demographics or feature requests instead of the progress people are trying to make: "write JTBD for this product", "what job are customers hiring us for", "why do users switch away from our tool", "our personas feel generic and don't guide product decisions", "what workarounds are people using today", or when competing feature ideas need grounding in real switching behaviour.

Returns: a grounded JTBD map — core job statement, triggering circumstances, job stories, the four switching forces (push, pull, anxiety, habit), current workarounds and the hiring/firing criteria evidenced by research.

## Procedure

1. **Anchor on a real switching or struggle event, not an abstract persona.** Identify the observable moment a person sought a new solution, improvised a workaround or abandoned an existing one. If no interview or behavioural data exists, mark every unverified force `hypothesis` and plan the interviews first. → done when the analysis names the concrete triggering situation and its evidence source.
2. **Write the core job without naming a product or feature.** Express the stable progress the person wants in verb-object-context form ("reconcile team expenses before month-end without chasing receipts"). → done when the job statement would still make sense if your product did not exist.
3. **Separate functional, emotional and social dimensions.** Record what must get done (functional), how the person wants to feel or avoid feeling (emotional), and how they want to be seen by peers or stakeholders (social), citing evidence for each. → done when each dimension carries sourced observations or is explicitly marked `unknown`.
4. **Write testable job stories.** Format as `When [specific triggering situation], I want to [motivation/progress], so I can [expected outcome]` — keeping context and causality intact rather than collapsing into vague user stories. → done when each job story names a verifiable trigger and observable outcome.
5. **Map the four forces of progress (switching dynamics).** Document `Push` (pain of the current state), `Pull` (attraction of a better outcome), `Anxiety` (fears about adopting something new) and `Habit` (inertia of the current workaround). → done when all four forces contain concrete, attributed entries — including the anxieties and habits blocking adoption.
6. **Inventory real competitors — including non-consumption and workarounds.** Spreadsheets, email threads, phone calls, doing nothing or hiring an assistant often beat software features. Record the cost of each workaround (time, errors, rework, risk). → done when at least one non-software workaround or status-quo substitute is analysed beside direct rivals.
7. **Define hiring and firing criteria and link to product bets.** State the measurable conditions under which a user "hires" a solution (adopts and keeps using it) or "fires" it (churns back to the workaround), then map which current gaps violate those criteria. → done when every recommended product bet targets a named force or firing trigger.

## Output

### Worked example · editorial simulation

**Core job.** Keep a shared household stocked before a trip without buying twice. P2 and P5 described the last trip in May interviews I2 and I5.

|Dimension|Evidence|Design implication|
|---|---|---|
|Functional|P2 checked the fridge, then texted a list (I2)|Make remaining items visible|
|Emotional|P5 reported relief after a reply (I5)|Test a visible acknowledgement|
|Social|Neither interview covered peer perception|Leave unknown|

When leaving work, I want to know what has already been bought so I can skip a duplicate stop. Duplicate purchases push P2 away from chat. Immediate updates attract P5, stale lists cause anxiety and an existing family thread sustains the habit. Test the switch with a shared list. Hire if updates survive a weak connection, abandon if a stale item causes another duplicate.

Acceptable when a team can tell why people stick with their current workaround, what triggers a switch, and which product change reduces anxiety or solves the core struggle without inventing user quotes.

## Rules

- Keep solutions, UI widgets and feature names out of the core job statement.
- Every force and job story must trace to observed behaviour or be visibly tagged `hypothesis`.
- Always include non-software workarounds and doing nothing as real competitors.
- Anxiety and habit are as decisive as push and pull; a JTBD map that only lists benefits is advocacy.
- Pair JTBD with behavioural segments rather than replacing necessary role or accessibility constraints.
- Never fabricate switch interviews; if no evidence exists, output the switch-interview plan and mark the map provisional.

## Failure modes

- **Feature disguised as a job.** "When I open the app, I want a dark-mode toggle so I can use dark mode." Fix: step up to the underlying situation and progress being sought.
- **Missing anxiety and habit.** Listing only pains and desired benefits, then wondering why users do not adopt. Fix: capture switching fears, migration effort and status-quo comfort explicitly.
- **Armchair JTBD.** Filling all four forces from team assumptions without talking to recent switchers. Fix: label every unverified cell `hypothesis` and run [User Interview](user-interview.md).
- **Direct-competitor tunnel.** Comparing only SaaS rivals while ignoring the spreadsheet 70% of users actually rely on. Fix: include the dominant workaround in the hiring/firing comparison.
- **Too broad to act on.** "Manage my business better." Fix: narrow to one triggering circumstance and one measurable outcome.

## Switch or chain

- **Switch to:** [Persona Development](persona-development.md) when you need behavioural archetypes across distinct user groups and constraints; [Value Proposition Canvas](value-proposition-canvas.md) when testing product-market fit against an existing value claim.
- **Pairs with:** [User Interview](user-interview.md), [Problem Statement](problem-statement.md), [Opportunity Mapping](opportunity-mapping.md), [Competitive Analysis](competitive-analysis.md).

## Source

[AIforPro method article](https://aiforpro.ai/jobs-to-be-done-prompts/) plus [NN/g Personas vs. Jobs-to-Be-Done](https://www.nngroup.com/articles/personas-jobs-be-done/) — supplies the distinction between static role profiles and situational job motivations, when JTBD complements personas, and how job stories frame product decisions around user progress.
