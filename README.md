# Product Design Pro

**Decide what to build, how it should work and how to test it.**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Methods](https://img.shields.io/badge/Methods-90-blue.svg)](#browse-by-design-thinking-phase)
[![Design Phases](https://img.shields.io/badge/Design_Phases-6-purple.svg)](#browse-by-design-thinking-phase)
[![Built by AIforPro](https://img.shields.io/badge/Built_by-AIforPro-black.svg)](https://aiforpro.ai)

Give your AI coding agent a product brief, research notes or a screen. It selects a method and turns the evidence into a decision, a design specification or a test plan.

Product Design Pro draws on **90 methods across 6 phases** of Design Thinking and Human-Centred Design. Built by [AIforPro](https://aiforpro.ai) for vibe coders, designers, software engineers and product teams.

## Quick Install

```bash
npx skills add subindesign/product-design-pro
```

For [Agent Skills](https://agentskills.io/specification) clients, including Claude Code,
Codex, Cursor and Antigravity.

[Browse methods](#browse-by-design-thinking-phase) ·
[Try it](#try-it) ·
[Evaluation results](#evaluation-status) · [Upgrading from UX Methods?](#migrating-from-ux-methods)

## What changes when you use it?

**“Build an invoicing app for freelancers.”** A polished dashboard can still leave someone wondering how to get paid. Here’s one way a design decision can change the brief.

| Design question | Example decision |
| --- | --- |
| What does a new freelancer need first? | Start with “Create your first invoice”. Show charts once there’s data. |
| What if the invoice fails to send? | Keep the draft, show delivery status and check for duplicates before retrying. |
| If AI suggests a fee, who decides? | Show the source and let the freelancer edit or reject it before sending. |
| How will we know the flow works? | Observe whether someone can send a first invoice and confirm delivery without help. |

This is an illustration, not a research finding. The skill separates evidence from assumptions and flags what still needs testing.

## Where it fits in your stack

Use the skills together. Their roles overlap, but each answers a different question.

| Skill | What to ask it |
| --- | --- |
| **Product Design Pro** | What job matters, where could people get stuck and how can we validate the flow? |
| Frontend Design / Taste Skill | How should the interface look and feel? |
| UI UX Pro Max | Which UI patterns and palettes fit this experience? |
| Superpowers / coding agents | How should we implement and test it? |

## Before, during and after you build

- **Before coding:** Define the problem, challenge assumptions and map the shortest useful flow.
- **While building:** Specify loading, empty, error and recovery states, keyboard access and user control.
- **Before shipping:** Review usability and accessibility, and define acceptance criteria.
- **After launch:** Investigate friction, analyse feedback and prioritise fixes.

Routine refactors, dependency updates and cosmetic changes don’t need a design workflow.

## What’s inside

- **[Method routing](skills/product-design-pro/references/index.md):** Open a clear match directly. For ambiguous requests, compare the evidence and expected outputs in the Markdown index. No Python required.
- **Worked examples in all 90 methods.** See how [Tree Testing](skills/product-design-pro/references/tree-testing.md#output) distinguishes direct success from overall success, or how [UI Specifications](skills/product-design-pro/references/ui-specifications.md#output) handles a booking that times out. The scenarios and data are fictional.
- **AI-native interactions:** Design for [trust and uncertainty](skills/product-design-pro/references/ai-trust-and-uncertainty.md), [agent autonomy and human approval](skills/product-design-pro/references/agent-autonomy-and-approval.md).
- **[Offline verification tools](skills/product-design-pro/README.md#optional-offline-tools):** Optionally search English keywords with `find.py`, audit WCAG contrast ratios (`contrast.py`), lint HTML/JSX accessibility & DOM hygiene (`a11y_check.py`), and compute A/B sample sizes (`sample_size.py`) and SUS scores (`sus.py`).
- **[Evaluation evidence](#evaluation-status):** Inspect five blind pilots, their no-skill baselines, the routing and trigger checks, and the limits of those comparisons.

The skill is plain Markdown. The optional Python tools use only the standard library and run locally without network access.

## 6 design phases · 90 methods

| Phase | Methods | Purpose |
| --- | ---: | --- |
| Empathise | 11 | Understand people and their context |
| Define | 19 | Frame the right problem |
| Ideate | 16 | Explore and prioritise solutions |
| Prototype | 25 | Design experiences and interactions |
| Test | 13 | Evaluate and validate |
| Implement | 6 | Deliver, measure and improve |
| **Total** | **90** | **End-to-end product design** |

The phases are not a mandatory sequence.
Your agent enters wherever the task requires.

## Prompts to try

| If you’re… | Ask your agent |
| --- | --- |
| Vibe coding | “Before we build, define the user problem and sketch the simplest useful first experience.” |
| Engineering a feature | “Specify what happens if saving times out, including focus, recovery and acceptance tests.” |
| Designing a flow | “Review this onboarding flow for accessibility and prioritise fixes by user impact.” |
| Making a product decision | “Synthesise these interview notes, separate evidence from assumptions and suggest what to test next.” |

## Try it

Open this repository in an agent that can read local files. Paste this brief — no installation needed:

> Read `skills/product-design-pro/SKILL.md`. Our checkout dashboard shows fewer completed orders since we added a review step. Should we remove it? We have no event data yet. Recommend a decision and tell us what to check first.

**Example decision:** Keep the review step for now. A missing confirmation on the dashboard doesn’t tell you whether someone abandoned checkout or paid successfully.

| If you find… | What to do next |
| --- | --- |
| Orders exist but the dashboard missed them | Fix tracking before changing the screen. |
| People leave when the total appears | Test whether showing costs earlier helps. |
| People submit payment but see no confirmation | Check the order status and recovery flow before offering a retry. |

This fictional example uses [funnel analysis](skills/product-design-pro/references/funnel-analysis.md). [See the full reasoning and three more examples](skills/product-design-pro/references/cases.md).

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

Need the previous layout? [The v0.3.0 snapshot](https://github.com/subindesign/product-design-pro/tree/v0.3.0/skills/ux-methods) retains the old `ux-methods` ID. Current releases (`v0.4.0+`) use `product-design-pro`.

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
The six phases below match the [AIforPro hub](https://aiforpro.ai/ai-prompts-for-ux-designer/). They are a filing convention, not a required order: read across them whenever the decision does. Every method is one Markdown file you can open directly.

### Empathise · 11 methods

Understand the people, the context and what already happens.

| Method | Use when |
| --- | --- |
| [Card Sorting](skills/product-design-pro/references/card-sorting.md) | the request is about where things belong |
| [Customer Journey Mapping](skills/product-design-pro/references/customer-journey-mapping.md) | the experience spans sessions, channels or handoffs and nobody can see the whole of it |
| [Data Analysis Report](skills/product-design-pro/references/data-analysis-report.md) | a decision is waiting on numbers someone supplied |
| [Ecosystem Mapping (Experience Mapping)](skills/product-design-pro/references/ecosystem-mapping.md) | several organisations, channels or internal teams shape one experience and no single team can see the whole of it |
| [Empathy Mapping](skills/product-design-pro/references/empathy-mapping.md) | a team is arguing about what a user "must be feeling" without pointing at anything the person said or did |
| [Focus Group](skills/product-design-pro/references/focus-group.md) | the ask is about shared attitudes, language or first impressions rather than behaviour |
| [Funnel Analysis](skills/product-design-pro/references/funnel-analysis.md) | a number in a meeting implies people are leaving |
| [Quantitative Survey](skills/product-design-pro/references/quantitative-survey.md) | a decision needs a number rather than another anecdote |
| [Service Blueprint](skills/product-design-pro/references/service-blueprint.md) | a visible failure depends on work the person cannot see |
| [Storyboarding](skills/product-design-pro/references/storyboarding.md) | a concept only makes sense away from the screen |
| [User Interview](skills/product-design-pro/references/user-interview.md) | the request needs the reasoning behind a behaviour that numbers cannot explain |

### Define · 19 methods

Frame the problem and the outcome before anyone picks a solution.

| Method | Use when |
| --- | --- |
| [5 Whys](skills/product-design-pro/references/5-whys.md) | a failure keeps recurring and the team already has its explanation |
| [Affinity Mapping](skills/product-design-pro/references/affinity-mapping.md) | the request hands you a pile rather than a question |
| [Competitive Analysis](skills/product-design-pro/references/competitive-analysis.md) | the question is about position rather than parity |
| [How Might We](skills/product-design-pro/references/how-might-we.md) | the ask arrives as a solution or a business wish and the real problem is still unstated |
| [Jobs-to-be-Done (JTBD) Mapping](skills/product-design-pro/references/jobs-to-be-done.md) | a team is defining users by demographics or feature requests instead of the progress people are trying to make |
| [Key Performance Indicators (KPIs)](skills/product-design-pro/references/kpis.md) | someone needs a number that will actually govern a decision |
| [Mental Model Mapping](skills/product-design-pro/references/mental-model-mapping.md) | the product's structure and people's expectations disagree |
| [Objectives and Key Results (OKRs)](skills/product-design-pro/references/okrs.md) | a period needs a shared outcome |
| [Opportunity Mapping](skills/product-design-pro/references/opportunity-mapping.md) | several needs compete for one outcome |
| [Pain Point Analysis](skills/product-design-pro/references/pain-point-analysis.md) | the complaints are numerous and undifferentiated |
| [Persona Development](skills/product-design-pro/references/persona-development.md) | the request asks who the product is for |
| [Problem Statement](skills/product-design-pro/references/problem-statement.md) | the brief arrives with the answer already in it |
| [Product Goal Setting](skills/product-design-pro/references/product-goal-setting.md) | a team needs one outcome to organise around before initiatives get chosen |
| [SWOT Analysis](skills/product-design-pro/references/swot-analysis.md) | a strategy question needs a position rather than an opinion |
| [Task Analysis](skills/product-design-pro/references/task-analysis.md) | a multi-step job is described as painful |
| [User vs Business Impact Mapping](skills/product-design-pro/references/user-business-impact-mapping.md) | a business gain and a user cost are being argued in the same breath |
| [UX Goals](skills/product-design-pro/references/ux-goals.md) | the ask is a feature with no stated value |
| [UX Roadmap & Product Vision](skills/product-design-pro/references/vision-roadmap.md) | plan and direction have collapsed into each other |
| [Value Proposition Canvas](skills/product-design-pro/references/value-proposition-canvas.md) | a claim about value needs to be tested against what people are actually trying to do |

### Ideate · 16 methods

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
| [Stakeholder Meeting Facilitation](skills/product-design-pro/references/stakeholder-meeting-facilitation.md) | a decision is stuck between people rather than in the design |
| [Theme Clustering](skills/product-design-pro/references/theme-clustering.md) | themes have to survive scrutiny rather than just appear |
| [Workshop Planning](skills/product-design-pro/references/workshop-planning.md) | someone needs a session designed or its output rescued |

### Prototype · 25 methods

Make the idea tangible — screens, states, tokens, specifications.

| Method | Use when |
| --- | --- |
| [Accessibility Guidelines](skills/product-design-pro/references/accessibility-guidelines.md) | requirements are being set before the build and someone asks the inclusive question |
| [Agent Autonomy & Human-in-the-Loop](skills/product-design-pro/references/agent-autonomy-and-approval.md) | an AI system does not merely answer questions but takes multi-step actions, calls tools, edits records |
| [AI Trust & Uncertainty UI](skills/product-design-pro/references/ai-trust-and-uncertainty.md) | a product surfaces AI-generated answers, summaries, recommendations or classifications whose accuracy is probabilistic rather than… |
| [AI-Generated Assets](skills/product-design-pro/references/ai-generated-assets.md) | a prototype needs material it does not have |
| [Design Heuristics](skills/product-design-pro/references/design-heuristics.md) | the same design argument keeps being re-litigated and the team needs rules rather than opinions |
| [Design Language](skills/product-design-pro/references/design-language.md) | the same idea is expressed differently in different places |
| [Design Rationale](skills/product-design-pro/references/design-rationale.md) | a decision is being questioned or has to outlive the people who made it |
| [Design System / Component Use & Adoption](skills/product-design-pro/references/design-system.md) | a flow is about to be drawn or built and the system may already contain the parts |
| [Design Tokens (Prototyping & Specs)](skills/product-design-pro/references/design-tokens.md) | a value keeps drifting |
| [Developer Handoff Checklist](skills/product-design-pro/references/developer-handoff.md) | a design is about to become someone's build |
| [Edge Case Mapping](skills/product-design-pro/references/edge-case-mapping.md) | a flow works on the happy path and nobody has said what happens when it does not |
| [Elevator Pitch](skills/product-design-pro/references/elevator-pitch.md) | a direction needs a decision from someone with less context and less time |
| [Gestalt Principles](skills/product-design-pro/references/gestalt-principles.md) | a label, value or action may be read against the wrong object |
| [Information Architecture](skills/product-design-pro/references/information-architecture.md) | people cannot find things and the fix is being argued as a nav tweak |
| [Interaction Design Principles](skills/product-design-pro/references/interaction-design-principles.md) | a control, gesture or transition gives ambiguous feedback and someone cannot tell what happened |
| [Platform Guidelines](skills/product-design-pro/references/platform-guidelines.md) | one experience has to hold together across web, iOS and Android |
| [Presenting Design Alternatives](skills/product-design-pro/references/presenting-design-alternatives.md) | a design decision has more than one defensible shape |
| [Prototyping](skills/product-design-pro/references/prototyping.md) | the ask is to learn something before committing to a build |
| [QA Documentation](skills/product-design-pro/references/qa-documentation.md) | design and engineering disagree about what counts as finished |
| [Stakeholder Storytelling](skills/product-design-pro/references/stakeholder-storytelling.md) | stakeholders describe competing versions of the same service problem and the room cannot agree until the internal story is on the table |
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
| [Heuristic Evaluation](skills/product-design-pro/references/heuristic-evaluation.md) | a screen or flow needs an expert pass before people are brought in |
| [Iteration Planning](skills/product-design-pro/references/iteration-planning.md) | there are more findings than one cycle can hold |
| [Pilot Testing](skills/product-design-pro/references/pilot-testing.md) | a study is about to run and has never been run |
| [Post-Test Usability Surveys](skills/product-design-pro/references/post-test-surveys.md) | someone needs a number attached to what a session just showed |
| [Prioritised Fixes (UX Debt)](skills/product-design-pro/references/prioritised-fixes.md) | a pile of issues needs an order someone can defend |
| [Retesting Criteria](skills/product-design-pro/references/retesting-criteria.md) | a fix needs a verdict rather than an opinion |
| [System Usability Scale (SUS) Score](skills/product-design-pro/references/sus-score.md) | a SUS number appears or is wanted |
| [Task Completion Rate](skills/product-design-pro/references/task-completion-rate.md) | the request needs a count of how many people actually finished a task |
| [Tree Testing](skills/product-design-pro/references/tree-testing.md) | an information architecture or navigation hierarchy needs quantitative validation before visual design or code begins |
| [Usability Testing](skills/product-design-pro/references/usability-testing.md) | a flow has to be watched before it ships |

### Implement · 6 methods

Ship it, watch it, and keep improving after launch.

| Method | Use when |
| --- | --- |
| [Accessibility QA](skills/product-design-pro/references/accessibility-qa.md) | a built interface needs accessibility verification |
| [Adoption Metrics](skills/product-design-pro/references/adoption-metrics.md) | a feature is live and someone needs to know whether it is used for its job |
| [Behavioural Analytics](skills/product-design-pro/references/behavioural-analytics.md) | a live product's numbers need explaining |
| [Continuous Feedback Loop](skills/product-design-pro/references/continuous-feedback-loop.md) | a live product collects feedback that never turns into changes |
| [Post-Launch Retrospective](skills/product-design-pro/references/post-launch-retrospective.md) | a released change needs looking at rather than moving past |
| [Release Notes](skills/product-design-pro/references/release-notes.md) | a shipped change has to be communicated to the people who will meet it |

<!-- catalogue:end -->

## How the guides fit together

Start in any phase and return to earlier decisions as evidence changes. The output of one guide is the input to the next, and the router in [SKILL.md](skills/product-design-pro/SKILL.md) chooses by decision, so a brief can enter at any point.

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

Remove personal or confidential details before sharing material with an agent. Only the [optional offline tools](skills/product-design-pro/README.md#optional-offline-tools) (`find.py`, `contrast.py`, `a11y_check.py`, `sample_size.py`, `sus.py`) need Python 3.9+ (standard library only).

## Evaluation status

### Method search across releases

We ran the same 48 English queries against the optional `find.py` tool in each tagged release on 16 December 2026. From v0.5.0 to v0.6.0, **nine more queries returned an accepted method first**. All 48 returned an accepted method in the top three.

| Release | First match | Match in top three | Change in first-place matches |
| --- | ---: | ---: | ---: |
| v0.3.0 | 25/48 (52.1%) | 39/48 (81.3%) | — |
| v0.4.0 | 35/48 (72.9%) | 44/48 (91.7%) | +10 |
| v0.5.0 | 35/48 (72.9%) | 44/48 (91.7%) | 0 |
| v0.6.0 | **44/48 (91.7%)** | **48/48 (100%)** | **+9** |

The original 30 queries and 18 additional queries both informed tuning. These results measure keyword ranking. They leave open how well an agent chooses a method using Markdown alone.

### v0.6.0 · Method quality

All 90 cards now include a worked example with simulated data. All 32 package tests passed.

During development, GPT-6 answered one English question per method under three conditions. Each question named the method. Both card sets used the same development instructions. Separate GPT-6 reviewers scored the 270 short answers in random order without seeing which guidance was used.

| Guidance | Met the task-specific check | Passed the overall rubric | Mean score /100 |
| --- | ---: | ---: | ---: |
| No skill | 78/90 | 77/90 | 95.97 |
| Original v0.5.0 cards | 88/90 | 84/90 | 98.54 |
| Revised cards | 88/90 | 85/90 | 98.47 |

One more answer passed the overall rubric after revision, while the mean fell slightly. All three conditions scored 100 on 53 questions. **The review found no clear overall advantage over the original cards.**

After further edits to five cards, passes rose from 3/5 to 5/5 on five new questions. This follow-up and the 90-question comparison both preceded final release edits. Neither measured outcomes with real users.

### v0.5.0 · Booking recovery and product decisions

In a blind review of a simulated booking task, v0.5.0 scored **88/100** and the no-skill prototype scored **68/100**. Both recovered a booking after a lost confirmation. In a separate check, reloading before confirmation preserved draft edits in the v0.5.0 prototype and cleared them in the no-skill prototype.

On 30 short English product decisions, v0.5.0 scored higher than the no-skill answer four times, tied 23 times and scored lower three times. The booking task differed from the v0.4.0 invoice task, so their scores cannot establish a version-to-version gain.

### v0.4.0 re-runs (15 December 2026)

The stricter screenshot and DOM review changed the scoring criteria. Compare scores only within each row.

| Frozen blind pilot | `no-skill` | `v0.2` | `v0.4` | Hard stops |
| --- | ---: | ---: | ---: | --- |
| `perm-edit-01b` re-run (3 arms) | 68.0/100 | **77.0/100** | 76.0/100 | 0 |
| `vibe-mvp-04`, new unseen brief (2 arms) | 77.0/100 | — | 78.0/100 | 1 in v0.4 on recheck |

**Correction, 15 December 2026.** The original review missed a loss of work. After a simulated send timeout, reloading the v0.4 prototype reset an edited rate from 125 to 120 and cleared the send lock. The no-skill prototype preserved both. The recorded numeric scores stand, but the v0.4 result fails the lost-work rule. No second email was sent.

`v0.4` scored higher on accessibility (4/5 vs 3/5 in both pilots) and on problem framing and evidence in `vibe-mvp-04`. It scored lower on rendered usability and visual craft: its simulation bar opened expanded and pushed the product UI down, and it did not persist a timed-out send across a reload. The 1-point margins are not wins. No arm reached the 90 target.

### v0.1–v0.3 · Earlier development pilots

These three results predate the rename. The pilots used isolated no-skill and prior-version controls, randomised blind review and headless Chrome checks for the UI cases.

| Frozen blind pilot | `no-skill` | `v0.1` | `v0.2` | `v0.3` | Hard stops |
| --- | ---: | ---: | ---: | ---: | --- |
| Team permissions editor (`perm-edit-01b`, RBAC + `409`/`403`/`500` + German) | 75.0/100 | 61.0/100 | **84.0/100** | — | 0 |
| AI invoice anomaly triage & SEPA release (`ai-triage-02`, AI trust + `207` partial failure + WCAG 1.4.11) | 64.0/100 | — | 77.0/100 | **88.0/100** | 0 |
| Patient portal drop-off, IA & SUS/A/B decision (`research-ia-03`, non-UI; `visual`/`accessibility` excluded) | 86.15/100 | — | 87.69/100 | **100.0/100 (PASS)** | 0 |

A separate simulated trigger check across 24 queries recorded 12/12 true positives and 12/12 true negatives. The release comparison above excludes this check.

The five v0.1–v0.4 pilots do not establish performance with real users, screen readers or other models.

## About

[Subin Park](https://aiforpro.ai/about/) maintains Product Design Pro for AIforPro. All 90 methods are published on the [AIforPro UX library](https://aiforpro.ai/ai-prompts-for-ux-designer/), including four modern and AI-native guides that also draw on Google PAIR and Nielsen Norman Group: AI Trust & Uncertainty UI, Agent Autonomy & Human-in-the-Loop, Jobs-to-be-Done Mapping and Tree Testing. Each card links to its sources and turns the method into instructions an agent can follow.

## Contributing

Found a guide that is wrong, thin, or missing? Open an issue or send a pull request — [the guidelines](CONTRIBUTING.md) say what a good guide needs. Keep the shape the other guides use, and run `python3 -B skills/product-design-pro/scripts/check_cards.py <slug>` before sending it.

## License

[MIT](LICENSE). You can use these guides commercially. Keep the copyright and permission notices with your copy.

[Read the skill instructions](skills/product-design-pro/SKILL.md) · [View the decision sheet](skills/product-design-pro/assets/decision.md)
