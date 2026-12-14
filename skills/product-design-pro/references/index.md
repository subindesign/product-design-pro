# Method finder

Read by decision, not by sequence. Each row is a method card: the middle column
is the trigger, the last column is what you hand back. Open the card and follow it;
the card's Procedure, Rules and Failure modes are the contract. For full-text
trigger search across colloquial queries, run `python3 scripts/find.py "<query>"`.

Phase labels come from the source articles and are a filing convenience, not a
required order — read across them whenever the brief does.

## Empathise

| Method | Use this when | Returns |
| --- | --- | --- |
| [Accessibility Guidelines](accessibility-guidelines.md) | requirements are being set before the build and someone asks the inclusive question | a requirement-to-test matrix |
| [Card Sorting](card-sorting.md) | the request is about where things belong | a sort plan plus a grouping table over the item set |
| [Customer Journey Mapping](customer-journey-mapping.md) | the experience spans sessions, channels or handoffs and nobody can see the whole of it | a phase-by-phase journey for one actor in one scenario |
| [Ecosystem Mapping (Experience Mapping)](ecosystem-mapping.md) | several organisations, channels or internal teams shape one experience and no single team can see the whole of it | a relationship map of one experience |
| [Empathy Mapping](empathy-mapping.md) | a team is arguing about what a user "must be feeling" without pointing at anything the person said or did | a single-actor evidence map across Says, Thinks, Does and Feels |
| [Focus Group](focus-group.md) | the ask is about shared attitudes, language or first impressions rather than behaviour | a discussion guide |
| [Quantitative Survey](quantitative-survey.md) | a decision needs a number rather than another anecdote | a fielded questionnaire with its sampling frame, a per-item distribution table |
| [Stakeholder Storytelling](stakeholder-storytelling.md) | stakeholders describe competing versions of the same service problem and the room cannot agree until the internal story is on the table | a set of dated, attributed incidents |
| [Storyboarding](storyboarding.md) | a concept only makes sense away from the screen | a scene strip for one path |
| [User Interview](user-interview.md) | the request needs the reasoning behind a behaviour that numbers cannot explain | a discussion guide plus a themed evidence set |

## Define

| Method | Use this when | Returns |
| --- | --- | --- |
| [5 Whys](5-whys.md) | a failure keeps recurring and the team already has its explanation | a numbered causal chain with a mechanism and an evidence state on every link |
| [Affinity Mapping](affinity-mapping.md) | the request hands you a pile rather than a question | a cluster set |
| [Competitive Analysis](competitive-analysis.md) | the question is about position rather than parity | a position statement |
| [Data Analysis Report](data-analysis-report.md) | a decision is waiting on numbers someone supplied | a findings report |
| [Edge Case Mapping](edge-case-mapping.md) | a flow works on the happy path and nobody has said what happens when it does not | an exception matrix over one flow |
| [Elevator Pitch](elevator-pitch.md) | a direction needs a decision from someone with less context and less time | a spoken pitch of under a minute |
| [How Might We](how-might-we.md) | the ask arrives as a solution or a business wish and the real problem is still unstated | a numbered set of four to six candidate questions |
| [Information Architecture](information-architecture.md) | people cannot find things and the fix is being argued as a nav tweak | a sitemap with parent/child relationships and a label for every node |
| [Jobs-to-be-Done (JTBD) Mapping](jobs-to-be-done.md) | a team is defining users by demographics or feature requests instead of the progress people are trying to make | a grounded JTBD map |
| [Key Performance Indicators (KPIs)](kpis.md) | someone needs a number that will actually govern a decision | a KPI set of three to five indicators |
| [Mental Model Mapping](mental-model-mapping.md) | the product's structure and people's expectations disagree | a two-layer map |
| [Objectives and Key Results (OKRs)](okrs.md) | a period needs a shared outcome | one objective for the period with two to three key results |
| [Opportunity Mapping](opportunity-mapping.md) | several needs compete for one outcome | an opportunity tree |
| [Pain Point Analysis](pain-point-analysis.md) | the complaints are numerous and undifferentiated | pain points mapped to journey steps |
| [Persona Development](persona-development.md) | the request asks who the product is for | two to five behaviour-based persona records with their evidence base |
| [Problem Statement](problem-statement.md) | the brief arrives with the answer already in it | one problem statement |
| [Product Goal Setting](product-goal-setting.md) | a team needs one outcome to organise around before initiatives get chosen | one product goal |
| [Service Blueprint](service-blueprint.md) | a visible failure depends on work the person cannot see | a swimlane blueprint for one journey |
| [Stakeholder Meeting Facilitation](stakeholder-meeting-facilitation.md) | a decision is stuck between people rather than in the design | a decision record |
| [SWOT Analysis](swot-analysis.md) | a strategy question needs a position rather than an opinion | a four-quadrant matrix |
| [Task Analysis](task-analysis.md) | a multi-step job is described as painful | a hierarchical task map for one scenario |
| [Theme Clustering](theme-clustering.md) | themes have to survive scrutiny rather than just appear | a theme codebook |
| [User vs Business Impact Mapping](user-business-impact-mapping.md) | a business gain and a user cost are being argued in the same breath | a two-sided impact map joined row by row into consequence statements |
| [UX Goals](ux-goals.md) | the ask is a feature with no stated value | goal statements in "wants to … so they can …" form |
| [UX Roadmap & Product Vision](vision-roadmap.md) | plan and direction have collapsed into each other | a one-sentence UX vision, two to four goals it implies, and three to six themes |
| [Value Proposition Canvas](value-proposition-canvas.md) | a claim about value needs to be tested against what people are actually trying to do | a completed canvas for one segment |
| [Workshop Planning](workshop-planning.md) | someone needs a session designed or its output rescued | an alignment plan naming the single decision and its owner |

## Ideate

| Method | Use this when | Returns |
| --- | --- | --- |
| [Big Ideas](big-ideas.md) | every option on the table is the current flow with more features | a small set of extreme directions |
| [Brainstorming](brainstorming.md) | the request wants volume before choice | a ranked shortlist of around ten candidate ideas |
| [Competitor Feature Analysis](competitor-feature-analysis.md) | the request needs to know how other products solve the same job | a feature-by-task matrix over 2–4 products |
| [Crazy 8s](crazy-8s.md) | one concept has taken hold and alternatives are being judged against it | eight numbered frames for one challenge |
| [Design Sprint Ideation](design-sprint-ideation.md) | a validated problem needs a concept that can be tested inside the sprint | three to four storyboarded concepts |
| [Dot Voting](dot-voting.md) | a large set has to become a shortlist | a ranked shortlist with vote weight |
| [Hopes & Fears Exercise](hopes-fears-exercise.md) | a decision is stalled on something nobody has said out loud | a register of hopes and fears in the first person, separated by who holds them |
| [Ideation Workshops](ideation-workshops.md) | the ask is for concepts rather than a single answer | a ranked shortlist of two to four named concept directions |
| [Impact Effort Matrix](impact-effort-matrix.md) | several candidate changes compete for the same capacity | a quadrant table of candidate changes with impact and effort ranges |
| [KANO Model](kano-model.md) | the question is what belongs in a release and why | a per-feature classification table |
| [Peer Feedback](peer-feedback.md) | a concept needs critique before it meets users or a stakeholder | a critique log |
| [ROI Estimation](roi-estimation.md) | options compete for the same capacity and the argument has become about belief rather than arithmetic | a per-option table |
| [Sketching Concepts](sketching-concepts.md) | a decision needs alternatives that can be seen rather than argued | three to five comparable low-fidelity concepts |

## Prototype

| Method | Use this when | Returns |
| --- | --- | --- |
| [Agent Autonomy & Human-in-the-Loop](agent-autonomy-and-approval.md) | an AI system does not merely answer questions but takes multi-step actions, calls tools, edits records, sends messages or spends money on a user's behalf | an autonomy and control specification |
| [AI Trust & Uncertainty UI](ai-trust-and-uncertainty.md) | a product surfaces AI-generated answers, summaries, recommendations or classifications whose accuracy is probabilistic rather than guaranteed | an AI trust contract per output surface |
| [AI-Generated Assets](ai-generated-assets.md) | a prototype needs material it does not have | an asset pack |
| [Design Heuristics](design-heuristics.md) | the same design argument keeps being re-litigated and the team needs rules rather than opinions | a short set of house heuristics |
| [Design Language](design-language.md) | the same idea is expressed differently in different places | a design language specification |
| [Design Rationale](design-rationale.md) | a decision is being questioned or has to outlive the people who made it | one decision record per contested choice |
| [Design System / Component Use & Adoption](design-system.md) | a flow is about to be drawn or built and the system may already contain the parts | a per-chunk reuse decision |
| [Design Tokens (Prototyping & Specs)](design-tokens.md) | a value keeps drifting | a primitive and semantic token set |
| [Developer Handoff Checklist](developer-handoff.md) | a design is about to become someone's build | a handoff packet |
| [Gestalt Principles](gestalt-principles.md) | a label, value or action may be read against the wrong object | a grouping rationale per screen |
| [Interaction Design Principles](interaction-design-principles.md) | a control, gesture or transition gives ambiguous feedback and someone cannot tell what happened | a transition table per control |
| [Platform Guidelines](platform-guidelines.md) | one experience has to hold together across web, iOS and Android | a platform delta table |
| [Presenting Design Alternatives](presenting-design-alternatives.md) | a design decision has more than one defensible shape | a decision sheet |
| [Prototyping](prototyping.md) | the ask is to learn something before committing to a build | a prototype plan plus the built slice |
| [QA Documentation](qa-documentation.md) | design and engineering disagree about what counts as finished | a reproducible QA record per flow or screen |
| [UI Specifications](ui-specifications.md) | implementation is about to start and the behaviour lives only in someone's head | a state-by-state contract per control |
| [UX Writing](ux-writing.md) | the words in an interface do not tell the person what happened or what to do next | copy in context |
| [Version Control & Change Logs](version-control-change-logs.md) | the question is what actually changed between two states of an interface and nobody can answer it precisely | a dated change record for one version |
| [Visual Style Guide](visual-style-guide.md) | the interface has stopped looking like one product | a role-based specimen set |
| [Wireframing](wireframing.md) | structure and order are still being decided and styling would be premature | an annotated low-fidelity screen set |

## Test

| Method | Use this when | Returns |
| --- | --- | --- |
| [A/B Testing](a-b-testing.md) | two implementations exist and the decision is stuck | a pre-registered experiment brief |
| [Feedback Synthesis](feedback-synthesis.md) | the sources disagree and someone has to say what is true | a dated evidence table |
| [Funnel & Conversion Metrics](funnel-conversion-metrics.md) | a drop is asserted and nobody can say what it is a drop of | a dated metric dictionary |
| [Funnel Analysis](funnel-analysis.md) | a number in a meeting implies people are leaving | a step table |
| [Heuristic Evaluation](heuristic-evaluation.md) | a screen or flow needs an expert pass before people are brought in | an inspection record |
| [Pilot Testing](pilot-testing.md) | a study is about to run and has never been run | a readiness record |
| [Post-Test Usability Surveys](post-test-surveys.md) | someone needs a number attached to what a session just showed | a per-participant, per-task rating table joined to the session evidence |
| [Prioritised Fixes (UX Debt)](prioritised-fixes.md) | a pile of issues needs an order someone can defend | an ordered fix register |
| [Retesting Criteria](retesting-criteria.md) | a fix needs a verdict rather than an opinion | a retest protocol plus a verdict per original issue |
| [System Usability Scale (SUS) Score](sus-score.md) | a SUS number appears or is wanted | a scored, anonymised response file |
| [Task Completion Rate](task-completion-rate.md) | the request needs a count of how many people actually finished a task | a per-task table of eligible attempts |
| [Tree Testing](tree-testing.md) | an information architecture or navigation hierarchy needs quantitative validation before visual design or code begins | a tree-test plan or scored results table |
| [Usability Testing](usability-testing.md) | a flow has to be watched before it ships | a session script with an observable success state per task |

## Implement

| Method | Use this when | Returns |
| --- | --- | --- |
| [Accessibility QA](accessibility-qa.md) | a built interface needs accessibility verification | a barrier report |
| [Adoption Metrics](adoption-metrics.md) | a feature is live and someone needs to know whether it is used for its job | an adoption specification |
| [Behavioural Analytics](behavioural-analytics.md) | a live product's numbers need explaining | ordered behaviour paths per comparable segment with the deviation |
| [Continuous Feedback Loop](continuous-feedback-loop.md) | a live product collects feedback that never turns into changes | a running insight log |
| [Iteration Planning](iteration-planning.md) | there are more findings than one cycle can hold | a next-cycle plan |
| [Post-Launch Retrospective](post-launch-retrospective.md) | a released change needs looking at rather than moving past | a keep, revise or reconsider decision on the released change |
| [Release Notes](release-notes.md) | a shipped change has to be communicated to the people who will meet it | a user-facing note per release, organised by task |
