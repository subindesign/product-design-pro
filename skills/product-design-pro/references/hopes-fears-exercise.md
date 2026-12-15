# Hopes & Fears Exercise

Phase: Ideate

Use this when a decision is stalled on something nobody has said out loud: "half the team thinks this will fail", "we keep relitigating scope", "everyone has a different idea of what success looks like", "the client is nervous about the compliance angle". Open it at the start of a concept or a sprint, and whenever a sensitive domain — health, money, personal data — makes the unspoken risk heavier than the written brief.

Returns: a register of hopes and fears in the first person, separated by who holds them (users, business stakeholders, delivery team), clustered into themes, with contradictions named and every material fear converted into a check with an owner role and the evidence that would settle it.

## Procedure

1. **Separate the groups.** Users, business stakeholders, delivery team. Keep three registers and label them; a stakeholder's fear about data reconciliation is not a user's fear about hidden fees, and pooling them hides the conflict. → done when each register names its group and its evidence base.

2. **Write in the first person, one line each, from what the material says.** "I hope this produces a prototype that answers onboarding"; "I fear onboarding is not the most important thing we could be working on". First person keeps the statement emotional and attached to a group rather than to a theory. → done when every line reads as something a person would say.

3. **Make room for the uncomfortable ones.** Exposure, blame, shame, data misuse, being replaced, being blamed for a delay. A register holding only noble hopes and safe fears is sanitised and predicts nothing. → done when at least one entry per group concerns loss, exposure or misuse, or the absence is stated and explained.

4. **Tag each line as stated or inferred.** If a hope is your reading of a brief or a persona rather than something a person said, mark it `unvalidated`. Team fear is a hypothesis about risk, not customer evidence. → done when no inferred line sits in a stated column.

5. **Cluster into themes and count.** Trust, time, competence, exposure, control. Record how many groups and how many entries each theme carries. → done when each theme names its members and its count.

6. **Name the contradictions.** Where one group's hope is another's fear, and where two fears imply incompatible mitigations, write the tension as a sentence giving both sides. Do not resolve it in this pass. → done when every cross-group contradiction is written out and left standing.

7. **Convert material fears into checks.** Each becomes an error case, a safeguard or a test question, with an owner role and the observation that would close it. Hopes hint at success criteria; fears hint at edge cases and error-proofing. → done when every material fear has a check, an owner role and a settling signal.

8. **Record the order and why.** When emotion is high and direction unclear, start with fears and let hopes follow; when direction is clearer and emotion lower, goals and anti-goals is the better instrument. → done when the output names the order used and the reason.

## Output

### Worked example · editorial simulation

**Decision · publish a shared availability calendar.** Record statements separately. An inferred line is a draft to confirm with its holder.

|Holder and basis|First-person entry|Theme|Follow-up|
|---|---|---|---|
|Volunteer P2, stated in I2|I hope I can find cover faster.|Speed|Observe a swap|
|Manager M1, stated at kickoff|I hope I can see every gap.|Visibility|Compare schedule with actual gaps|
|Volunteer P3, stated in I3|I fear everyone will see my appointments.|Privacy|Research lead checks who can see event titles on two accounts|
|Delivery team, inferred from outage log|I fear stale shifts will appear open.|Freshness|Engineering replays delayed updates and compares roster IDs|

Full manager visibility may conflict with volunteer privacy. Verify whether a busy interval without appointment details meets both needs. Confirm the inferred concern before treating it as a requirement.

Acceptable when every line is attributable to a group, the contradictions survive unflattened, and each material fear leaves with a check rather than with a feature.

## Rules

- Attribute to a role or group; never to a named individual, and never quote someone who spoke under an expectation of privacy.
- Mark inference as inference. Internal fear is not user evidence and cannot be cited as one.
- Keep registers separate until the contradiction step. Merging early turns a tension into an average.
- Do not move to solutions in the same pass; the fear needs to stay visible before it is mitigated.
- Every material fear ends in a check with an owner role and a settling signal.
- A register is not an analysis. Do not deliver the two columns alone.

## Failure modes

- **Sanitised register.** Only aspirations and administrivia, no exposure. Fix: prompt for loss, blame, misuse and replacement; if the group will not say it, record the silence as a finding.
- **Attribution leak.** "The engineering lead fears …". Fix: strip the name, attribute to the group, keep the sentence.
- **Fear as fact.** A team fear is written up as a validated user need. Fix: tag `unvalidated` and name the study that would test it.
- **Two columns and nothing else.** The register is delivered without the analysis. Fix: themes, contradictions and checks are the deliverable, not extras.
- **Premature mitigation.** The fear is answered before it is understood, and the real concern stays buried. Fix: finish the register and the clustering before any fix.

## Switch or chain

- **Switch to:** [Stakeholder Meeting Facilitation](stakeholder-meeting-facilitation.md) when a concrete scope or priority decision must be resolved; [Workshop Planning](workshop-planning.md) when designing a full multi-activity session.
- **Pairs with:** [Workshop Planning](workshop-planning.md), [Stakeholder Storytelling](stakeholder-storytelling.md), [Product Goal Setting](product-goal-setting.md).

## Source

[AIforPro method article](https://aiforpro.ai/hopes-fears-exercise-prompts/). Video note: [hopes and fears in a design sprint](https://www.youtube.com/watch?v=zjXxUginAEM) supplies the two-column grid, the silent write-then-read practice because the content is emotional, the comparison with goals and anti-goals, and the fears-first variant.
