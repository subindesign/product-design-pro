---
name: ux-methods
description: "Apply human-centred UX/UI and product design methods to a real decision. Use for UX research, synthesis, product strategy, information architecture, journey mapping, interface design, design critique, accessibility reviews, interaction specs, usability testing, developer handoff and post-launch measurement. Choose a suitable method and deliver the artefact, not a prompt or a lecture. Skip unrelated coding and generic marketing requests."
metadata:
  author: Subin Park
  publisher: AIforPro
  version: "0.3.0"
license: MIT
---

# UX Methods

Start with the decision the user must make. A method is a way to reduce uncertainty, not a compulsory ceremony. Deliver the work in the user's requested language and format.

## Read the card, not the article

Before the first method, recover the product context: who it serves, the job, the
constraints, what evidence exists and who decides. If it is not in the brief, fill
[the product context sheet](assets/product-context.md) once and reuse it for the rest of
the work — write `unknown` rather than a plausible guess, and ask only for a field that
would reverse the recommendation.

[The method index](references/index.md) is a router: trigger → card → artefact. Open the card
for the method you are running, then follow it. A card is the instruction:

- `Use this when` — the request shapes that justify the method. A request outside them
  does not need this method.
- `Returns` — the artefact you owe. Deliver that artefact, not a method description.
- `Procedure` — the steps, each ending on a `done when` criterion. Do not skip a step
  because the output looks plausible; the criterion is what says the step is finished.
- `Rules` — invariants. Deviating is allowed only with a stated reason in the output.
- `Failure modes` — the shapes of a bad answer. Check the deliverable against them before
  you return it.

Search and verification scripts are optional and local (Python 3.9+, stdlib only) from this folder:
- `python3 scripts/find.py "task words"` ranks candidate cards across all triggers and synonyms.
- `python3 scripts/contrast.py "#FG" "#BG"` (or `--tokens tokens.json`) checks WCAG 2.2 text and non-text (`3:1`) contrast.
- `python3 scripts/sample_size.py ab|eval|survey ...` computes A/B sample sizes, z-test p-values and survey sizing.
- `python3 scripts/sus.py [--details] < scores.csv` computes SUS `n`, `mean`, `sd`, `min`, `max` and 95% CI.

## Route by the question, not a fixed sequence

| Decision | First move | Change direction when… |
| --- | --- | --- |
| Who struggles and why? | [Interview](references/user-interview.md) for past behaviour, [JTBD](references/jobs-to-be-done.md) for switching forces, [journey map](references/customer-journey-mapping.md) for handoffs | A failure is reproducible: watch the task instead of asking opinions. |
| Which problem deserves investment? | [Problem statement](references/problem-statement.md), [UX goals](references/ux-goals.md) | A goal describes a feature: recover the user outcome before prioritising. |
| Which approach could work? | [How might we](references/how-might-we.md), [sketch alternatives](references/sketching-concepts.md) | Alternatives differ only in colour: vary commitment, sequence or information instead. |
| What do rivals do with this job? | [Competitor feature analysis](references/competitor-feature-analysis.md) for per-task evidence, [competitive analysis](references/competitive-analysis.md) for position | The comparison is a hypothesis about users: it needs user evidence, not more screenshots. |
| How should this work on screen? | [Interface craft](references/interface.md), [UI specifications](references/ui-specifications.md) | A familiar component already fits: reuse its behaviour and tokens. |
| How should an AI feature or agent behave? | [AI trust & uncertainty](references/ai-trust-and-uncertainty.md) for outputs; [agent autonomy](references/agent-autonomy-and-approval.md) for multi-step actions | Irreversible side effects need explicit preview and confirmation, never silent retries. |
| What is wrong with this screen? | [Heuristic review](references/heuristic-evaluation.md) for risks; [usability study](references/usability-testing.md) for observed behaviour; [tree testing](references/tree-testing.md) for IA findability | A screenshot cannot show focus, latency or hidden states. Mark these unverified. |
| Why did completion fall? | [Funnel analysis](references/funnel-analysis.md) with event data; otherwise specify instrumentation | The cause is unknown: propose a falsifiable test, not a cosmetic fix. |
| Is this ready to ship? | [Handoff](references/developer-handoff.md), [accessibility QA](references/accessibility-qa.md) | A critical path is inaccessible or a destructive action is ambiguous: flag it as a blocker. |
| Did it work? | [Adoption](references/adoption-metrics.md), [iteration planning](references/iteration-planning.md) | A proxy improves but the task outcome worsens: investigate harm before scaling. |

For a connected brief, pass the actual output of one method into the next. Stop once the decision is supported or more evidence requires a human. See [worked cases](references/cases.md) for examples of changing course.

## Hold the evidence line

- Separate observed evidence, interpretation and hypothesis, and keep contrary evidence.
- Never invent a quote, participant, screen state, metric, baseline, benchmark or test run.
  Where the material cannot support the artefact, say which field is empty and what would
  fill it — then deliver the plan instead of a fabricated result.
- Date and attribute external observations (competitor screens, reviews, published
  research). An undated comparison cannot be checked later.
- Mark `absent` and `inaccessible` as different findings, always.
- Remove identifying details from evidence. Do not recruit, contact users, publish or collect
  live data without permission.

## Deliver and verify

- Lead with the artefact or the decision. Give the rationale and the most consequential
  trade-off after it. For a critique, cite the exact element, consequence, fix and
  verification step in priority order.
- Before returning, re-read the card's `Failure modes` and confirm the deliverable does not
  match any of them; if one applies on purpose, say so.
- For a screen or flow, use [interface craft](references/interface.md). If asked to build,
  implement within the existing system and exercise the main path and recovery if tools
  permit. Describe only checks actually run.
- For handoff or multi-method work, use only the applicable sections of [the decision sheet](assets/decision.md). End with one practical next check and its decision rule. For a small edit, the revised text alone may be enough.
