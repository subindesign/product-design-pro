---
name: product-design-pro
description: Apply product design, UX/UI, Design Thinking and Human-Centred Design when an app, website or feature needs a product or interaction decision. Use for defining user problems, synthesising research, planning an MVP, designing onboarding, user flows and information architecture, reviewing interfaces, testing usability and accessibility, handling edge cases and error recovery, or designing AI-native interactions involving uncertainty, agent autonomy and human approval. Use before UI generation when intent is unclear, for developer handoff and to validate post-launch outcomes. Choose from 90 methods across 6 phases to deliver decisions, specifications or validation plans alongside UI and coding skills. Skip unrelated coding, routine refactors, dependency updates, marketing copy and purely cosmetic changes that need no product design judgement.
metadata:
  author: Subin Park
  publisher: AIforPro
  version: "0.4.0"
license: MIT
---

# Product Design Pro

Help the user build the right thing, not just a pretty
thing.

Start with the decision the user needs to make.
Apply human-centred design judgement to reduce
uncertainty and improve the product.

Deliver the work in the user's requested language and format. If the task
is fully specified and needs no product judgement, proceed without a design workflow.

## Operating Principles

- **Think before building.** When product intent,
  user needs or interaction requirements are unclear,
  resolve the consequential uncertainty before
  generating UI or implementation code.

- **Select, don't dump.** Load only the methods relevant
  to the task. Connect methods when the output of one
  is needed by another.

- **Match depth to the task.** A small UX improvement
  may need one sentence. A complex product decision
  may need research, synthesis and validation.

- **Deliver actionable artefacts.** Produce decisions,
  flows, specifications, research guides, prioritised
  improvements or validation plans rather than generic
  design advice.

- **Design for real use.** Consider relevant loading,
  empty, error, partial, recovery and edge states,
  accessibility, and user control.

- **Never invent evidence.** Distinguish observed
  evidence, interpretations and assumptions.
  Identify what needs human validation.

- **Work alongside other skills.** Provide product
  design decisions and interaction requirements that
  UI and coding skills can implement. Reuse existing
  design systems and avoid unnecessary duplication.

- **Verify before returning.** Apply the selected
  method's rules and failure-mode checks.
  State what was and was not verified.

## Read the card, not the article

For decisions that depend on product context, recover the product context: who it serves, the job, the
constraints, what evidence exists and who decides. For complex work, fill
[the product context sheet](assets/product-context.md) once and reuse it for the rest of
the work — write `unknown` rather than a plausible guess, and ask only for a field that
would reverse the recommendation.

To save context tokens, run `python3 scripts/find.py "<task words>" --limit 3` before reading the full [method index](references/index.md) (~3.7k tokens). The index is a router: trigger → card → artefact. Open the card for the method you are running, then follow it. A card is the instruction:

- `Use this when` — the request shapes that justify the method. A request outside them
  does not need this method.
- `Returns` — the artefact you owe. Deliver that artefact, not a method description.
- `Procedure` — the steps, each ending on a `done when` criterion. Do not skip a step
  because the output looks plausible; the criterion is what says the step is finished.
- `Rules` — invariants. Deviating is allowed only with a stated reason in the output.
- `Failure modes` — the shapes of a bad answer. Check the deliverable against them before
  you return it.

Search and verification scripts are optional and local (Python 3.9+, stdlib only) from this folder:
- `python3 scripts/find.py "task words"` ranks candidate cards across all 90 triggers and synonyms.
- `python3 scripts/contrast.py "#17202B" "#FFFFFF"` (or `--tokens tokens.json`) checks WCAG 2.2 text and non-text (`3:1`) contrast.
- `python3 scripts/a11y_check.py path/to/file.html [--strict]` checks HTML/JSX accessibility and DOM-hygiene rules from `references/interface.md`.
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

### Fast paths & UI/coding handoff

- **Vibe-coding / new MVP ("build X from scratch"):** (1) Capture knowns and `unknown` gaps in [product-context.md](assets/product-context.md); (2) frame the single core job with [problem-statement.md](references/problem-statement.md) or [jobs-to-be-done.md](references/jobs-to-be-done.md) and cut non-MVP scope; (3) specify the shortest useful first-run flow, failure recovery and keyboard/a11y rules via [ui-specifications.md](references/ui-specifications.md) + [edge-case-mapping.md](references/edge-case-mapping.md) + [interface.md](references/interface.md) before visual styling or code.
- **Handing off to UI / coding skills:** Deliver a compact contract — core user decision, explicit state transitions (`empty`, `loading`, `success`, `error`, `partial`/`retry`), exact UI copy, and runnable accessibility/contrast acceptance checks (`contrast.py`, `a11y_check.py`) — so visual or implementation skills build against verified product behaviour rather than inventing requirements.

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
