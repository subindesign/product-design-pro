# Contributing

Thanks for looking. This collection has one rule that matters more than the rest: a guide
is an instruction an agent follows, not a summary of an article.

## Before you write

- **Every guide needs a source.** A method without a published article or talk behind it is
  an opinion, and we cannot check it later. Say where it comes from.
- **Pick the phase from the source, not the grouping you like.** The `Phase:` line follows
  what the article declares; where an article names two phases, the first one wins.
- **Read a neighbour first.** Any guide in `skills/product-design-pro/references/` shows the shape;
  [competitor-feature-analysis.md](skills/product-design-pro/references/competitor-feature-analysis.md)
  is the reference example.

## The shape

```md
# Title

Phase: <Empathise | Define | Ideate | Prototype | Test | Implement>

Use this when <the request shapes and decisions that should open this guide>

Returns: <the artefact, concretely>

## Procedure
1. **Step name.** Imperative instruction. → done when <a checkable criterion>

## Output

### Worked example · editorial simulation

<show a populated result with a decision, supporting evidence and a next check>

<explain how to assess the result>

## Rules
- <invariants that bind the work>

## Failure modes
- **Name.** The wrong behaviour. Fix: the corrective action.

## Switch or chain
<when to use a different method, or which guide takes this output>

## Source
[Published source article or talk](<url>) — note what method substance each source supplies
```

5–9 procedure steps, roughly 700–1,050 words (minimum 320 enforced by `check_cards.py`), at least one published `https://` source link, no prompt bodies.

## What not to add

- **Prompt templates or `C.S.I.R.` scaffolding.** The pack is not a prompt library, and the
  site's member material is not ours to redistribute.
- **Human session logistics.** Durations, difficulty stars, "assign each team member",
  "print the sheets". Translate the intent into what one agent does instead.
- **Marketing framing.** Benefits sections and "why it matters" paragraphs. The trigger and
  the artefact are the argument.
- **Unsupported numerical claims.** Label simulated data in the worked example. Keep it separate from sourced facts and avoid treating illustrative thresholds as standards. Recompute counts, denominators and rates before submission. Add a regression test in `tests/test_examples.py` for calculations that can change a decision.

## Check it

```sh
cd skills/product-design-pro
python3 -B scripts/check_cards.py <slug>       # schema, completion criteria, forbidden material
python3 -B scripts/build_index.py               # regenerate the router from the guides
python3 -B -m unittest discover -s tests -v    # includes index sync
```

If your pull request adds or removes a guide, update the expected guide count in
`tests/test_package.py` as well. Maintainers regenerate the root `README.md` catalogue on
release.

## Sending it

Open an issue describing the decision the guide helps with, or a pull request with the guide
and its tests. If a method is missing entirely, say which decision it would change before
writing the card — that is the part worth arguing about.
