# Empathy Mapping

Phase: Empathise

Use this when a team is arguing about what a user "must be feeling" without pointing at anything the person said or did: "what is going on in their head", "we keep disagreeing about what this person wants", "turn these interviews into something the team will actually look at", or a request to compress qualitative material for people who will not read the transcripts.

Returns: a single-actor evidence map across Says, Thinks, Does and Feels — every item sourced, every inference labelled — with needs, pains, contradictions and the questions the map cannot settle.

## Procedure

1. **Fix one actor and one task.** One user type pursuing one goal inside one situation; a map of "the user" produces statements nobody can act on. → done when the header names one actor, one task and the situation, and everything outside that scope is explicitly set aside.

2. **Assemble the evidence before the grid.** Interviews, direct observation, contextual inquiry, diary entries, support conversations — each item stamped with a source id and a date, and the evidence set listed above the quadrants. → done when every note in the set has a source and a date and the source count is stated.

3. **Hold Says to verbatim only.** If the person did not say it, it does not belong in Says; a paraphrase goes into Thinks and is labelled as inference. → done when every Says item is a quotation with a speaker id, and no quotation marks appear in any other quadrant.

4. **Put behaviour in Does, with the mechanism.** What was done, with what, where, and after which trigger — plus whether it was observed or merely reported. → done when every Does item names the action, the tool or channel, and its observation status.

5. **Reach Thinks and Feels only through evidence.** Each inferred thought or emotion carries the quotation, pause, retry or aside that supports it; an emotion with no cue is deleted rather than softened into something defensible. → done when no Thinks or Feels item stands without a linked source.

6. **Add Needs and Pains as compression, not as new claims.** A need earns its place by resolving several items at once; a pain earns its place by naming what those items share. → done when each need or pain cites at least two items and introduces no evidence that is not already on the map.

7. **Converge by clustering, and name the themes.** Read the whole set, group related items, and name each cluster in the actor's own terms. Where two items contradict each other, give the contradiction its own row and keep both. → done when every cluster is named and each contradiction has a row instead of having been quietly resolved.

8. **Convert to what a decision can use.** Name the pain with the most evidence behind it, phrase each opportunity as a question that presumes no feature, and list what the map cannot settle. → done when each takeaway names its supporting items and the fieldwork that would confirm it.

## Output

```md
**Actor:** … · **Task / situation:** … · **Evidence:** n sources (types, dates) · **Mapped:** YYYY-MM-DD
| Says (verbatim, id) | Thinks (inferred, from) | Does (observed / reported) | Feels (inferred, from) |
| "I want a company that values experience" — P3 | "My experience does not count here" — from P3 re-reading the "entry level" line | Re-reads the posting before applying — P3, reported | Doubt at submission — inferred from P3's pause and "I dread pressing send" |
**Needs / Pains** — each with the items it compresses.
**Contradictions** — said versus did, or two accounts of the same event.
**Open questions** — what the map cannot settle, and the method for each.
```

An empty quadrant stays empty and visible. Acceptable when every item is sourced or labelled as inference; reject any map whose Thinks column reads like a script the researcher wrote.

## Rules

- Says is verbatim only. Everything else is inference and is labelled as such.
- Every inference carries its evidence: no cue, no entry.
- One actor and one situation per map; build a second map rather than averaging two people.
- Contradictions stay on the map — smoothing them destroys the most useful finding.
- A map built without research is a hypothesis list: label it, and do not use it as a decision base.
- Date the map and its evidence set, or it cannot be refreshed when new material arrives.

## Failure modes

- **Invented interior monologue.** Thinks fills with plausible motivations nobody reported. Fix: delete unsupported items and mark the quadrant thin where the evidence is thin.
- **Says and Thinks conflated.** A tidy paraphrase is presented as a quotation and later quoted again as testimony. Fix: restore the original wording or move the item to inference.
- **The average user.** One map covers three segments and describes none of them. Fix: split by actor and keep the maps separate.
- **The grid as deliverable.** The quadrants are filled and the work stops there. Fix: cluster, name, and carry the best-evidenced pain into a question worth testing.
- **No data behind it.** Quadrants are filled from the team's opinions and then read as research. Fix: label it a hypothesis map and name the fieldwork that would replace it.

## Switch or chain

- **Switch to:** [Persona Development](persona-development.md) when synthesising recurring behavioural segments across many participants; [Affinity Mapping](affinity-mapping.md) when clustering raw notes before profiling one actor.
- **Pairs with:** [User Interview](user-interview.md), [Affinity Mapping](affinity-mapping.md), [Problem Statement](problem-statement.md).

## Source

[AIforPro method article](https://aiforpro.ai/empathy-mapping-prompts/) plus video notes: [what an empathy map is and how to build one](https://www.youtube.com/watch?v=9HwpR3Njq00) — supplies the four quadrant definitions, the rule that Says is verbatim, and the diverge-then-converge sequence that makes the map a shared artefact.
