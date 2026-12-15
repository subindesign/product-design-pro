# Affinity Mapping

Phase: Define

Use this when the request hands you a pile rather than a question: "synthesise these 14 interview transcripts", "cluster these open-ended survey responses", "what patterns are in these support tickets", "turn these notes into themes before Tuesday", or a usability study where everyone watched the same sessions and came away with a different story. It is the method for the moment before naming — the input is unclustered and nobody yet agrees what is in it.

Returns: a cluster set in which every cluster is a named claim, carrying its member observations with source IDs, the count of distinct participants behind it, its counterexamples, a priority, and one sentence on what it implies for design.

## Procedure

1. **Inventory the input and its provenance.** List every source with an ID scheme before reading for content: transcript, session, respondent, date, segment. Ask for the participant map rather than assuming each note is a different person. → done when every observation can be traced to a source ID and a participant, and sources that arrived without IDs are listed as such.
2. **Split into atomic observations, verbatim.** One line per observation: one behaviour, one complaint, one expectation, one workaround. Keep the speaker's words at this stage; paraphrase is a later step and paraphrasing now biases what can be seen. → done when no line carries two claims joined by "and", and every line still reads as something a person said or did.
3. **Sort bottom-up, without preassigned categories.** Where a few seed names help the sorting start, take them from the language of the brief rather than from a taxonomy of the solution. When a note has no home, create a group and name it as you place it. Notes that cannot be interpreted go to a parking lot, not into the nearest cluster. → done when every observation sits in a group or the parking lot, and every group name can point to at least one member observation.
4. **Deduplicate by stacking.** Where the same finding appears repeatedly, keep one entry with the most descriptive wording and record how many times it appeared, rather than listing near-identical lines. → done when repeated findings are one row with a count, so volume does not masquerade as breadth.
5. **Name each cluster as a claim.** "People cannot tell whether a save has completed" rather than "Save". The name must be arguable: a reader should be able to say whether a given note supports it or not. → done when every cluster name is a sentence a colleague could disagree with.
6. **Test the boundaries against the original notes.** Re-read the members of each cluster and move the misfits. Split any cluster that is hiding two different behaviours — uncertainty about whether a save succeeded is not the same finding as a save that failed. → done when every cluster has a one-line inclusion test, and no observation belongs to two clusters.
7. **Count participants, not notes.** Record distinct participants per cluster and total participants in the study. A cluster built from one person's eight remarks is one voice. → done when each cluster shows `n / N` participants and single-source clusters are flagged as such.
8. **Prioritise on a stated basis, then state the implication.** Agree the basis before ranking: number of distinct participants, weight against the product goal, or a fixed budget the team allocates across clusters. Apply it uniformly and add one line per cluster on what it implies for design. → done when every cluster carries a priority, the basis is written once at the top, and no cluster ends as a label alone.

## Output

### Worked example · editorial simulation

**First invoice interviews · P1–P4, notes N1–N9.** Decide where to spend one design cycle. Rank blocked work before delay.

|Claim|Stacked source notes|Contrary evidence|Priority and action|
|---|---|---|---|
|Tax labels stop submission|P1 N1/N2, P2 N3, 2/4 people|P3 N4 recognised the label|First, test a plain-language label|
|Totals need checking outside the form|P2 N5, P4 N6, 2/4|P1 N7 trusted the preview|Second, compare an inline breakdown|
|Delivery timing is unclear|P3 N8, 1/4|None recorded|Single source, ask on the next visit|

N9 describes a printer jam. Park it outside this flow. N1 and N2 stay linked to the same person and count once.

Acceptable means: distinct supported clusters a reader can act on, typically three to six, every cluster traceable to source IDs, and the outliers still visible rather than tidied away.

Read it back against a single transcript: a cluster that cannot be illustrated from two different participants is not ready to present.

## Rules

- Every observation keeps its source ID and its original wording until the cluster is named.
- A cluster name is a claim about people, never a topic, a screen or a product area.
- Report distinct participants; note volume is not agreement, and one loud participant is not a pattern.
- Keep the parking lot and the counterexamples in the delivered artefact, not in a working file.
- Stop when a fresh pass places every remaining observation without creating a new group; further passes that only rename clusters are churn.

## Failure modes

- **Premature summary.** Tidying notes into neat labels before sorting, which locks in the analyst's first impression. Fix: keep verbatim lines until every note is placed, and name clusters only from the placed notes.
- **Mega-clusters.** A group called "usability" or "UX issues" that absorbs a third of the notes. Fix: split until each cluster's inclusion test excludes something specific.
- **Note count as consensus.** "Mentioned 40 times" when four people said it repeatedly. Fix: put participant counts beside every cluster and flag single-source ones.
- **Orphan dumping.** Notes that fit nothing get deleted, or forced into the nearest group to keep the artefact tidy. Fix: park them, and list what would make them interpretable.
- **Clusters with no consequence.** The map ends at labels and the meeting moves on. Fix: every cluster closes with an implication and a priority, or it is retired.

## Switch or chain

- **Switch to:** [Theme Clustering](theme-clustering.md) when themes must survive formal codebook scrutiny across multiple studies; [Feedback Synthesis](feedback-synthesis.md) when reconciling conflicting quant, support and qual sources.
- **Pairs with:** [User Interview](user-interview.md), [Problem Statement](problem-statement.md), [Pain Point Analysis](pain-point-analysis.md), [Opportunity Mapping](opportunity-mapping.md).

## Source

[AIforPro method article](https://aiforpro.ai/affinity-mapping-prompts/) plus video notes: [affinity diagramming](https://www.youtube.com/watch?v=C4nYxZxteJY) — supplies the categorise-then-subcategorise pass, the parking-lot category for notes nobody can read, stacking duplicates with the most descriptive note showing, and the prioritisation variants (high/medium/low show of hands, dot allocation, allocating a stated budget).
