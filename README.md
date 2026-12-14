# UX Methods

**Design the right thing. Then design it right.**

90 UX research, product design, UI and AI-native interaction methods for AI agents — with offline WCAG contrast, A/B sample-size and SUS calculators. From understanding people to building and validating better experiences.

Describe the decision you face. Your agent chooses a method, chains related cards when needed, and hands you something you can use — an interview guide, a JTBD map, an AI trust contract, a screen specification.

86 core methods are drawn from [AIforPro's UX method library](https://aiforpro.ai/ai-prompts-for-ux-designer/), where each one is taught in full — what it is for, how to run it, a worked example, the mistakes people make, and the videos that explain it. Four additional modern methods (AI Trust & Uncertainty UI, Agent Autonomy & Human-in-the-Loop, Jobs-to-be-Done Mapping, and Tree Testing) extend the collection for contemporary product teams, sourced from Google PAIR and Nielsen Norman Group. Every guide is rewritten as instructions an agent can execute and links back to its source.

Plain Markdown, standard library only, no network calls. It works in any agent that reads the [Agent Skills](https://github.com/agentskills/agentskills) format — Claude Code, Codex, Cursor, Antigravity, or your own loop.

[Try it](#try-it) · [Install](#install) · [Browse the 90 methods](#browse-by-design-thinking-phase) · [Method router](skills/ux-methods/references/index.md)

## Try it

Open this repository in an agent that can read local files. Paste this brief — no installation needed:

> Read `skills/ux-methods/SKILL.md`. Our checkout dashboard shows fewer completed orders since we added a review step. Should we remove it? We have no event data yet. Recommend a decision and tell us what to check first.

**Example decision:** Keep the review step for now. A missing confirmation on the dashboard doesn’t tell you whether someone abandoned checkout or paid successfully.

| If you find… | What to do next |
| --- | --- |
| Orders exist but the dashboard missed them | Fix tracking before changing the screen. |
| People leave when the total appears | Test whether showing costs earlier helps. |
| People submit payment but see no confirmation | Check the order status and recovery flow before offering a retry. |

This fictional example uses [funnel analysis](skills/ux-methods/references/funnel-analysis.md). [See the full reasoning and two more examples](skills/ux-methods/references/cases.md).

## Install

Clone the repository (or download and extract it) and copy the [`ux-methods` folder](skills/ux-methods/) into your agent's skills directory:

```sh
git clone --depth 1 https://github.com/subindesign/ux-methods-skill.git
# Example for Claude Code (user-wide):
cp -R ux-methods-skill/skills/ux-methods ~/.claude/skills/ux-methods
```

| Agent | Where `ux-methods/` goes |
| --- | --- |
| Claude Code | `.claude/skills/ux-methods/` (project) or `~/.claude/skills/ux-methods/` (global) |
| Codex / Antigravity | `.agents/skills/ux-methods/` (project) or `~/.agents/skills/ux-methods/` (global) |
| Cursor | `.cursor/skills/ux-methods/` (or wherever your workspace loads Agent Skills) |
| Any other Agent Skills client | wherever that client loads `SKILL.md` skills from |

Check that the installed path ends in `ux-methods/SKILL.md`, then ask your agent: **Use UX Methods to rewrite “Invalid input” for a date range where the end date must come after the start date.**

For a small task, a good answer can be one line: **“Choose an end date after the start date.”**

## What are you working on?

| Bring this | Ask for |
| --- | --- |
| Anonymised interview notes | [Themes](skills/ux-methods/references/affinity-mapping.md) with supporting observations and exceptions |
| A feature request | A [problem statement](skills/ux-methods/references/problem-statement.md) that leaves room for alternatives |
| A screenshot and a user task | A [prioritised critique](skills/ux-methods/references/heuristic-evaluation.md) with fixes and checks |
| A flow that can fail mid-save | A [UI specification](skills/ux-methods/references/ui-specifications.md) covering feedback, focus and recovery |
| An AI feature or multi-step agent | An [AI trust contract](skills/ux-methods/references/ai-trust-and-uncertainty.md) or [autonomy & approval spec](skills/ux-methods/references/agent-autonomy-and-approval.md) |
| A navigation hierarchy to validate | A [tree test](skills/ux-methods/references/tree-testing.md) with neutral tasks and first-click diagnostics |
| A prototype | A [usability test](skills/ux-methods/references/usability-testing.md) with realistic tasks and success criteria |

<!-- catalogue:start -->

## Browse by Design Thinking phase
The six phases below are the labels each source article carries. They are a filing convention, not a required order: read across them whenever the decision does. Every method is one Markdown file you can open directly. Counts follow the articles' own phase labels, so they can differ from the grouping on the site's hub page.

### Empathise · 10 methods

Understand the people, the context and what already happens.

| Method | Use when |
| --- | --- |
| [Accessibility Guidelines](skills/ux-methods/references/accessibility-guidelines.md) | requirements are being set before the build and someone asks the inclusive question |
| [Card Sorting](skills/ux-methods/references/card-sorting.md) | the request is about where things belong |
| [Customer Journey Mapping](skills/ux-methods/references/customer-journey-mapping.md) | the experience spans sessions, channels or handoffs and nobody can see the whole of it |
| [Ecosystem Mapping (Experience Mapping)](skills/ux-methods/references/ecosystem-mapping.md) | several organisations, channels or internal teams shape one experience and no single team can see the whole of it |
| [Empathy Mapping](skills/ux-methods/references/empathy-mapping.md) | a team is arguing about what a user "must be feeling" without pointing at anything the person said or did |
| [Focus Group](skills/ux-methods/references/focus-group.md) | the ask is about shared attitudes, language or first impressions rather than behaviour |
| [Quantitative Survey](skills/ux-methods/references/quantitative-survey.md) | a decision needs a number rather than another anecdote |
| [Stakeholder Storytelling](skills/ux-methods/references/stakeholder-storytelling.md) | stakeholders describe competing versions of the same service problem and the room cannot agree until the internal story is on the table |
| [Storyboarding](skills/ux-methods/references/storyboarding.md) | a concept only makes sense away from the screen |
| [User Interview](skills/ux-methods/references/user-interview.md) | the request needs the reasoning behind a behaviour that numbers cannot explain |

### Define · 27 methods

Frame the problem and the outcome before anyone picks a solution.

| Method | Use when |
| --- | --- |
| [5 Whys](skills/ux-methods/references/5-whys.md) | a failure keeps recurring and the team already has its explanation |
| [Affinity Mapping](skills/ux-methods/references/affinity-mapping.md) | the request hands you a pile rather than a question |
| [Competitive Analysis](skills/ux-methods/references/competitive-analysis.md) | the question is about position rather than parity |
| [Data Analysis Report](skills/ux-methods/references/data-analysis-report.md) | a decision is waiting on numbers someone supplied |
| [Edge Case Mapping](skills/ux-methods/references/edge-case-mapping.md) | a flow works on the happy path and nobody has said what happens when it does not |
| [Elevator Pitch](skills/ux-methods/references/elevator-pitch.md) | a direction needs a decision from someone with less context and less time |
| [How Might We](skills/ux-methods/references/how-might-we.md) | the ask arrives as a solution or a business wish and the real problem is still unstated |
| [Information Architecture](skills/ux-methods/references/information-architecture.md) | people cannot find things and the fix is being argued as a nav tweak |
| [Jobs-to-be-Done (JTBD) Mapping](skills/ux-methods/references/jobs-to-be-done.md) | a team is defining users by demographics or feature requests instead of the progress people are trying to make |
| [Key Performance Indicators (KPIs)](skills/ux-methods/references/kpis.md) | someone needs a number that will actually govern a decision |
| [Mental Model Mapping](skills/ux-methods/references/mental-model-mapping.md) | the product's structure and people's expectations disagree |
| [Objectives and Key Results (OKRs)](skills/ux-methods/references/okrs.md) | a period needs a shared outcome |
| [Opportunity Mapping](skills/ux-methods/references/opportunity-mapping.md) | several needs compete for one outcome |
| [Pain Point Analysis](skills/ux-methods/references/pain-point-analysis.md) | the complaints are numerous and undifferentiated |
| [Persona Development](skills/ux-methods/references/persona-development.md) | the request asks who the product is for |
| [Problem Statement](skills/ux-methods/references/problem-statement.md) | the brief arrives with the answer already in it |
| [Product Goal Setting](skills/ux-methods/references/product-goal-setting.md) | a team needs one outcome to organise around before initiatives get chosen |
| [Service Blueprint](skills/ux-methods/references/service-blueprint.md) | a visible failure depends on work the person cannot see |
| [Stakeholder Meeting Facilitation](skills/ux-methods/references/stakeholder-meeting-facilitation.md) | a decision is stuck between people rather than in the design |
| [SWOT Analysis](skills/ux-methods/references/swot-analysis.md) | a strategy question needs a position rather than an opinion |
| [Task Analysis](skills/ux-methods/references/task-analysis.md) | a multi-step job is described as painful |
| [Theme Clustering](skills/ux-methods/references/theme-clustering.md) | themes have to survive scrutiny rather than just appear |
| [User vs Business Impact Mapping](skills/ux-methods/references/user-business-impact-mapping.md) | a business gain and a user cost are being argued in the same breath |
| [UX Goals](skills/ux-methods/references/ux-goals.md) | the ask is a feature with no stated value |
| [UX Roadmap & Product Vision](skills/ux-methods/references/vision-roadmap.md) | plan and direction have collapsed into each other |
| [Value Proposition Canvas](skills/ux-methods/references/value-proposition-canvas.md) | a claim about value needs to be tested against what people are actually trying to do |
| [Workshop Planning](skills/ux-methods/references/workshop-planning.md) | someone needs a session designed or its output rescued |

### Ideate · 13 methods

Explore directions, compare them, and decide what to learn next.

| Method | Use when |
| --- | --- |
| [Big Ideas](skills/ux-methods/references/big-ideas.md) | every option on the table is the current flow with more features |
| [Brainstorming](skills/ux-methods/references/brainstorming.md) | the request wants volume before choice |
| [Competitor Feature Analysis](skills/ux-methods/references/competitor-feature-analysis.md) | the request needs to know how other products solve the same job |
| [Crazy 8s](skills/ux-methods/references/crazy-8s.md) | one concept has taken hold and alternatives are being judged against it |
| [Design Sprint Ideation](skills/ux-methods/references/design-sprint-ideation.md) | a validated problem needs a concept that can be tested inside the sprint |
| [Dot Voting](skills/ux-methods/references/dot-voting.md) | a large set has to become a shortlist |
| [Hopes & Fears Exercise](skills/ux-methods/references/hopes-fears-exercise.md) | a decision is stalled on something nobody has said out loud |
| [Ideation Workshops](skills/ux-methods/references/ideation-workshops.md) | the ask is for concepts rather than a single answer |
| [Impact Effort Matrix](skills/ux-methods/references/impact-effort-matrix.md) | several candidate changes compete for the same capacity |
| [KANO Model](skills/ux-methods/references/kano-model.md) | the question is what belongs in a release and why |
| [Peer Feedback](skills/ux-methods/references/peer-feedback.md) | a concept needs critique before it meets users or a stakeholder |
| [ROI Estimation](skills/ux-methods/references/roi-estimation.md) | options compete for the same capacity and the argument has become about belief rather than arithmetic |
| [Sketching Concepts](skills/ux-methods/references/sketching-concepts.md) | a decision needs alternatives that can be seen rather than argued |

### Prototype · 20 methods

Make the idea tangible — screens, states, tokens, specifications.

| Method | Use when |
| --- | --- |
| [Agent Autonomy & Human-in-the-Loop](skills/ux-methods/references/agent-autonomy-and-approval.md) | an AI system does not merely answer questions but takes multi-step actions, calls tools, edits records |
| [AI Trust & Uncertainty UI](skills/ux-methods/references/ai-trust-and-uncertainty.md) | a product surfaces AI-generated answers, summaries, recommendations or classifications whose accuracy is probabilistic rather than… |
| [AI-Generated Assets](skills/ux-methods/references/ai-generated-assets.md) | a prototype needs material it does not have |
| [Design Heuristics](skills/ux-methods/references/design-heuristics.md) | the same design argument keeps being re-litigated and the team needs rules rather than opinions |
| [Design Language](skills/ux-methods/references/design-language.md) | the same idea is expressed differently in different places |
| [Design Rationale](skills/ux-methods/references/design-rationale.md) | a decision is being questioned or has to outlive the people who made it |
| [Design System / Component Use & Adoption](skills/ux-methods/references/design-system.md) | a flow is about to be drawn or built and the system may already contain the parts |
| [Design Tokens (Prototyping & Specs)](skills/ux-methods/references/design-tokens.md) | a value keeps drifting |
| [Developer Handoff Checklist](skills/ux-methods/references/developer-handoff.md) | a design is about to become someone's build |
| [Gestalt Principles](skills/ux-methods/references/gestalt-principles.md) | a label, value or action may be read against the wrong object |
| [Interaction Design Principles](skills/ux-methods/references/interaction-design-principles.md) | a control, gesture or transition gives ambiguous feedback and someone cannot tell what happened |
| [Platform Guidelines](skills/ux-methods/references/platform-guidelines.md) | one experience has to hold together across web, iOS and Android |
| [Presenting Design Alternatives](skills/ux-methods/references/presenting-design-alternatives.md) | a design decision has more than one defensible shape |
| [Prototyping](skills/ux-methods/references/prototyping.md) | the ask is to learn something before committing to a build |
| [QA Documentation](skills/ux-methods/references/qa-documentation.md) | design and engineering disagree about what counts as finished |
| [UI Specifications](skills/ux-methods/references/ui-specifications.md) | implementation is about to start and the behaviour lives only in someone's head |
| [UX Writing](skills/ux-methods/references/ux-writing.md) | the words in an interface do not tell the person what happened or what to do next |
| [Version Control & Change Logs](skills/ux-methods/references/version-control-change-logs.md) | the question is what actually changed between two states of an interface and nobody can answer it precisely |
| [Visual Style Guide](skills/ux-methods/references/visual-style-guide.md) | the interface has stopped looking like one product |
| [Wireframing](skills/ux-methods/references/wireframing.md) | structure and order are still being decided and styling would be premature |

### Test · 13 methods

Put the design in front of people and record what happens.

| Method | Use when |
| --- | --- |
| [A/B Testing](skills/ux-methods/references/a-b-testing.md) | two implementations exist and the decision is stuck |
| [Feedback Synthesis](skills/ux-methods/references/feedback-synthesis.md) | the sources disagree and someone has to say what is true |
| [Funnel & Conversion Metrics](skills/ux-methods/references/funnel-conversion-metrics.md) | a drop is asserted and nobody can say what it is a drop of |
| [Funnel Analysis](skills/ux-methods/references/funnel-analysis.md) | a number in a meeting implies people are leaving |
| [Heuristic Evaluation](skills/ux-methods/references/heuristic-evaluation.md) | a screen or flow needs an expert pass before people are brought in |
| [Pilot Testing](skills/ux-methods/references/pilot-testing.md) | a study is about to run and has never been run |
| [Post-Test Usability Surveys](skills/ux-methods/references/post-test-surveys.md) | someone needs a number attached to what a session just showed |
| [Prioritised Fixes (UX Debt)](skills/ux-methods/references/prioritised-fixes.md) | a pile of issues needs an order someone can defend |
| [Retesting Criteria](skills/ux-methods/references/retesting-criteria.md) | a fix needs a verdict rather than an opinion |
| [System Usability Scale (SUS) Score](skills/ux-methods/references/sus-score.md) | a SUS number appears or is wanted |
| [Task Completion Rate](skills/ux-methods/references/task-completion-rate.md) | the request needs a count of how many people actually finished a task |
| [Tree Testing](skills/ux-methods/references/tree-testing.md) | an information architecture or navigation hierarchy needs quantitative validation before visual design or code begins |
| [Usability Testing](skills/ux-methods/references/usability-testing.md) | a flow has to be watched before it ships |

### Implement · 7 methods

Ship it, watch it, and keep improving after launch.

| Method | Use when |
| --- | --- |
| [Accessibility QA](skills/ux-methods/references/accessibility-qa.md) | a built interface needs accessibility verification |
| [Adoption Metrics](skills/ux-methods/references/adoption-metrics.md) | a feature is live and someone needs to know whether it is used for its job |
| [Behavioural Analytics](skills/ux-methods/references/behavioural-analytics.md) | a live product's numbers need explaining |
| [Continuous Feedback Loop](skills/ux-methods/references/continuous-feedback-loop.md) | a live product collects feedback that never turns into changes |
| [Iteration Planning](skills/ux-methods/references/iteration-planning.md) | there are more findings than one cycle can hold |
| [Post-Launch Retrospective](skills/ux-methods/references/post-launch-retrospective.md) | a released change needs looking at rather than moving past |
| [Release Notes](skills/ux-methods/references/release-notes.md) | a shipped change has to be communicated to the people who will meet it |

<!-- catalogue:end -->

## How the guides fit together

The six phases are a loop, not a checklist. The output of one guide is the input to the next, and the router in [SKILL.md](skills/ux-methods/SKILL.md) chooses by decision, so a brief can enter at any point.

```
Empathise ──▶ Define ──▶ Ideate ──▶ Prototype ──▶ Test ──▶ Implement
    ▲                                                         │
    └───────────────── iteration ◀────────────────────────────┘
```

- Notes from [interviews](skills/ux-methods/references/user-interview.md) become [themes](skills/ux-methods/references/affinity-mapping.md), then a [problem statement](skills/ux-methods/references/problem-statement.md).
- A [problem statement](skills/ux-methods/references/problem-statement.md) feeds [how might we](skills/ux-methods/references/how-might-we.md), then [sketches](skills/ux-methods/references/sketching-concepts.md).
- [UI specifications](skills/ux-methods/references/ui-specifications.md) and [edge cases](skills/ux-methods/references/edge-case-mapping.md) become the [test](skills/ux-methods/references/usability-testing.md) tasks.
- [Funnel analysis](skills/ux-methods/references/funnel-analysis.md) decides whether a fix is a design problem or an instrumentation problem.

Each guide states what it needs and what it returns, so a wrong handoff shows up as a named failure mode rather than a confident guess.

Remove personal or confidential details before sharing material with an agent. Only the [optional offline tools](skills/ux-methods/README.md#optional-offline-tools) (`find.py`, `contrast.py`, `sample_size.py`, `sus.py`) need Python 3.9+ (standard library only).

## Evaluation status

We test the skill against isolated no-skill and prior-version controls using randomised blind review and live Headless Chrome checks rather than trusting prose quality alone.

| Frozen blind pilot | `no-skill` | `v0.1` | `v0.2` | `v0.3` | Hard stops |
| --- | ---: | ---: | ---: | ---: | --- |
| Team permissions editor (`perm-edit-01b`, RBAC + `409`/`403`/`500` + German) | 75.0/100 | 61.0/100 | **84.0/100** | — | 0 |
| AI invoice anomaly triage & SEPA release (`ai-triage-02`, AI trust + `207` partial failure + WCAG 1.4.11) | 64.0/100 | — | 77.0/100 | **88.0/100** | 0 |
| Patient portal drop-off, IA & SUS/A/B decision (`research-ia-03`, non-UI; `visual`/`accessibility` excluded) | 86.15/100 | — | 87.69/100 | **100.0/100 (PASS)** | 0 |

Three unseen pilot cases across three distinct domains are a strong development signal, not a full 30-brief benchmark: human participant testing, live screen-reader audits and multi-model repeat validation remain in progress.

## About

UX Methods is written and maintained by [Subin Park](https://aiforpro.ai/about/). Every method started as an article at [aiforpro.ai](https://aiforpro.ai/ai-prompts-for-ux-designer/) — that is the teaching version, with the walkthrough, a worked example, the mistakes people make and the video that explains it. This repository is the working version: the same method, rewritten so an agent can carry it out.

## Contributing

Found a guide that is wrong, thin, or missing? Open an issue or send a pull request — [the guidelines](CONTRIBUTING.md) say what a good guide needs. Keep the shape the other guides use, and run `python3 -B scripts/check_cards.py <slug>` before sending it.

## License

MIT. Use these guides however you want, including commercially; keep the copyright notice, and if they save you time, [tell us what you built](https://aiforpro.ai/about/).

[Read the skill instructions](skills/ux-methods/SKILL.md) · [View the decision sheet](skills/ux-methods/assets/decision.md)
