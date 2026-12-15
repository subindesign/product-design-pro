# UX Writing

Phase: Prototype

Use this when the words in an interface do not tell the person what happened or what to do next: "the error just says something went wrong", "this button label is unclear", "write the empty state", "the onboarding copy is too wordy", "make this sound less robotic", or a localisation pass where the English source is itself the problem. Also when the copy is being written after the layout is fixed and the labels no longer fit.

Returns: copy in context — a row per string with its location, the current text, the proposed text, the system state it must describe, its length or localisation constraint, and the evidence behind the change.

## Procedure

1. **Answer three questions before writing a word.** Who reads this and how much do they already know; what do they want from this moment; what does the product need them to do. Ask when the audience is unnamed, and write for a role rather than for "users". → done when the three answers are written down and name a knowledge level and a task.
2. **Establish the system's truth.** What has happened, what is guaranteed, what is still pending, what is irreversible. The copy may not promise persistence, timing or reversal the system cannot deliver. → done when each string's claim can be checked against behaviour, not against intent.
3. **Audit the copy at that moment.** Collect the labels, headings, helper text, errors, confirmations and empty states in the order a person meets them, and mark each `accurate`, `ambiguous` or `false`. → done when every string in the flow has a row and a verdict.
4. **Draft with a verb and an object.** Buttons say what happens — "Save draft", "Send invoice" — not what the system feels. One action per control, and no two controls that read alike with different consequences. → done when every actionable label reads as an instruction to the person.
5. **Write each error as cause, consequence, route.** What went wrong, what it means for their data, what to do now. Keep what they typed; clearing a field is a second failure. → done when every error keeps the entered value and names one next action.
6. **Cut to plain language.** Remove jargon, branded substitutes for ordinary words, and technical terms the audience does not share. Short sentences, one idea each, bullets and headings where the content is a list. → done when a reader from the audience can restate the string without rereading it.
7. **Check the constraints the layout imposes.** Character limits, the longest translation, wrapping at the narrowest breakpoint, zoom, and the accessible name of the control. → done when the copy fits its longest case and the accessible name matches the visible label.
8. **Validate comprehension, not preference.** Have someone from the audience complete the task, then explain the message in their own words; if they have to reread the original wording, the copy failed. → done when one restatement is recorded, or the copy is marked unvalidated.
9. **Close with the change record.** List the strings added, changed and retired, with the flow they belong to and the date. → done when the list can be handed to whoever maintains the content next.

## Output

### Worked example · editorial simulation

**Change contact email · mobile, build 6.** Verification service contract V2 distinguishes an expired code from a rejected address. Preserve the address across code expiry.

|Location and state|Before|Proposed copy|Constraint|
|---|---|---|---|
|Code error, expired|Invalid input|This code expired. Request a new one.|Wrap below the field, link it programmatically|
|Recovery button, ready|Continue|Request new code|Allow translated text to wrap|
|Status after confirmation|Done|We sent a new code to your email.|Announce once after the server confirms|

Clear only the expired code. Retire “Invalid input” for this case. Show “Checking delivery” while the outcome is unknown. Comprehension is untested. Ask a reader what changed and what to do next.

Acceptable means a writer can apply the same decisions to the next screen without asking, and every string names the state it describes rather than the feeling it hopes to produce.

## Rules

- Describe the state before the mood: the copy's first job is to be true about what the system did.
- One term per concept across the product; when a synonym enters, the old one is retired in the same pass.
- Never promise persistence, timing or reversibility the system cannot guarantee.
- Preserve reusable entries. Clear expired or invalidated credentials, explain why and request only the replacement value.
- The accessible name is part of the copy, not an engineering afterthought; it must match the visible label.
- Write copy with the design, not after it: placeholder text hides the layout problem it will cause.

## Failure modes

- **The shrug error.** "Something went wrong" or "Invalid input". Fix: name the cause, the consequence and the next action.
- **Voice as decoration.** Playful copy in a failure state, or a different tone in every squad. Fix: one voice, with tone set by the stakes of the moment.
- **Copy last.** Lorem ipsum survives to build and the real string breaks the layout. Fix: write the longest realistic string before the layout is fixed.
- **Synonym drift.** Delete, Remove, Discard and Archive for one action. Fix: a term table that records what each word is not for.
- **Words instead of structure.** A paragraph where three fields or a list would do. Fix: cut, then sequence — only the information needed at this moment.

## Switch or chain

- **Switch to:** [AI-Generated Assets](ai-generated-assets.md) when generating draft copy variants and visual placeholders for a prototype; [Design Language](design-language.md) when establishing cross-product terminology standards.
- **Pairs with:** [Interface Craft](interface.md), [UI Specifications](ui-specifications.md), [Visual Style Guide](visual-style-guide.md), [Mental Model Mapping](mental-model-mapping.md).

## Source

[AIforPro method article](https://aiforpro.ai/ux-writing-prompts/) plus video notes: [writing for the reader](https://www.youtube.com/watch?v=dHX8RRYPHJI) — supplies the three questions to answer before drafting: who it is for, what they want, what the product wants; [plain language](https://www.youtube.com/watch?v=Q8e5VODJ25w) — supplies the scanning account of reading, the case for plain words over impressive ones, and the instruction to cut jargon, shorten sentences and use bullets and headings; [testing content](https://www.youtube.com/watch?v=6A3xlcSWGe8) — supplies the comprehension test, where a participant restates the message in their own words after a realistic task; [content strategy](https://www.youtube.com/watch?v=gZwBxp_wZVI) — supplies content design from the start rather than as final copy replacement, and the review-and-retire cycle that keeps strings current.
