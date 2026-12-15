# Product Design Pro

**Decide what to build, how it should work and how to test it.**

An [Agent Skills](https://agentskills.io/specification) package by [AIforPro](https://aiforpro.ai) for vibe coders, designers, software engineers and product teams.

Start with a product decision. Select a method, use real evidence and deliver the relevant design artefact. The library covers 90 methods across Empathise (11), Define (19), Ideate (16), Prototype (25), Test (13) and Implement (6), including AI-native and modern UX workflows. Each method includes a worked example with fictional data. Use its reasoning and replace all assumptions, quotes and figures with evidence from your own task.

## Install

Run `npx skills add subindesign/product-design-pro` or copy this entire `product-design-pro` folder into your agent’s skills directory. Check that the path ends in `product-design-pro/SKILL.md`, not `product-design-pro/product-design-pro/SKILL.md`. To try it without installation, ask a file-capable agent to read [SKILL.md](SKILL.md) and follow it for your task. The guides require no credentials, network access or design plug-ins.

## Try it

- **Review a design:** Supply a screenshot, the intended task and the platform. Expect prioritised issues with visible evidence, specific changes and checks the image cannot answer.
- **Analyse research:** Supply anonymised study notes. Expect traceable themes, contradictions and follow-up questions, not invented personas.
- **Prepare handoff:** Supply a flow and known service constraints. Expect an interaction contract covering success, errors, interrupted work and verification.

## How the agent chooses a method

Ask in your own language. When the decision is clear, the agent opens the matching card directly. When several methods could fit, it compares the evidence and requested output in the [Markdown index](references/index.md). Each card’s **Switch or chain** section explains when to change methods or pass work to another card.

For example, to find out how people group topics, use [Card Sorting](references/card-sorting.md). To check whether they can find a policy in an existing menu, use [Tree Testing](references/tree-testing.md). Both choices work without Python.

For an example of a decision under uncertainty, see the [booking timeout specification](references/ui-specifications.md#output). It shows how to preserve a reservation draft and check whether the first request succeeded before allowing another submission.

See [worked cases](references/cases.md), [interface craft](references/interface.md) and [the decision sheet](assets/decision.md).

## Optional offline tools

Run from this folder with Python 3.9 or later. Standard library only.

```sh
python3 scripts/find.py "checkout drop off"
python3 scripts/find.py "accessibility keyboard focus" --limit 2
python3 scripts/contrast.py "#17202B" "#FFFFFF"
python3 scripts/contrast.py --tokens path/to/tokens.json
python3 scripts/a11y_check.py path/to/screen.html --strict
python3 scripts/sample_size.py ab --baseline 0.12 --mde 0.02
python3 scripts/sample_size.py eval --c1 120 --n1 1000 --c2 150 --n2 1000
python3 scripts/sus.py < anonymous-responses.csv
python3 scripts/sus.py --details < anonymous-responses.csv
python3 -B scripts/check_cards.py          # guide schema and completion criteria
python3 -B scripts/build_index.py --check  # router is generated from the guides
python3 -B -m unittest discover -s tests -v
```

If the index still leaves a choice unclear, `find.py` can suggest candidates from short English terms (UK or US spelling). The agent can translate just the search terms and keep the answer in your language. If no match fits, use the card criteria in Markdown.

`contrast.py` checks WCAG 2.2 text (`4.5:1` / `7:1`) and non-text UI border/focus (`3:1`) ratios and suggests nearest passing hex shades. `a11y_check.py` statically checks HTML and JSX files for common accessibility and DOM-hygiene bugs (missing `button type`, invalid block elements inside `<label>`/`<button>`/`<a>`, missing `img alt`, heading skips, unlabelled form inputs, `role="status"` inside `aria-live="assertive"`, positive `tabindex`, and clickable non-interactive `div`/`span` without keyboard semantics). `sample_size.py` computes A/B test sample sizes, two-proportion z-tests with 95% confidence intervals (flagging `n < 100` as directional), and survey sizing. The SUS calculator accepts no header or identifiers: exactly ten comma-separated integers from 1 to 5 per line, in standard item order, and prints `n`, `mean`, `sd`, `min`, `max`, and 95% confidence interval (`--details` adds per-participant scores and per-item means). It rejects malformed rows rather than reporting a partial score.

With the optional upstream [skills-ref](https://github.com/agentskills/agentskills/tree/main/skills-ref) installed, run `skills-ref validate ./product-design-pro` from the parent directory.

## Editorial scope

The cards adapt the [AIforPro UX library](https://aiforpro.ai/ai-prompts-for-ux-designer/) by [Subin Park](https://aiforpro.ai/about/). The guides on AI trust, agent autonomy, Jobs-to-be-Done and tree testing also draw on Google PAIR and Nielsen Norman Group. Each guide links to its sources and explains when to switch methods.

The procedure gives a completion check for each step. The **Output** section shows an editorial simulation. Its example values illustrate decisions within that scenario. Use the rules and failure modes to check your own result.

The guides are independently written adaptations, not article mirrors. The original GPT-4 prompt templates, member content, embedded video transcripts and third-party images are not redistributed. Videos are cited by link only, and where a talk added method substance the guide states in its own words what it took from it. No content is uploaded by the bundled tools.

To update a row in the Markdown index, edit the guide’s `Phase:`, `Use this when` and `Returns:` lines. Then run `scripts/build_index.py` to regenerate the index and `scripts/check_cards.py` to enforce the schema. Review the source, and keep every procedure step ending on a checkable completion criterion. A changed catalogue size requires a deliberate update to the coverage test and documentation.
