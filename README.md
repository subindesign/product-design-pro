# Product Design Pro

**Build the right thing. Not just a pretty thing.**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Methods](https://img.shields.io/badge/Methods-90-blue.svg)](#browse-by-design-thinking-phase)
[![Design Phases](https://img.shields.io/badge/Design_Phases-6-blue.svg)](#browse-by-design-thinking-phase)
[![AIforPro](https://img.shields.io/badge/Built_by-AIforPro-black.svg)](https://aiforpro.ai)

Your AI can write code and generate beautiful interfaces. But does it know what to build, why it matters and how real people will use it?

**Product Design Pro** gives your AI agent the judgement and practical methods of a product designer. It draws on **90 design methods across 6 phases** of Design Thinking and Human-Centred Design.

Built by [AIforPro](https://aiforpro.ai) for vibe coders, designers, software engineers and product teams.

## Quick Install

```bash
npx skills add subindesign/product-design-pro
```

For [Agent Skills](https://agentskills.io/specification) clients, including Claude Code,
Codex, Cursor and Antigravity.

[Browse methods](#browse-by-design-thinking-phase) ·
[Try it](#try-it) ·
[Evaluation results](#evaluation-status) · [Upgrading from UX Methods?](#migrating-from-ux-methods)

## Why Product Design Pro?

Building an app has never been easier.
Building the right app is still hard.

Product Design Pro helps your agent:

- Understand the user problem before writing code.
- Design intuitive flows, not just beautiful screens.
- Challenge assumptions instead of inventing user needs.
- Consider accessibility, edge cases and error recovery.
- Reduce avoidable rework by making better design
  decisions earlier.
- Evaluate usability and identify what to improve next.

No frameworks to memorise. Describe what you are
building, and your agent selects and applies the
appropriate design methods.

## The design skill before your UI skill.

Product Design Pro complements your existing UI
and coding skills rather than replacing them. These roles can overlap.

| Skill | Strength |
| --- | --- |
| Superpowers | Engineering discipline |
| Frontend Design | Visual design and frontend craft |
| Taste Skill | Design taste and aesthetic quality |
| UI UX Pro Max | UI/UX patterns and design guidance |
| **Product Design Pro** | **Product thinking, human-centred design and validation** |

Use Product Design Pro to clarify what to build and why.
Then use your preferred UI and coding skills to implement the flow.

Return to Product Design Pro whenever you need to
evaluate, refine or improve the experience.

## Before, During and After You Build

| Stage | What your agent can do |
| --- | --- |
| Before you build | Define problems, understand users, challenge assumptions and map journeys. |
| While you build | Design interactions, information architecture, UI states and accessible experiences. |
| Before you ship | Evaluate usability, check accessibility and define validation criteria. |
| After you ship | Analyse feedback, investigate friction and prioritise improvements. |

## See the Difference

**Prompt:** "Build an invoicing app for freelancers."

Illustrative example:

| Without structured product design | With Product Design Pro |
| --- | --- |
| Starts with a generic dashboard | Asks how a freelancer sends a first invoice and gets paid |
| Displays charts with no existing data | Offers “Create your first invoice” before showing charts |
| Focuses on the happy path | Considers failed payments, delivery errors and recovery |
| Assumes the flow works | Tests whether someone can send an invoice and confirm delivery |

The goal is not more documentation.
It is better decisions and a better product.

## What's Inside

- **90 actionable design methods** spanning research,
  strategy, interaction design, validation and delivery.
- **Method routing** that selects and
  connects methods based on the decision at hand.
- **AI interaction methods** covering AI trust,
  uncertainty, agent autonomy and human approval.
- **Built-in verification tools** for WCAG contrast,
  A/B test sample sizes and System Usability Scale (SUS).
- **Evidence-based design** that separates observations,
  interpretations and assumptions.
- **Progressive disclosure** that loads relevant methods
  on demand rather than loading the entire library.

Plain Markdown. Optional Python tools using only the
standard library. No external API or network calls
required by the skill itself.

## 90 Methods Across 6 Design Phases

| Phase | Methods | Purpose |
| --- | ---: | --- |
| Empathise | 10 | Understand people and their context |
| Define | 27 | Frame the right problem |
| Ideate | 13 | Explore and prioritise solutions |
| Prototype | 20 | Design experiences and interactions |
| Test | 13 | Evaluate and validate |
| Implement | 7 | Deliver, measure and improve |
| **Total** | **90** | **End-to-end product design** |

The phases are not a mandatory sequence.
Your agent enters wherever the task requires.

## Try These Prompts

### For Vibe Coders

- "Before writing code, help me define the core user
  problem and design the simplest useful MVP."
- "Review my app and identify the biggest usability
  problems."
- "Design an onboarding flow that helps new users
  reach their first meaningful outcome."

### For Software Engineers

- "Before implementing this feature, define the
  interaction states, edge cases and recovery paths."
- "Review this interface for accessibility and
  usability issues."
- "Create implementation-ready UX specifications
  and acceptance criteria."

### For Designers and Product Teams

- "Synthesise these interview notes and separate
  evidence from assumptions."
- "Run a heuristic evaluation and prioritise
  improvements by user impact."
- "Challenge this product direction and propose
  the most useful validation method."

## Try it

Open this repository in an agent that can read local files. Paste this brief — no installation needed:

> Read `skills/product-design-pro/SKILL.md`. Our checkout dashboard shows fewer completed orders since we added a review step. Should we remove it? We have no event data yet. Recommend a decision and tell us what to check first.

**Example decision:** Keep the review step for now. A missing confirmation on the dashboard doesn’t tell you whether someone abandoned checkout or paid successfully.

| If you find… | What to do next |
| --- | --- |
| Orders exist but the dashboard missed them | Fix tracking before changing the screen. |
| People leave when the total appears | Test whether showing costs earlier helps. |
| People submit payment but see no confirmation | Check the order status and recovery flow before offering a retry. |

This fictional example uses [funnel analysis](skills/product-design-pro/references/funnel-analysis.md). [See the full reasoning and two more examples](skills/product-design-pro/references/cases.md).

## Install

Use the [Skills CLI](#quick-install) or clone the repository and copy the [`product-design-pro` folder](skills/product-design-pro/) into your agent's skills directory:

```sh
git clone --depth 1 https://github.com/subindesign/product-design-pro.git
# Example for Claude Code (user-wide):
mkdir -p ~/.claude/skills
cp -R product-design-pro/skills/product-design-pro ~/.claude/skills/
```

| Agent | Where `product-design-pro/` goes |
| --- | --- |
| Claude Code | `.claude/skills/product-design-pro/` (project) or `~/.claude/skills/product-design-pro/` (global) |
| Codex / Antigravity / Cursor | `.agents/skills/product-design-pro/` (shared project location used by the CLI) |
| Any other Agent Skills client | wherever that client loads `SKILL.md` skills from |

Check that the installed path ends in `product-design-pro/SKILL.md`, then ask your agent: **Use Product Design Pro to rewrite “Invalid input” for a date range where the end date must come after the start date.**

For a small task, a good answer can be one line: **“Choose an end date after the start date.”**

### Migrating from UX Methods

The repository moved from `subindesign/ux-methods-skill`. GitHub redirects the repository URL, but it does not rename installed folders, prompts or file paths.

1. For a Git clone, run `git remote set-url origin https://github.com/subindesign/product-design-pro.git` and `git pull --ff-only` on `main`.
2. Install `product-design-pro` in the same scope as before. Replace `ux-methods` in skill selectors and change `skills/ux-methods/` to `skills/product-design-pro/` in scripts and links. Method filenames are unchanged.
3. Check the date-range example above. Move the old copy, including any customisations, outside your agent’s skill directories so it cannot activate twice.

Need the previous layout? [The v0.3.0 snapshot](https://github.com/subindesign/product-design-pro/tree/v0.3.0/skills/ux-methods) retains the old ID. Use the Git ref, not the metadata version, to distinguish layouts.

## What are you working on?

| Bring this | Ask for |
| --- | --- |
| Anonymised interview notes | [Themes](skills/product-design-pro/references/affinity-mapping.md) with supporting observations and exceptions |
| A feature request | A [problem statement](skills/product-design-pro/references/problem-statement.md) that leaves room for alternatives |
| A screenshot and a user task | A [prioritised critique](skills/product-design-pro/references/heuristic-evaluation.md) with fixes and checks |
| A flow that can fail mid-save | A [UI specification](skills/product-design-pro/references/ui-specifications.md) covering feedback, focus and recovery |
| An AI feature or multi-step agent | An [AI trust contract](skills/product-design-pro/references/ai-trust-and-uncertainty.md) or [autonomy & approval spec](skills/product-design-pro/references/agent-autonomy-and-approval.md) |
| A navigation hierarchy to validate | A [tree test](skills/product-design-pro/references/tree-testing.md) with neutral tasks and first-click diagnostics |
| A prototype | A [usability test](skills/product-design-pro/references/usability-testing.md) with realistic tasks and success criteria |

<!-- catalogue:start -->

## Browse by Design Thinking phase
The six phases below are the labels each source article carries. They are a filing convention, not a required order: read across them whenever the decision does. Every method is one Markdown file you can open directly. Counts follow the articles' own phase labels, so they can differ from the grouping on the site's hub page.

### Empathise · 10 methods

Understand the people, the context and what already happens.

| Method | Use when |
| --- | --- |
| [Accessibility Guidelines](skills/product-design-pro/references/accessibility-guidelines.md) | requirements are being set before the build and someone asks the inclusive question |
| [Card Sorting](skills/product-design-pro/references/card-sorting.md) | the request is about where things belong |
| [Customer Journey Mapping](skills/product-design-pro/references/customer-journey-mapping.md) | the experience spans sessions, channels or handoffs and nobody can see the whole of it |
| [Ecosystem Mapping (Experience Mapping)](skills/product-design-pro/references/ecosystem-mapping.md) | several organisations, channels or internal teams shape one experience and no single team can see the whole of it |
| [Empathy Mapping](skills/product-design-pro/references/empathy-mapping.md) | a team is arguing about what a user "must be feeling" without pointing at anything the person said or did |
| [Focus Group](skills/product-design-pro/references/focus-group.md) | the ask is about shared attitudes, language or first impressions rather than behaviour |
| [Quantitative Survey](skills/product-design-pro/references/quantitative-survey.md) | a decision needs a number rather than another anecdote |
| [Stakeholder Storytelling](skills/product-design-pro/references/stakeholder-storytelling.md) | stakeholders describe competing versions of the same service problem and the room cannot agree until the internal story is on the table |
| [Storyboarding](skills/product-design-pro/references/storyboarding.md) | a concept only makes sense away from the screen |
| [User Interview](skills/product-design-pro/references/user-interview.md) | the request needs the reasoning behind a behaviour that numbers cannot explain |

### Define · 27 methods

Frame the problem and the outcome before anyone picks a solution.

| Method | Use when |
| --- | --- |
| [5 Whys](skills/product-design-pro/references/5-whys.md) | a failure keeps recurring and the team already has its explanation |
| [Affinity Mapping](skills/product-design-pro/references/affinity-mapping.md) | the request hands you a pile rather than a question |
| [Competitive Analysis](skills/product-design-pro/references/competitive-analysis.md) | the question is about position rather than parity |
| [Data Analysis Report](skills/product-design-pro/references/data-analysis-report.md) | a decision is waiting on numbers someone supplied |
| [Edge Case Mapping](skills/product-design-pro/references/edge-case-mapping.md) | a flow works on the happy path and nobody has said what happens when it does not |
| [Elevator Pitch](skills/product-design-pro/references/elevator-pitch.md) | a direction needs a decision from someone with less context and less time |
| [How Might We](skills/product-design-pro/references/how-might-we.md) | the ask arrives as a solution or a business wish and the real problem is still unstated |
| [Information Architecture](skills/product-design-pro/references/information-architecture.md) | people cannot find things and the fix is being argued as a nav tweak |
| [Jobs-to-be-Done (JTBD) Mapping](skills/product-design-pro/references/jobs-to-be-done.md) | a team is defining users by demographics or feature requests instead of the progress people are trying to make |
| [Key Performance Indicators (KPIs)](skills/product-design-pro/references/kpis.md) | someone needs a number that will actually govern a decision |
| [Mental Model Mapping](skills/product-design-pro/references/mental-model-mapping.md) | the product's structure and people's expectations disagree |
| [Objectives and Key Results (OKRs)](skills/product-design-pro/references/okrs.md) | a period needs a shared outcome |
| [Opportunity Mapping](skills/product-design-pro/references/opportunity-mapping.md) | several needs compete for one outcome |
| [Pain Point Analysis](skills/product-design-pro/references/pain-point-analysis.md) | the complaints are numerous and undifferentiated |
| [Persona Development](skills/product-design-pro/references/persona-development.md) | the request asks who the product is for |
| [Problem Statement](skills/product-design-pro/references/problem-statement.md) | the brief arrives with the answer already in it |
| [Product Goal Setting](skills/product-design-pro/references/product-goal-setting.md) | a team needs one outcome to organise around before initiatives get chosen |
| [Service Blueprint](skills/product-design-pro/references/service-blueprint.md) | a visible failure depends on work the person cannot see |
| [Stakeholder Meeting Facilitation](skills/product-design-pro/references/stakeholder-meeting-facilitation.md) | a decision is stuck between people rather than in the design |
| [SWOT Analysis](skills/product-design-pro/references/swot-analysis.md) | a strategy question needs a position rather than an opinion |
| [Task Analysis](skills/product-design-pro/references/task-analysis.md) | a multi-step job is described as painful |
| [Theme Clustering](skills/product-design-pro/references/theme-clustering.md) | themes have to survive scrutiny rather than just appear |
| [User vs Business Impact Mapping](skills/product-design-pro/references/user-business-impact-mapping.md) | a business gain and a user cost are being argued in the same breath |
| [UX Goals](skills/product-design-pro/references/ux-goals.md) | the ask is a feature with no stated value |
| [UX Roadmap & Product Vision](skills/product-design-pro/references/vision-roadmap.md) | plan and direction have collapsed into each other |
| [Value Proposition Canvas](skills/product-design-pro/references/value-proposition-canvas.md) | a claim about value needs to be tested against what people are actually trying to do |
| [Workshop Planning](skills/product-design-pro/references/workshop-planning.md) | someone needs a session designed or its output rescued |

### Ideate · 13 methods

Explore directions, compare them, and decide what to learn next.

| Method | Use when |
| --- | --- |
| [Big Ideas](skills/product-design-pro/references/big-ideas.md) | every option on the table is the current flow with more features |
| [Brainstorming](skills/product-design-pro/references/brainstorming.md) | the request wants volume before choice |
| [Competitor Feature Analysis](skills/product-design-pro/references/competitor-feature-analysis.md) | the request needs to know how other products solve the same job |
| [Crazy 8s](skills/product-design-pro/references/crazy-8s.md) | one concept has taken hold and alternatives are being judged against it |
| [Design Sprint Ideation](skills/product-design-pro/references/design-sprint-ideation.md) | a validated problem needs a concept that can be tested inside the sprint |
| [Dot Voting](skills/product-design-pro/references/dot-voting.md) | a large set has to become a shortlist |
| [Hopes & Fears Exercise](skills/product-design-pro/references/hopes-fears-exercise.md) | a decision is stalled on something nobody has said out loud |
| [Ideation Workshops](skills/product-design-pro/references/ideation-workshops.md) | the ask is for concepts rather than a single answer |
| [Impact Effort Matrix](skills/product-design-pro/references/impact-effort-matrix.md) | several candidate changes compete for the same capacity |
| [KANO Model](skills/product-design-pro/references/kano-model.md) | the question is what belongs in a release and why |
| [Peer Feedback](skills/product-design-pro/references/peer-feedback.md) | a concept needs critique before it meets users or a stakeholder |
| [ROI Estimation](skills/product-design-pro/references/roi-estimation.md) | options compete for the same capacity and the argument has become about belief rather than arithmetic |
| [Sketching Concepts](skills/product-design-pro/references/sketching-concepts.md) | a decision needs alternatives that can be seen rather than argued |

### Prototype · 20 methods

Make the idea tangible — screens, states, tokens, specifications.

| Method | Use when |
| --- | --- |
| [Agent Autonomy & Human-in-the-Loop](skills/product-design-pro/references/agent-autonomy-and-approval.md) | an AI system does not merely answer questions but takes multi-step actions, calls tools, edits records |
| [AI Trust & Uncertainty UI](skills/product-design-pro/references/ai-trust-and-uncertainty.md) | a product surfaces AI-generated answers, summaries, recommendations or classifications whose accuracy is probabilistic rather than… |
| [AI-Generated Assets](skills/product-design-pro/references/ai-generated-assets.md) | a prototype needs material it does not have |
| [Design Heuristics](skills/product-design-pro/references/design-heuristics.md) | the same design argument keeps being re-litigated and the team needs rules rather than opinions |
| [Design Language](skills/product-design-pro/references/design-language.md) | the same idea is expressed differently in different places |
| [Design Rationale](skills/product-design-pro/references/design-rationale.md) | a decision is being questioned or has to outlive the people who made it |
| [Design System / Component Use & Adoption](skills/product-design-pro/references/design-system.md) | a flow is about to be drawn or built and the system may already contain the parts |
| [Design Tokens (Prototyping & Specs)](skills/product-design-pro/references/design-tokens.md) | a value keeps drifting |
| [Developer Handoff Checklist](skills/product-design-pro/references/developer-handoff.md) | a design is about to become someone's build |
| [Gestalt Principles](skills/product-design-pro/references/gestalt-principles.md) | a label, value or action may be read against the wrong object |
| [Interaction Design Principles](skills/product-design-pro/references/interaction-design-principles.md) | a control, gesture or transition gives ambiguous feedback and someone cannot tell what happened |
| [Platform Guidelines](skills/product-design-pro/references/platform-guidelines.md) | one experience has to hold together across web, iOS and Android |
| [Presenting Design Alternatives](skills/product-design-pro/references/presenting-design-alternatives.md) | a design decision has more than one defensible shape |
| [Prototyping](skills/product-design-pro/references/prototyping.md) | the ask is to learn something before committing to a build |
| [QA Documentation](skills/product-design-pro/references/qa-documentation.md) | design and engineering disagree about what counts as finished |
| [UI Specifications](skills/product-design-pro/references/ui-specifications.md) | implementation is about to start and the behaviour lives only in someone's head |
| [UX Writing](skills/product-design-pro/references/ux-writing.md) | the words in an interface do not tell the person what happened or what to do next |
| [Version Control & Change Logs](skills/product-design-pro/references/version-control-change-logs.md) | the question is what actually changed between two states of an interface and nobody can answer it precisely |
| [Visual Style Guide](skills/product-design-pro/references/visual-style-guide.md) | the interface has stopped looking like one product |
| [Wireframing](skills/product-design-pro/references/wireframing.md) | structure and order are still being decided and styling would be premature |

### Test · 13 methods

Put the design in front of people and record what happens.

| Method | Use when |
| --- | --- |
| [A/B Testing](skills/product-design-pro/references/a-b-testing.md) | two implementations exist and the decision is stuck |
| [Feedback Synthesis](skills/product-design-pro/references/feedback-synthesis.md) | the sources disagree and someone has to say what is true |
| [Funnel & Conversion Metrics](skills/product-design-pro/references/funnel-conversion-metrics.md) | a drop is asserted and nobody can say what it is a drop of |
| [Funnel Analysis](skills/product-design-pro/references/funnel-analysis.md) | a number in a meeting implies people are leaving |
| [Heuristic Evaluation](skills/product-design-pro/references/heuristic-evaluation.md) | a screen or flow needs an expert pass before people are brought in |
| [Pilot Testing](skills/product-design-pro/references/pilot-testing.md) | a study is about to run and has never been run |
| [Post-Test Usability Surveys](skills/product-design-pro/references/post-test-surveys.md) | someone needs a number attached to what a session just showed |
| [Prioritised Fixes (UX Debt)](skills/product-design-pro/references/prioritised-fixes.md) | a pile of issues needs an order someone can defend |
| [Retesting Criteria](skills/product-design-pro/references/retesting-criteria.md) | a fix needs a verdict rather than an opinion |
| [System Usability Scale (SUS) Score](skills/product-design-pro/references/sus-score.md) | a SUS number appears or is wanted |
| [Task Completion Rate](skills/product-design-pro/references/task-completion-rate.md) | the request needs a count of how many people actually finished a task |
| [Tree Testing](skills/product-design-pro/references/tree-testing.md) | an information architecture or navigation hierarchy needs quantitative validation before visual design or code begins |
| [Usability Testing](skills/product-design-pro/references/usability-testing.md) | a flow has to be watched before it ships |

### Implement · 7 methods

Ship it, watch it, and keep improving after launch.

| Method | Use when |
| --- | --- |
| [Accessibility QA](skills/product-design-pro/references/accessibility-qa.md) | a built interface needs accessibility verification |
| [Adoption Metrics](skills/product-design-pro/references/adoption-metrics.md) | a feature is live and someone needs to know whether it is used for its job |
| [Behavioural Analytics](skills/product-design-pro/references/behavioural-analytics.md) | a live product's numbers need explaining |
| [Continuous Feedback Loop](skills/product-design-pro/references/continuous-feedback-loop.md) | a live product collects feedback that never turns into changes |
| [Iteration Planning](skills/product-design-pro/references/iteration-planning.md) | there are more findings than one cycle can hold |
| [Post-Launch Retrospective](skills/product-design-pro/references/post-launch-retrospective.md) | a released change needs looking at rather than moving past |
| [Release Notes](skills/product-design-pro/references/release-notes.md) | a shipped change has to be communicated to the people who will meet it |

<!-- catalogue:end -->

## How the guides fit together

The six phases are a loop, not a checklist. The output of one guide is the input to the next, and the router in [SKILL.md](skills/product-design-pro/SKILL.md) chooses by decision, so a brief can enter at any point.

```
Empathise ──▶ Define ──▶ Ideate ──▶ Prototype ──▶ Test ──▶ Implement
    ▲                                                         │
    └───────────────── iteration ◀────────────────────────────┘
```

- Notes from [interviews](skills/product-design-pro/references/user-interview.md) become [themes](skills/product-design-pro/references/affinity-mapping.md), then a [problem statement](skills/product-design-pro/references/problem-statement.md).
- A [problem statement](skills/product-design-pro/references/problem-statement.md) feeds [how might we](skills/product-design-pro/references/how-might-we.md), then [sketches](skills/product-design-pro/references/sketching-concepts.md).
- [UI specifications](skills/product-design-pro/references/ui-specifications.md) and [edge cases](skills/product-design-pro/references/edge-case-mapping.md) become the [test](skills/product-design-pro/references/usability-testing.md) tasks.
- [Funnel analysis](skills/product-design-pro/references/funnel-analysis.md) decides whether a fix is a design problem or an instrumentation problem.

Each guide states what it needs and what it returns, so a wrong handoff shows up as a named failure mode rather than a confident guess.

Remove personal or confidential details before sharing material with an agent. Only the [optional offline tools](skills/product-design-pro/README.md#optional-offline-tools) (`find.py`, `contrast.py`, `sample_size.py`, `sus.py`) need Python 3.9+ (standard library only).

## Evaluation status

These results predate the rename. The pilots used isolated no-skill and prior-version controls, randomised blind review and headless Chrome checks for the UI cases.

| Frozen blind pilot | `no-skill` | `v0.1` | `v0.2` | `v0.3` | Hard stops |
| --- | ---: | ---: | ---: | ---: | --- |
| Team permissions editor (`perm-edit-01b`, RBAC + `409`/`403`/`500` + German) | 75.0/100 | 61.0/100 | **84.0/100** | — | 0 |
| AI invoice anomaly triage & SEPA release (`ai-triage-02`, AI trust + `207` partial failure + WCAG 1.4.11) | 64.0/100 | — | 77.0/100 | **88.0/100** | 0 |
| Patient portal drop-off, IA & SUS/A/B decision (`research-ia-03`, non-UI; `visual`/`accessibility` excluded) | 86.15/100 | — | 87.69/100 | **100.0/100 (PASS)** | 0 |

These are three development pilots, not a 30-brief benchmark. They do not establish performance with real users, screen readers or other models.

## About

[Subin Park](https://aiforpro.ai/about/) maintains Product Design Pro for AIforPro. The [AIforPro UX library](https://aiforpro.ai/ai-prompts-for-ux-designer/) supplies 86 methods. Four more draw on Google PAIR and Nielsen Norman Group: AI Trust & Uncertainty UI, Agent Autonomy & Human-in-the-Loop, Jobs-to-be-Done Mapping and Tree Testing. Each card links to its sources and turns the method into instructions an agent can follow.

## Contributing

Found a guide that is wrong, thin, or missing? Open an issue or send a pull request — [the guidelines](CONTRIBUTING.md) say what a good guide needs. Keep the shape the other guides use, and run `python3 -B skills/product-design-pro/scripts/check_cards.py <slug>` before sending it.

## License

[MIT](LICENSE). You can use these guides commercially. Keep the copyright and permission notices with your copy.

[Read the skill instructions](skills/product-design-pro/SKILL.md) · [View the decision sheet](skills/product-design-pro/assets/decision.md)
