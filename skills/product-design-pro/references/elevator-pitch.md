# Elevator Pitch

Phase: Prototype

Use this when a direction needs a decision from someone with less context and less time: "pitch this to the exec", "how do I explain this in a minute", "sell the redesign to the steering group", "give me the version for the funding conversation", "they keep asking why we are doing this at all". It also fits the case where the work is well understood by the team and has never been argued in the language of the person who approves it.

Returns: a spoken pitch of under a minute — audience, observed problem, mechanism, outcome and a specific ask — with every claim tagged as evidence or prediction, and a note on what a listener repeated back.

## Procedure

1. **Fix the decision the pitch has to move.** What the listener will do after hearing it — fund, approve, prioritise, unblock — and what they currently believe instead. → done when the pitch opens from one named decision, one named decision-maker and the decision date if known. Flag missing commitments inside the pitch.
2. **Write in the listener's frame, not the discipline's.** Take the measure they are judged on — cost, risk, time, complaints, retention — and their vocabulary. Drop the method names and acronyms. → done when no UX term survives that the listener would not use themselves, and the benefit is expressed in their measure.
3. **State the problem in one sentence with its evidence.** Who it happens to, what it costs them, and where that was observed. → done when the problem sentence cites an observation, a source and a date, with no adjective doing the work of evidence.
4. **Name the mechanism and one proof.** What changes for the person and how; then the smallest piece of evidence that the change is real — a test, a quote, a prototype result. → done when a listener could describe what the design does without seeing it, and there is at least one proof item or an explicit statement that there is none yet.
5. **Separate evidence from prediction, in the sentence.** Anything observed stays observed; anything expected is marked as expected and paired with the test that would settle it. → done when every claim in the pitch is tagged `observed` or `expected`, and no expected claim borrows the authority of an observed one.
6. **Land the ask and its cost.** What you want, by when, and what it displaces or risks. → done when the spoken close asks for a decision and states the cost and timing. If either is unknown, say so aloud and request scoping before approval of delivery.
7. **Compress, then test recall.** Cut to under a minute, read it aloud, and try it on someone outside the work; ask them to repeat the problem, the mechanism and the ask. → done when a listener restates all three without notes and the drift between their version and yours is written down, or recall is marked pending with a test plan.

## Output

### Worked example · editorial simulation

**Audience · service director.** Decide whether to fund a trial of saved progress. Planning estimate from Engineering E3, 5 June.

> Three applicants in our last six sessions had to leave halfway through. When they came back, all three started again. We can offer a private draft that opens at the last completed step. We expect fewer restarts, but we need to check that a different account cannot open the draft. Will you approve two engineer-days by Friday for a trial with interrupted applications?

Session notes S1, S3 and S4 support the restarts. Reduced repetition is a prediction. The trial needs an account-isolation check and a comparison of repeated steps. Listener recall and spoken duration remain untested. Ask a listener to repeat the problem, mechanism and decision.

Acceptable when the pitch can be said in a lift, every claim traces to evidence or a testable prediction, and the last line is a decision rather than a description.

## Rules

- One audience, one decision, one pitch; a second audience needs its own version rather than a longer one.
- Evidence and prediction are labelled where they appear, never blended into a confident sentence.
- Plain words beat method words: if the listener would not say it, do not say it to them.
- No number without a source and a date; an estimate says it is an estimate and gives its basis.
- Mention cost and timing inside the spoken request. If both are unknown, try “Cost and timing are still open. Will you authorise an estimate before we commit?”
- Cut any sentence that does not change the decision, including the ones that show how much work went in.

## Failure modes

- **Feature tour.** The pitch lists what the design does instead of what changes for the person. Fix: rewrite each line as before and after for one named user.
- **Borrowed authority.** A number with no source, or a pilot result presented as a forecast. Fix: source and date it, tag it `expected`, or remove it.
- **Jargon as shorthand.** "A heuristic pass and a design-system alignment" tells the listener nothing. Fix: say the observable thing that will be different.
- **No ask.** The pitch ends on a summary and the meeting ends without a decision. Fix: close on the decision, the trade-off and any unresolved commitments.
- **Too long to repeat.** Three ideas and no recall. Fix: one problem, one mechanism, one proof — then test whether someone can say it back.

## Switch or chain

- **Switch to:** [Design Rationale](design-rationale.md) when recording full evidence, constraints and trade-offs for an engineering or design review; [Presenting Design Alternatives](presenting-design-alternatives.md) when comparing multiple viable directions.
- **Pairs with:** [Problem Statement](problem-statement.md), [Value Proposition Canvas](value-proposition-canvas.md), [Stakeholder Storytelling](stakeholder-storytelling.md).

## Source

[AIforPro method article](https://aiforpro.ai/elevator-pitch-prompts/) plus video notes: [explaining design work in plain language](https://www.youtube.com/watch?v=RW6c6cnHFhQ) — supplies the plain-language standard, dropping the acronym, and reframing the same work in whatever measure the listener already cares about.
