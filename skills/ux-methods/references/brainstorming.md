# Brainstorming

Phase: Ideate

Use this when the request wants volume before choice: "brainstorm this", "give me a pile of ideas", "what could we do about X", "we need options before we pick one", "nobody can agree on a direction yet". It fits the front of an ideation phase, a stuck discussion, and any ask where naming one answer too early would narrow the space.

Returns: a ranked shortlist of around ten candidate ideas drawn from a much larger independent generation pass, with the pool size, the vote tally and the reason each survivor advanced — a candidate set, not a decision.

## Procedure

1. **Fix the challenge as one question.** Put the problem on the record before generating: who, what behaviour, what outcome, and what is explicitly out of scope. → done when the question is one sentence and the scope list is closed.
2. **Generate alone, one idea per entry.** Work through several lenses and write at every step; keep duplicates and near-duplicates, because independent repetition is a signal about the space. → done when the raw pool is at least five times the target shortlist.
3. **Self-shortlist each pass before merging.** From each pass, keep the strongest ten by your own judgement and discard the rest, recording how many were discarded. → done when each pass has contributed a fixed number and the discarded count is visible.
4. **Pool anonymously.** Merge the survivors, strip authorship, and keep identical entries separate until ranking. The pool's size is the evidence of breadth. → done when no entry carries a name and the pool count is stated.
5. **Vote on interest, not viability.** Score each entry on how interesting a solution it is to the challenge, allowing several votes on one entry and votes on an entry you generated. Write the criterion above the table. → done when every entry has a tally and a reader can see the criterion that produced it.
6. **Rank and cut to the shortlist.** Order by tally, keep the top slice that fits the next stage, and record where the cut fell. → done when the shortlist size is stated and the first excluded entry is named with its tally.
7. **Restate each survivor as a testable candidate.** One line each: mechanism, who it serves, what would have to be true. Merge only exact duplicates and note the merge. → done when each survivor can be evaluated without rereading the pool.
8. **Hand off to evaluation explicitly.** State that the shortlist is a candidate set, name the next pass — impact and effort, feasibility, or a test — and the evidence that pass will need. → done when the output closes with the next method and the open question it must answer.

## Output

```md
**Challenge:** How might we … · **Out of scope:** …
**Pool:** `<n>` entries from `<n>` passes · **Shortlist:** `<n>` · **Criterion:** most interesting solution, not most likely to work

| Rank | Votes | Idea | Mechanism | Who it serves | What must be true |
|---|---|---|---|---|---|
| 1 | `<n>` | Ask at the point of error | The message offers the fix, not a link to help | First-time submitters | The fix can be applied without leaving the form |

**Cut line:** rank `<n>` kept; rank `<n+1>` (…) excluded — reconsider if …
**Next pass:** impact–effort scoring against …; needs effort estimates from …
```

Acceptable when the pool and cut are both visible, the top ten contain more than one mechanism, and the tally is presented as interest rather than as a decision. A list of ten variants of one idea is a shortlist of one.

## Rules

- Generate without judging; the first pass contains no "yes, but" and no feasibility test.
- Record volume: pool size and discard count make breadth auditable rather than asserted.
- Anonymity protects the idea from the author's seniority; strip names before pooling.
- The vote measures interest, not viability, and is never presented as the decision.
- Duplicates are data; keep them until ranking, then merge only exact repeats.
- Every shortlist entry leaves with the condition that would make it true.

## Failure modes

- **Open discussion instead of generation.** Ideas build on the first speaker's frame and half the space disappears. Fix: independent passes first, merge afterwards.
- **Quiet filtering.** Ideas are dropped for being impractical during generation. Fix: defer every objection to the evaluation pass and record it there.
- **Vote as verdict.** The top-voted idea is announced as the plan. Fix: label the shortlist as candidates and name the next evaluation.
- **No priority.** Fifty ideas and no order. Fix: force a ranking with a visible cut line.
- **Same idea twice.** Ten entries are one mechanism renamed. Fix: cluster by mechanism before ranking and state how many distinct mechanisms survived.

## Switch or chain

- **Switch to:** [Big Ideas](big-ideas.md) when every option stays stuck in incremental tweaks; [Ideation Workshops](ideation-workshops.md) when running a structured multi-activity session toward a shortlist.
- **Pairs with:** [How Might We](how-might-we.md), [Dot Voting](dot-voting.md), [Impact Effort Matrix](impact-effort-matrix.md), [Sketching Concepts](sketching-concepts.md).

## Source

[AIForPro method article](https://aiforpro.ai/brainstorming-prompts/) and the embedded AJ&Smart talk, [10 for 10](https://www.youtube.com/watch?v=OJ2guxkhvKU) — it supplies silent individual generation, self-selection to ten, anonymous pooling, interest voting with stacked votes, and reordering into a prioritised ten, plus the failure it fixes: open conversation where recall fades and nothing is prioritised.
