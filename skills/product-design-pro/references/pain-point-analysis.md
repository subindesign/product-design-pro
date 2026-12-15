# Pain Point Analysis

Phase: Define

Use this when the complaints are numerous and undifferentiated: "our feedback is all over the place", "prioritise these support themes", "why do people abandon at checkout", "we have 200 survey answers to 'what nearly stopped you'", "the NPS comments keep saying the same things", "which of these actually hurts users". The tell is volume being used as priority — the loudest channel, or the most-tagged ticket, treated as the biggest burden.

Returns: pain points mapped to journey steps, each with a level, a type, a verbatim quote and source, the cost it imposes on the user, an impact and confidence score, and a rank — with the top cluster converted into problem statements and how-might-we questions.

## Procedure

1. **Draw the journey before collecting the pain.** Name each step from the person's entry point to their goal, and what completing that step looks like. Pain detached from a step cannot be prioritised or fixed. → done when every step has a name and a completion condition, and the journey has a stated start and end.
2. **Gather from several channels and tag every pain to its source.** Usability notes, interview transcripts, support tickets, survey open text, NPS comments, session recordings; each with a source ID and a date. Ticket volume alone overweights people who can reach support, so the other channels are not optional. → done when every pain carries a source ID and a date, and the channel mix is stated.
3. **Assign the level: interaction, journey or relationship.** Interaction pain is a moment of friction inside one step — being passed between support agents until someone can help. Journey pain spans steps — an order placed with no delivery and no word about the wait. Relationship pain accumulates over the whole tenure — paying for a service that still shows ads. The level tells you which method would have found it, and how deep the fix has to go. → done when each pain has one level and the level changes the proposed response.
4. **Type it: confusion, delay, error, or expectation gap.** One type per pain. A pain typed as "usability" tells you nothing; typed as an expectation gap, it points at what was promised. → done when every pain has one type and no type merely restates its quote.
5. **Keep the verbatim, including the emotion.** Direct quotes carry the load that a paraphrase loses: "I don't know which ABN to use for multiple entities" is evidence, "users found the form confusing" is a summary. → done when every pain carries a quote and a step, and any paraphrase is marked as one.
6. **Price the cost to the person.** Every pain costs time, extra steps, repeated effort or money. Record which cost and the observation behind its size — minutes added, fields re-entered, calls made. → done when each pain names its cost type and the evidence for the magnitude.
7. **Score impact and confidence as separate axes.** Triage credible irreversible harm first. Within each harm level, compare business impact and strength of evidence. High impact with thin evidence is a research task; low impact with strong evidence is a candidate for the backlog, not the headline. → done when every pain carries both scores and the ranking method is written once at the top.
8. **Rank before ideating, then convert only the top cluster.** Resist turning the session into a fix-it list. When the ranking holds, write problem statements and how-might-we questions for the highest burdens, each naming the pain it came from. → done when the ranked register exists in full before any solution question, and every question traces to a pain ID.

## Output

### Worked example · editorial simulation

**Tax filing · observed sessions S1–S6.** Rank irreversible harm first, then business impact and confidence (high with a verified trace, low with report alone).

|Step, level and type|Source and user cost|Impact / confidence|Rank|
|---|---|---|---|
|Confirm, interaction, control|S2 “I sent the wrong year.” One locked return, filing log F2|High / high|1|
|Prepare, journey, effort|S4 “I typed that twice.” Three of six re-entered details, S3–S5|Medium / high|2|

Filers need to catch a year mismatch before locking because correcting it requires a formal amendment. How might we make the filing year unambiguous at commitment? Test detection with a deliberately mismatched draft. Investigate unverified high-severity reports before postponing them.

Acceptable means: every row could be defended in a review by pointing at its source, the level and type columns change what gets built, and the rare severe pain survives next to the frequent mild one.

## Rules

- Quote people directly and attribute the quote; a pain without a source does not enter the register.
- Do not merge different causes into one pain to make the list shorter. Split until each row has one cause.
- Frequency is not severity. A rare, severe, irreversible failure outranks a common irritation.
- Ticket counts are biased towards people who contact support; keep other channels visible in the mix.
- No solutions in the register. Problems are ranked first, and only then converted into questions.
- The relationship level needs evidence over time — benchmarking, satisfaction, retention — not a single session.

## Failure modes

- **Over-generalising.** One row called "confusing onboarding" absorbing six different causes. Fix: split by cause and give each its own quote and step.
- **Paraphrased calm.** Every quote rewritten into neutral language, so the register reads like a report and loses the evidence of frustration. Fix: keep the verbatim and put your summary beside it, not in place of it.
- **Premature fixing.** The analysis turns into a solution brainstorm at row three, and the ranking never happens. Fix: finish the register and the scores before any how-might-we is written.
- **Interaction-only.** Everything logged at the moment of friction, so the journey and relationship causes stay invisible. Fix: check each pain against the three levels before assigning one.
- **No price on the pain.** Rows that describe frustration but not what it costs, leaving nothing to prioritise on. Fix: require a cost type and its evidence before a row is scored.

## Switch or chain

- **Switch to:** [Affinity Mapping](affinity-mapping.md) when synthesising broad open-ended research beyond complaints; [Prioritised Fixes (UX Debt)](prioritised-fixes.md) when ranking concrete UI bugs and usability issues for engineering.
- **Pairs with:** [Customer Journey Mapping](customer-journey-mapping.md), [Problem Statement](problem-statement.md), [5 Whys](5-whys.md), [Feedback Synthesis](feedback-synthesis.md).

## Source

[AIforPro method article](https://aiforpro.ai/pain-point-analysis-prompts/) plus video notes: [three levels of pain points](https://www.youtube.com/watch?v=_A_DLps6zkE) — supplies the interaction, journey and relationship levels with their matching research methods, the cost-to-user framing (time, extra steps, money), and the reason not every pain is worth solving.
