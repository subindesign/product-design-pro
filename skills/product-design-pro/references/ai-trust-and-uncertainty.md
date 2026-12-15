# AI Trust & Uncertainty UI

Phase: Prototype

Use this when a product surfaces AI-generated answers, summaries, recommendations or classifications whose accuracy is probabilistic rather than guaranteed: "how do we show AI confidence without confusing users", "users blindly trust wrong answers from our assistant", "how should streaming and citations look", "people abandon when the AI takes ten seconds", "how do we handle hallucinations in the UI", or any generative feature about to ship with only a chat bubble and a disclaimer footer.

Returns: an AI trust contract per output surface — latency and streaming states, provenance and citation display, uncertainty calibration, verification actions, graceful failure paths and the guardrail metric that flags over-reliance.

## Procedure

1. **Classify the consequence of a wrong AI output.** Map what happens if the model is subtly wrong — wasted seconds, wrong decision, financial loss, compliance breach or irreversible mutation. High-consequence outputs cannot rely on a passive disclaimer. → done when each AI surface carries a consequence tier and names the worst plausible silent error.
2. **Design the waiting and streaming states honestly.** Define what appears at `0–1 s`, `1–5 s` and `> 5 s` — progressive streaming, visible step status, cancel/stop control and timeout recovery. Never freeze the screen or pretend a multi-step search is instant. → done when every wait bracket has an explicit visible state, a cancel path and a timeout rule.
3. **Bind claims to checkable provenance.** Where outputs summarise, retrieve or synthesise external facts, show inline citations, source dates and direct jump-to-evidence previews rather than bare prose. Mark model inference distinctly from retrieved source quotes. → done when every factual claim slot specifies its citation pattern and what appears when no source supports a claim.
4. **Calibrate confidence in words and scope, not raw decimals.** Raw percentages ("87% confident") mislead non-specialists unless calibrated on live data; instead express scope, missing inputs, recency and concrete limits ("Based on 3 of 12 files; Q4 ledger not indexed"). → done when every uncertainty state tells the person what was covered, what was missed and how to verify.
5. **Make verification and editing cheaper than re-prompting.** Put direct inline correction, source inspection, regenerate-with-constraint and "use without AI" fallback beside the output. → done when a user who spots an error can correct or bypass the output in one step without losing their work.
6. **Specify graceful failure and abstention paths.** Define exact UI behaviour for refusal, empty retrieval, conflicting sources, rate limits and partial generation — preserving user input and showing the manual path forward. → done when every failure mode has verbatim copy, preserved user input and a non-AI fallback.
7. **Instrument over-reliance alongside acceptance.** Pair adoption or accept-rate with a verification guardrail (edit rate, citation inspection, downstream error rate, undo rate) so fluent wrong answers do not register as wins. → done when the spec names both the usefulness metric and the over-reliance guardrail with an escalation rule.

## Output

### Worked example · editorial simulation

**Invoice summary · high consequence.** An omitted charge could lead to incorrect approval. Display the source file and page beside each amount. Opening it reveals the underlying entry.

|State|Visible treatment|Recovery|
|---|---|---|
|0–1 second|Searching invoices, Stop available immediately|Cancel keeps the request|
|1–5 seconds|Show actual files checked, label streamed text incomplete|Stop retains partial text for inspection|
|Over 5 to 10 seconds|Continue progress and Stop, offer manual ledger|Switch without losing filters|
|After 10 seconds|End automatic wait and disclose coverage|Retry unread files or stay manual|
|8 of 10 readable|List excluded files and withhold the combined total|Review accessible pages individually|

For a missing source show “No matching entry found” and prevent unsupported approval. Keep partial results out of the final total. Review uninspected approvals alongside later reversals before increasing automation.

Acceptable when a developer can build streaming, provenance, abstention and manual fallback without inventing copy, and a reviewer can tell how the UI prevents blind trust.

## Rules

- Never display an AI guess with the same visual certainty as a verified system-of-record fact.
- A footer disclaimer ("AI can make mistakes") does not satisfy trust calibration; uncertainty belongs next to the claim it qualifies.
- Do not show raw model confidence scores unless calibrated empirically and explained in plain language.
- Every generative surface needs a cancel control while running and a manual fallback when it fails.
- Separate retrieved evidence from model synthesis visually and semantically (including in the accessibility tree).
- Measure downstream correctness and reversal alongside acceptance; a rising accept rate on wrong answers is harm.

## Failure modes

- **Fluent hallucination trap.** Confident prose with no source preview, so users approve wrong output. Fix: attach inline provenance and make source inspection one click or keystroke away.
- **Disclaimer theatre.** A tiny grey warning under a chat box used as an excuse to skip abstention and verification UI. Fix: design explicit partial-coverage and abstention states.
- **Uncancellable spinner.** Long generation locks the screen with no progress or stop button. Fix: specify staged latency feedback, a Stop action and preserved input.
- **Fake precision.** Displaying uncalibrated `94.2% confidence` badges that mislead users. Fix: state scope, sources checked and known omissions in plain words.
- **Dead-end refusal.** Model refuses or times out and clears the user's draft. Fix: preserve input and link straight to the manual workflow.

## Switch or chain

- **Switch to:** [Agent Autonomy & Human-in-the-Loop](agent-autonomy-and-approval.md) when the AI executes multi-step actions or mutations rather than presenting information; [AI-Generated Assets](ai-generated-assets.md) when generating prototype copy or visual assets.
- **Pairs with:** [Edge Case Mapping](edge-case-mapping.md), [UI Specifications](ui-specifications.md), [Interface Craft](interface.md), [Usability Testing](usability-testing.md).

## Source

[AIforPro method article](https://aiforpro.ai/ai-trust-and-uncertainty-prompts/) plus [Google PAIR People + AI Guidebook](https://pair.withgoogle.com/guidebook/) and [NN/g AI UX Paradigm](https://www.nngroup.com/articles/ai-paradigm/) — supply mental-model calibration for probabilistic systems, explainability and trust scoping, graceful failure and human-agency principles.
