# Dot Voting

Phase: Ideate

Use this when a large set has to become a shortlist: "cut these 40 ideas down to five", "what should we do first", "rank these findings before we pick a direction", "the loudest person in the room keeps deciding". It suits a shortlist that has to come from a group's stated preference rather than one more round of discussion, and any decision where influence between participants is the risk rather than missing information.

Returns: a ranked shortlist with vote weight, spread of support, the criterion voted on, a tie-break record, and the minority and dependency notes the tally would otherwise erase.

## Procedure

1. **Normalise the option set first.** Merge items that name the same change, keep the merged wording and carry the original IDs as aliases; a duplicate splits one preference across two rows and understates its support. → done when no two options describe the same change and every row traces to its source items.
2. **Fix one criterion, as a question.** "Best idea overall", "highest impact" and "most feasible" produce different winners, so write the single question above the tally and run any second criterion as a separate vote rather than blending them. → done when the ballot carries one criterion sentence and every option is judged against it alone.
3. **Set an equal budget and declare its value.** Every voter gets the same number of tokens. Tokens may carry different values — one token as one vote, one token as two — but the exchange rate is fixed before voting and identical for everybody. → done when the record states tokens per voter, their values and the total weight available.
4. **Collect votes without visible influence.** Ballots are cast silently and simultaneously, with no advocacy during voting, spoken or gestural. Where a senior stakeholder is among the voters, order their ballot last; where voting in front of others would suppress a view, collect anonymously. → done when the record states the collection method and nothing reveals running totals before the last ballot.
5. **Tally weight and spread, not just rank.** Ten points from two voters is not the same finding as ten points from eight, and only the second survives a change of mind. → done when every option carries both total weight and a count of distinct voters.
6. **Break ties with a bounded re-vote.** Re-vote only on the top two to four options from the first round; reopening the full list restarts the same conversation. → done when every tie is either resolved in a recorded second round on that subset or recorded as unresolved with its consequence.
7. **Attach evidence to every shortlisted option.** Votes measure group preference, not user demand. Mark each item `usability finding`, `support evidence`, `analytics` or `none`, and leave `none` visible instead of borrowing a justification. → done when each shortlisted row has an evidence field with a reference or an explicit `none`.
8. **Publish the decision rule and the minority record.** State how the shortlist was cut (top N by weight, ties re-voted), and log low-vote options that a quiet participant raised or that carry a dependency. → done when the record names the rule applied and every minority or dependency note has its option ID and what would keep it alive.

## Output

```md
**Question voted on:** Which onboarding pain point do we fix first? · **Voters:** 9
**Budget:** 3 tokens each (value 1) + 1 token (value 2) · **Collected:** 2026-02-12, silent, simultaneous

| Rank | Option (ID) | Weight | Voters | Evidence | Status |
|---|---|---|---|---|---|
| 1 | Guest checkout (O-4) | 14 | 7 | usability test, 3 of 8 abandoned at account creation | shortlisted |

**Tie-break:** round 2 on O-4 and O-7 (top two of four) — 9 to 8.
**Minority notes:** O-11, 1 vote, accessibility blocker — keep on the fix list regardless of rank.
**Not settled by this vote:** whether guest checkout is buildable this quarter; feasibility check outstanding.
```

Acceptable when a reader can re-derive the ranking from the table, see who disagreed, and tell which parts of the decision the vote did not touch.

## Rules

- One criterion per ballot. A blended criterion produces a ranking nobody can defend later.
- Equal budgets and fixed token values, declared before collection. Unequal influence is not a vote.
- Keep the ballots independent: no advocacy, no running totals, seniority voted last or anonymously.
- Votes are preference, never demand. A shortlist without an evidence column is a popularity list.
- Low-vote items raised by a quiet participant stay in the record. The tally is what loses them.
- Never invent ballots, voter counts or weights. Without collected votes, deliver the ballot design and stop.

## Failure modes

- **Voting before shared meaning.** Options are ranked while half the room reads them differently. Fix: read back and merge each option's meaning before the ballot opens.
- **Feasibility halo.** Easy-looking items rise because effort was implicit in the criterion. Fix: separate the feasibility vote from the value vote.
- **Volume of voice.** The most talkative or most senior participant sets the outcome. Fix: silent collection, sequenced or anonymous ballots.
- **Tally as verdict.** The top row is reported as the user priority. Fix: attach the evidence field and name what the vote did not decide.
- **Fabricated result.** A plausible ranking produced without ballots. Fix: stop and ask for the votes or the raw notes.

## Switch or chain

- **Switch to:** [Impact Effort Matrix](impact-effort-matrix.md) when options need evidence-backed value and effort scoring rather than quick convergence; [ROI Estimation](roi-estimation.md) when leadership needs financial or metric arithmetic.
- **Pairs with:** [Brainstorming](brainstorming.md), [Crazy 8s](crazy-8s.md), [Impact Effort Matrix](impact-effort-matrix.md).

## Source

[AIforPro method article](https://aiforpro.ai/dot-voting-prompts/) plus video notes: [dot voting mechanics](https://www.youtube.com/watch?v=5-3q4z7ReSQ) — it supplies silent simultaneous voting, the HIPPO countermeasure of voting last, weighted tokens as voting currency, and the bounded re-vote on the top two to four.
