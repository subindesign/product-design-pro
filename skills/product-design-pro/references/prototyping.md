# Prototyping

Phase: Prototype

Use this when the ask is to learn something before committing to a build: "prototype this flow", "do we need hi-fi for this", "can we test the idea before we build it", "the team keeps arguing about how the interaction should work", "make it clickable for Thursday's review". It also fits the case where a prototype already exists but nobody can say which assumption it was built to test.

Returns: a prototype plan plus the built slice — the assumption under test, the fidelity the evidence requires, a per-screen record of what is real and what is simulated, and the annotated behaviour a tester can follow without you.

## Procedure

1. **Name the assumption and the observation that would break it.** One belief in one sentence, the behaviour that would refute it, and the decision it unblocks. → done when the plan states assumption, refuting observation and decision, and the decision is one the team could make this week.
2. **Choose the cheapest fidelity that can carry that observation.** A paper sketch answers a question about direction; low fidelity answers "which idea"; mid fidelity exists to communicate a design to stakeholders; higher fidelity is needed when the question depends on realistic content, visual treatment, interaction timing or input behaviour. → done when the fidelity is named with its reason and with what it deliberately cannot answer.
3. **Cut the path to the task and one failure branch.** The shortest realistic route to the outcome, one way it goes wrong, and nothing included only to make the demo look finished. → done when the flow covers the task and at least one error or abandonment branch, and the cut material is listed as out of scope.
4. **Declare what is simulated.** Static screens, canned data, scripted transitions, invented latency. Mark each screen `real`, `scripted` or `faked`. → done when every screen carries a status and the list travels with the prototype.
5. **Build in named parts.** Name frames and layers for the screen and element they hold instead of leaving defaults, make repeated elements components so one edit reaches every instance, and keep a checklist of the features the test depends on. → done when another person can find any screen by name and every connection the test needs is ticked off.
6. **Annotate behaviour, not appearance.** For each screen: the trigger, the visible response, the timing, the failure and the way back. → done when a reader can describe what happens on tap, on error, on back and on interruption without opening the file.
7. **Check feasibility before promising behaviour.** Walk the mechanism with engineering — what the flow implies about saving, permissions, latency or state — and record what cannot be built as drawn. → done when every implied mechanism is confirmed or logged as an open constraint with an owner.
8. **Run the smallest test that could disconfirm, then decide.** Give people the task, not the tour, and record hesitation, questions and workarounds in their words. → done when the result is written against the assumption from step 1 and the next move is one of iterate, raise fidelity, or drop the direction.

## Output

### Worked example · editorial simulation

**Assumption.** Visible pending feedback will discourage repeated activation during a two-second search. Decide whether to add progress messaging. Use a timed HTML slice because paper cannot capture rapid input.

Save this example as an HTML file and open it locally. The button and counter are real. Latency and the result are simulated. No request leaves the page.

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><title>Directory search</title>
<button id="search">Find a branch</button>
<p role="status" id="result">Ready</p><output id="count"></output>
<script>
const button = document.querySelector('#search')
const statusLine = document.querySelector('#result')
let attempts = 0, pending = false
button.onclick = () => {
  document.querySelector('#count').textContent = ++attempts + ' attempts'
  if (pending) return
  pending = true
  statusLine.textContent = 'Looking for branches'
  setTimeout(() => {
    statusLine.textContent = 'Central branch'
    pending = false
  }, 2000)
}
</script></html>
```

Ask someone to find a branch once. Record repeated presses before the result. Reload to reset. Compare with the same delay without progress text before attributing an effect. Errors, network interruption and participant behaviour remain untested.

Acceptable when someone who did not build it can run the test from the document alone, and no screen is claimed as real when it is scripted.

## Rules

- Fidelity is an argument, not a default: state the evidence needed and let that set the level.
- Every simulated element is declared where the reader will meet it, not in a footnote.
- The prototype is a claim about behaviour, so behaviour is written down per screen.
- Nothing in a prototype is evidence about performance, security, accessibility conformance or data integrity; say so rather than implying it.
- Feasibility is settled while the prototype is cheap, with the mechanism rather than the mock-up.
- Stop prototyping when the named assumption is answered; more polish does not add evidence.

## Failure modes

- **Too much fidelity too early.** A polished artefact creates attachment and invites critique of pixels. Fix: start at the lowest level that can carry the question and raise it when the question depends on content, visual treatment, timing or functional input behaviour.
- **Undocumented behaviour.** Screens link but nothing says what happens after the tap. Fix: annotate trigger, response and failure per screen before any walkthrough.
- **Demo as proof of build.** The prototype implies an instant save the backend cannot deliver. Fix: walk the mechanism with engineering and list the behaviour that cannot ship.
- **Prototype as the test.** The session becomes a guided tour of the presenter's clicks. Fix: hand over the task and stay quiet while it runs.
- **Orphan screens.** Links are missing at the moment of the session. Fix: keep the features-under-test checklist and tick each connection before the first run.

## Switch or chain

- **Switch to:** [Wireframing](wireframing.md) when only structure and hierarchy are in question; [UI Specifications](ui-specifications.md) when the design is decided and needs a build contract.
- **Pairs with:** [Wireframing](wireframing.md), [Usability Testing](usability-testing.md), [UI Specifications](ui-specifications.md), [Interface Craft](interface.md).

## Source

[AIforPro method article](https://aiforpro.ai/prototyping-prompts/) plus video notes: [prototypes, wireframes and fidelity](https://www.youtube.com/watch?v=miVcrftnhzM) — supplies the point that every wireframe is a low-fidelity prototype and the fidelity-to-purpose ladder; [prototyping workflow](https://www.youtube.com/watch?v=ouqNCmUlnWg) — supplies layer naming, components for repeated elements, and the checklist of connections the test depends on.
