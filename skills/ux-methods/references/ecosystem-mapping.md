# Ecosystem Mapping (Experience Mapping)

Phase: Empathise

Use this when several organisations, channels or internal teams shape one experience and no single team can see the whole of it: "who else is involved in this", "why does this take four parties", "map the service landscape", "where does responsibility change hands", or a request that mixes up journey, experience and ecosystem mapping and needs one of them chosen.

Returns: a relationship map of one experience — actors by proximity, every exchange labelled with what moves and how, the boundaries where authority changes, the frictions that sit on them, and the structural findings with the evidence behind each.

## Procedure

1. **Resolve which map is being asked for.** Three forms get confused: the *ecosystem map* (actors around the person, no time axis), the *experience map* (chronological, wider than any one product), the *process map* (a zoomed view of how one part of the work is done). The article treats ecosystem and experience mapping as one thing; the NN/g talk separates them. Pick the form the decision needs. → done when the chosen form and its reason sit in one line at the top and the others are named as out of scope.

2. **Fix the boundary before the actors.** One experience, one lifecycle phase or one service moment; "the whole service" is a boundary that produces a wall of circles nobody can read. → done when the map states what is inside and what is deliberately outside.

3. **Place the person and their job at the centre, with a source.** The centre is one actor pursuing one job, not a market segment. → done when the centre holds a single actor, a single job and the evidence it rests on.

4. **Enumerate actors in rings by proximity, internal ones included.** The person's own circle first, then the organisation's touchpoints — support, operations, billing, field staff — then external forces: partners, vendors, platforms, regulators. → done when every actor carries a type and a one-line role, and at least one internal actor is present.

5. **Draw the exchanges as directed edges with a payload.** What moves between two actors — information, money, decision, permission, physical item — and by what means: portal, phone, email, spreadsheet, in person. → done when every edge has a direction, a payload and a means, and no arrow is left unlabelled.

6. **Mark where authority changes, and what the person can no longer see.** Handovers are where experience quality is lost: a referral sent, a receipt unconfirmed, a queue entered. Note the frictions on those edges — duplicated entry, wait with no status, invisible handoff, no receipt. → done when each friction names its edge, its type and what the person is left unable to check.

7. **Mark evidence against assumption on every node and edge, and keep the person's own words.** Verified with whom, on what date; and where the person's term for a step differs from the organisation's, record both — a participant who calls a step "logging" while the team calls it "reviewing" has just corrected the interface copy. → done when unverified edges are marked and listed, and vocabulary differences are captured.

8. **Read the map back into findings, then keep it alive.** Structural findings come from the shape: duplicated work, single points of failure, unowned handoffs, information that exists in one place only. Give the map a version date, a review trigger and a link to the blueprint, and ask participants whether they can be contacted again. → done when two or three findings each name the nodes and edges they rest on, and the map carries a version, an owner and a next review.

## Output

```md
**Experience:** … · **Boundary:** inside … / outside … · **Form:** ecosystem | experience | process · **Evidence:** n sources · **Version:** YYYY-MM-DD
| Ring | Actor | Type | Role in the experience | Exchanges (in / out, payload, means) | Evidence / assumed |
| 2 | Operations team | internal team | confirms bookings by phone, unrecorded | out: confirmation · phone · nothing logged | observed with P4 and the ops lead |
**Boundaries** — where authority changes, and what the person stops being able to see.
**Frictions** — edge, type (duplication, wait, invisible handoff, no receipt), consequence.
**Structural findings** — two or three, each with the nodes and edges it rests on.
**To validate** — unverified edges, and who can confirm each.
```

Acceptable when every edge carries a labelled payload and the unverified ones are flagged. Reject any diagram where the people are drawn as boxes with no exchanges between them.

## Rules

- A network is not a timeline: if the order of events is the point, build a journey map and say so.
- Keep internal actors on the map — support, operations, vendors and regulators produce the experience as much as the customer consumes it.
- Every edge carries a payload and a means; an unlabelled arrow explains nothing.
- Unverified relationships are marked, never smoothed into fact.
- A single account is a lead, not a finding: corroborate before proposing structural change to it.
- Re-date the map and set a review trigger, or it will describe an organisation that no longer exists.

## Failure modes

- **Boiling the ocean.** The map covers the entire lifecycle and every department, so nobody can find the edge they own. Fix: cut to one experience or one service moment and map that properly.
- **User-only map.** The person's circle is drawn and the internal teams that actually decide the outcome are missing. Fix: add the operational actors and their exchanges.
- **Arrows with no payload.** Lines connect everyone to everyone and mean nothing. Fix: label direction, payload and means on every edge, or delete it.
- **Ecosystem mistaken for a journey.** The map is drawn as a left-to-right sequence and the actors collapse into steps. Fix: return to concentric rings and move the chronology into a separate journey map.
- **Static artefact.** A diagram produced once, filed, and never revisited. Fix: version it, name an owner, set a review trigger, and link it to the blueprint.

## Switch or chain

- **Switch to:** [Customer Journey Mapping](customer-journey-mapping.md) for one actor's sequential experience; [Service Blueprint](service-blueprint.md) for frontstage-to-backstage operational handoffs inside one service.
- **Pairs with:** [Customer Journey Mapping](customer-journey-mapping.md), [Service Blueprint](service-blueprint.md), [Stakeholder Storytelling](stakeholder-storytelling.md).

## Source

[AIforPro method article](https://aiforpro.ai/ecosystem-mapping-prompts/) plus video notes: [three maps for discovery](https://www.youtube.com/watch?v=rMj-NuZoEYI) — the ecosystem, experience and process distinction and what the concentric form exposes; [a live mapping session](https://www.youtube.com/watch?v=rrHHgDqW8Ws) — the capture discipline: high level before detail, the participant's own words, several notes per cell, and one account as a lead rather than proof.
