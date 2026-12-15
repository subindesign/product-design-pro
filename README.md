# Product Design Pro

**An Agent Skill for product design and UX decisions.** Give your coding agent a brief, a screen or research notes. It picks a method, separates evidence from assumptions and turns the result into a design decision, a specification or a test plan.

By [AIforPro](https://aiforpro.ai) · [What’s new in v0.6.0](https://github.com/subindesign/product-design-pro/releases/tag/v0.6.0) · [90 methods](#browse-by-design-thinking-phase) · [Evaluation results](#evaluation-status) · [MIT](LICENSE)

## Install

Run this in your project and choose your agent in the installer. [Upgrading from UX Methods?](#migrating-from-ux-methods)

```sh
npx skills add subindesign/product-design-pro
```

**Already have the repository open?** Ask your agent to read [`skills/product-design-pro/SKILL.md`](skills/product-design-pro/SKILL.md) and follow the example below. You can try the skill without installing it.

<details>
<summary>Manual installation and updates</summary>

Copy the entire [product-design-pro folder](skills/product-design-pro/) into your [Agent Skills](https://agentskills.io/specification) client’s skills directory. For example, a project installation for Codex places the entry point at `.agents/skills/product-design-pro/SKILL.md`. For Claude Code, use `.claude/skills/product-design-pro/SKILL.md`.

To update, save any local edits first and replace the complete skill folder. Check that the agent can read the adjacent `references/` directory.

</details>

## Try it

Try this checkout question with simulated data.

> Use `product-design-pro` and its Funnel Analysis card. We added an order review screen. We tracked 100 distinct attempts for 24 hours after payment submission. Analytics recorded confirmations for 82. The server marked 94 as paid, including all 82. Should we remove the review screen? Give me a decision and the first check to run.

**Keep the review screen for now.** The sample starts after review, so it excludes everyone who left on that screen. First, compare the share of checkout attempts that reached payment submission before and after the change. Count each attempt once and use the same customer group and time window.

| What [Funnel Analysis](skills/product-design-pro/references/funnel-analysis.md) uncovers | Next check |
| --- | --- |
| 12 paid attempts have no recorded confirmation (94 − 82). | Trace the 12 attempts. Did the screen fail to appear, or did analytics miss the event? |
| 6 attempts have no confirmed payment (100 − 94). | Check payment status before offering a retry. A late success could lead to a duplicate order. |

[See more worked decisions](skills/product-design-pro/references/cases.md) · [Use the decision sheet](skills/product-design-pro/assets/decision.md)

## What to bring

Remove personal and confidential details before sharing material with your agent.

| Start with | Ask for | Example method |
| --- | --- | --- |
| Interview notes | Themes with supporting observations and exceptions | [Affinity Mapping](skills/product-design-pro/references/affinity-mapping.md) |
| A proposed feature | A problem statement that leaves room for other solutions | [Problem Statement](skills/product-design-pro/references/problem-statement.md) |
| A screenshot and a user task | Prioritised fixes and a list of checks that need a working build | [Heuristic Evaluation](skills/product-design-pro/references/heuristic-evaluation.md) |
| A booking that can time out | Screen states, exact messages and rules for retrying safely | [UI Specifications](skills/product-design-pro/references/ui-specifications.md#output) |
| An agent that changes records | Which actions need approval and how to handle a partial failure | [Agent Autonomy](skills/product-design-pro/references/agent-autonomy-and-approval.md) |
| A proposed menu | Tasks and success measures for finding an item without help | [Tree Testing](skills/product-design-pro/references/tree-testing.md#output) |

## Browse by Design Thinking phase

You can describe the decision in your own words. The agent opens a clear match directly or compares the inputs and outputs in the [method index](skills/product-design-pro/references/index.md). Start in any phase. Each card includes a procedure, a worked example with simulated data, failure modes and sources.

<!-- catalogue:start -->

<details>
<summary><strong>Empathise</strong> · 11 methods · What are people trying to do?</summary>

- [Card Sorting](skills/product-design-pro/references/card-sorting.md)
- [Customer Journey Mapping](skills/product-design-pro/references/customer-journey-mapping.md)
- [Data Analysis Report](skills/product-design-pro/references/data-analysis-report.md)
- [Ecosystem Mapping (Experience Mapping)](skills/product-design-pro/references/ecosystem-mapping.md)
- [Empathy Mapping](skills/product-design-pro/references/empathy-mapping.md)
- [Focus Group](skills/product-design-pro/references/focus-group.md)
- [Funnel Analysis](skills/product-design-pro/references/funnel-analysis.md)
- [Quantitative Survey](skills/product-design-pro/references/quantitative-survey.md)
- [Service Blueprint](skills/product-design-pro/references/service-blueprint.md)
- [Storyboarding](skills/product-design-pro/references/storyboarding.md)
- [User Interview](skills/product-design-pro/references/user-interview.md)

</details>

<details>
<summary><strong>Define</strong> · 19 methods · Which problem should we solve?</summary>

- [5 Whys](skills/product-design-pro/references/5-whys.md)
- [Affinity Mapping](skills/product-design-pro/references/affinity-mapping.md)
- [Competitive Analysis](skills/product-design-pro/references/competitive-analysis.md)
- [How Might We](skills/product-design-pro/references/how-might-we.md)
- [Jobs-to-be-Done (JTBD) Mapping](skills/product-design-pro/references/jobs-to-be-done.md)
- [Key Performance Indicators (KPIs)](skills/product-design-pro/references/kpis.md)
- [Mental Model Mapping](skills/product-design-pro/references/mental-model-mapping.md)
- [Objectives and Key Results (OKRs)](skills/product-design-pro/references/okrs.md)
- [Opportunity Mapping](skills/product-design-pro/references/opportunity-mapping.md)
- [Pain Point Analysis](skills/product-design-pro/references/pain-point-analysis.md)
- [Persona Development](skills/product-design-pro/references/persona-development.md)
- [Problem Statement](skills/product-design-pro/references/problem-statement.md)
- [Product Goal Setting](skills/product-design-pro/references/product-goal-setting.md)
- [SWOT Analysis](skills/product-design-pro/references/swot-analysis.md)
- [Task Analysis](skills/product-design-pro/references/task-analysis.md)
- [User vs Business Impact Mapping](skills/product-design-pro/references/user-business-impact-mapping.md)
- [UX Goals](skills/product-design-pro/references/ux-goals.md)
- [UX Roadmap & Product Vision](skills/product-design-pro/references/vision-roadmap.md)
- [Value Proposition Canvas](skills/product-design-pro/references/value-proposition-canvas.md)

</details>

<details>
<summary><strong>Ideate</strong> · 16 methods · Which options are worth exploring?</summary>

- [Big Ideas](skills/product-design-pro/references/big-ideas.md)
- [Brainstorming](skills/product-design-pro/references/brainstorming.md)
- [Competitor Feature Analysis](skills/product-design-pro/references/competitor-feature-analysis.md)
- [Crazy 8s](skills/product-design-pro/references/crazy-8s.md)
- [Design Sprint Ideation](skills/product-design-pro/references/design-sprint-ideation.md)
- [Dot Voting](skills/product-design-pro/references/dot-voting.md)
- [Hopes & Fears Exercise](skills/product-design-pro/references/hopes-fears-exercise.md)
- [Ideation Workshops](skills/product-design-pro/references/ideation-workshops.md)
- [Impact Effort Matrix](skills/product-design-pro/references/impact-effort-matrix.md)
- [KANO Model](skills/product-design-pro/references/kano-model.md)
- [Peer Feedback](skills/product-design-pro/references/peer-feedback.md)
- [ROI Estimation](skills/product-design-pro/references/roi-estimation.md)
- [Sketching Concepts](skills/product-design-pro/references/sketching-concepts.md)
- [Stakeholder Meeting Facilitation](skills/product-design-pro/references/stakeholder-meeting-facilitation.md)
- [Theme Clustering](skills/product-design-pro/references/theme-clustering.md)
- [Workshop Planning](skills/product-design-pro/references/workshop-planning.md)

</details>

<details>
<summary><strong>Prototype</strong> · 25 methods · How should the experience work?</summary>

- [Accessibility Guidelines](skills/product-design-pro/references/accessibility-guidelines.md)
- [Agent Autonomy & Human-in-the-Loop](skills/product-design-pro/references/agent-autonomy-and-approval.md)
- [AI Trust & Uncertainty UI](skills/product-design-pro/references/ai-trust-and-uncertainty.md)
- [AI-Generated Assets](skills/product-design-pro/references/ai-generated-assets.md)
- [Design Heuristics](skills/product-design-pro/references/design-heuristics.md)
- [Design Language](skills/product-design-pro/references/design-language.md)
- [Design Rationale](skills/product-design-pro/references/design-rationale.md)
- [Design System / Component Use & Adoption](skills/product-design-pro/references/design-system.md)
- [Design Tokens (Prototyping & Specs)](skills/product-design-pro/references/design-tokens.md)
- [Developer Handoff Checklist](skills/product-design-pro/references/developer-handoff.md)
- [Edge Case Mapping](skills/product-design-pro/references/edge-case-mapping.md)
- [Elevator Pitch](skills/product-design-pro/references/elevator-pitch.md)
- [Gestalt Principles](skills/product-design-pro/references/gestalt-principles.md)
- [Information Architecture](skills/product-design-pro/references/information-architecture.md)
- [Interaction Design Principles](skills/product-design-pro/references/interaction-design-principles.md)
- [Platform Guidelines](skills/product-design-pro/references/platform-guidelines.md)
- [Presenting Design Alternatives](skills/product-design-pro/references/presenting-design-alternatives.md)
- [Prototyping](skills/product-design-pro/references/prototyping.md)
- [QA Documentation](skills/product-design-pro/references/qa-documentation.md)
- [Stakeholder Storytelling](skills/product-design-pro/references/stakeholder-storytelling.md)
- [UI Specifications](skills/product-design-pro/references/ui-specifications.md)
- [UX Writing](skills/product-design-pro/references/ux-writing.md)
- [Version Control & Change Logs](skills/product-design-pro/references/version-control-change-logs.md)
- [Visual Style Guide](skills/product-design-pro/references/visual-style-guide.md)
- [Wireframing](skills/product-design-pro/references/wireframing.md)

</details>

<details>
<summary><strong>Test</strong> · 13 methods · How will we know it works?</summary>

- [A/B Testing](skills/product-design-pro/references/a-b-testing.md)
- [Feedback Synthesis](skills/product-design-pro/references/feedback-synthesis.md)
- [Funnel & Conversion Metrics](skills/product-design-pro/references/funnel-conversion-metrics.md)
- [Heuristic Evaluation](skills/product-design-pro/references/heuristic-evaluation.md)
- [Iteration Planning](skills/product-design-pro/references/iteration-planning.md)
- [Pilot Testing](skills/product-design-pro/references/pilot-testing.md)
- [Post-Test Usability Surveys](skills/product-design-pro/references/post-test-surveys.md)
- [Prioritised Fixes (UX Debt)](skills/product-design-pro/references/prioritised-fixes.md)
- [Retesting Criteria](skills/product-design-pro/references/retesting-criteria.md)
- [System Usability Scale (SUS) Score](skills/product-design-pro/references/sus-score.md)
- [Task Completion Rate](skills/product-design-pro/references/task-completion-rate.md)
- [Tree Testing](skills/product-design-pro/references/tree-testing.md)
- [Usability Testing](skills/product-design-pro/references/usability-testing.md)

</details>

<details>
<summary><strong>Implement</strong> · 6 methods · What should we check at launch and beyond?</summary>

- [Accessibility QA](skills/product-design-pro/references/accessibility-qa.md)
- [Adoption Metrics](skills/product-design-pro/references/adoption-metrics.md)
- [Behavioural Analytics](skills/product-design-pro/references/behavioural-analytics.md)
- [Continuous Feedback Loop](skills/product-design-pro/references/continuous-feedback-loop.md)
- [Post-Launch Retrospective](skills/product-design-pro/references/post-launch-retrospective.md)
- [Release Notes](skills/product-design-pro/references/release-notes.md)

</details>

<!-- catalogue:end -->

The guides work in Markdown. The [optional offline tools](skills/product-design-pro/README.md#optional-offline-tools) use Python 3.9+ and the standard library for English keyword search, contrast and HTML checks, sample sizes and usability scores.

## Evaluation status

### v0.6.0 release checks · 16 December 2026

All **32 package tests** passed. All **90 cards** passed structural checks and include a worked example. Real-world task outcomes remain untested.

The optional keyword finder ranked an accepted method first on **30 of 30** queries in one English set and **14 of 18** in another. An accepted method appeared in the top three on all 48. Both sets informed tuning. The agent’s default Markdown selection process needs a separate evaluation.

### Blind review of 90 methods

We compared answers to one English practice question per method during development. Each question named the method. The revised cards met more targeted checks than the unaided model. **Neither set of cards had a clear advantage over the other.**

| Guidance available | Met the task-specific check | Passed the overall rubric |
| --- | ---: | ---: |
| No skill | 78/90 | 77/90 |
| Original cards | 88/90 | 84/90 |
| Revised cards | 88/90 | 85/90 |

Five cards received another edit. On **five new questions** about those methods, overall passes rose from 3/5 to 5/5. This follow-up is separate from the 90-question comparison. Both exercises preceded final edits to v0.6.0.

<details>
<summary>How the comparison was scored</summary>

GPT-6 produced 270 answers of up to 75 words each. A separate GPT-6 reviewer saw each set of three answers in random order with the conditions hidden. Each set had one reviewer.

The task-specific check asked whether the answer handled a particular issue. The overall rubric scored problem framing, readiness to act and use of evidence. Passing required at least 90/100, at least 4/5 on each applicable core criterion and no critical failure.

All three answers earned full marks on 53 of 90 questions. Some tasks closely resembled the worked examples. The exercise involved no human reviewers or participants.

</details>

<details>
<summary>Earlier results and the v0.4.0 correction</summary>

**v0.5.0** · In a simulated booking task, all four prototypes recovered a booking after a lost confirmation. In a separate check, reloading before confirmation preserved the draft in both prototypes built with Product Design Pro. The other two lost the edits.

On 30 short English questions, v0.5.0 scored above the unaided model four times, tied 23 times and scored below it three times.

**v0.4.0 correction · 15 December 2026** · A recheck uncovered lost work in the invoice prototype. After a simulated send timeout, reloading reset an edited rate from 125 to 120 and cleared the send lock. The unaided prototype preserved both. The v0.4.0 result fails the lost-work rule despite its numerical score. No second email was sent.

[See the five earlier pilot scores, review criteria and limitations](https://github.com/subindesign/product-design-pro/blob/v0.6.0/README.md#evaluation-status)

</details>

## Migrating from UX Methods

The skill ID changed from `ux-methods` to `product-design-pro` in v0.4.0. Method filenames stayed the same.

1. If you cloned the old repository, update its remote with `git remote set-url origin https://github.com/subindesign/product-design-pro.git` and run `git pull --ff-only` on `main`.
2. [Install the new skill](#install) in the same scope. Update selectors and replace `skills/ux-methods/` with `skills/product-design-pro/` in links and scripts.
3. Move the old folder and any customisations outside the skills directory. [Try the checkout example](#try-it) to check that the agent can load the new copy.

---

Maintained by [Subin Park](https://aiforpro.ai/about/) for [AIforPro](https://aiforpro.ai/ai-prompts-for-ux-designer/). Each guide links to its sources.

[Package guide](skills/product-design-pro/README.md) · [Contribution guidelines](CONTRIBUTING.md) · [MIT licence](LICENSE)
