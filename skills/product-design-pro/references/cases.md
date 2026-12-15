# Worked decisions

These are fictional examples of reasoning, not field research, reported outcomes or templates to paste into a model.

## 1. A checkout change without event data

**Brief:** The team believes a newly added review screen causes abandonment. Should we remove it?

**Decision:** Keep the review step for now. The team has not supplied a funnel or established that users are failing to pay. Removing review can reduce error detection.

**First artefact — measurement contract.** Define a checkout attempt by a non-identifying transaction reference. Count review shown, payment submitted and server confirmation in order, once per attempt within an agreed observation window. Compare like-for-like versions and devices. Count cancellations, corrections and unresolved outcomes separately. Never log payment details.

**Branch:** If confirmations exist without client success events, repair tracking first. If people leave before submit, observe a neutral purchase task to distinguish unexpected total from difficulty finding the action. If the delay occurs after submit, inspect response and recovery rather than the preceding screen.

**Design probe:** If a late price change is supported by evidence, compare the current flow with earlier disclosure using identical prices. Ask the participant to explain the total before committing. Do not ship an apparent conversion win if incorrect purchases increase beyond an agreed limit.

## 2. A small content fix

**Brief:** Replace “Invalid input” on a date field. The end date must be later than the start date.

**Deliver:** “Choose an end date after the start date.”

If implementation is requested, preserve the entry and associate the message with the end-date field. A persona, roadmap or research programme would add nothing here.

## 3. Uncertain save result on mobile

**Brief:** Specify a form that can lose connection after submission.

| Condition | Visible response | Recovery and verification |
|---|---|---|
| Locally invalid | Explain the correction by the field. | Preserve other fields. Move focus to the summary or first affected field. |
| Sending | “Submitting…” | Announce pending once. Ignore repeat activation for this attempt. |
| Server outcome unknown | “We can’t confirm submission yet.” Provide “Check status”. | Keep the attempt reference. Check for a receipt before allowing a new submission. |
| Confirmed | Show receipt and next action. | Restoring the screen must not repeat the write. |
| Confirmed not accepted | Explain what to change or how to retry. | Reuse safe fields only. Verify one record after retry. |

**Open dependency:** Can the service recognise a repeated attempt and return authoritative status? If not, define a support reconciliation path. Do not promise a safe automatic retry.

**Test:** Interrupt after server acceptance but before the response, reopen with larger text enabled, navigate by keyboard or assistive technology and retrieve one receipt. Record the actual result before claiming success.

## 4. A capacity-limited service

**Brief:** A repair shop can inspect six bikes a day. Customers call for updates. The owner wants to sell a same-day guarantee, but nobody has measured when parts arrive.

**Decision:** Keep the existing turnaround promise for now. Test an inspection update that gives a reliable next contact time. Calls suggest uncertainty. They do not establish demand for a faster paid repair.

| Option | What the rider gains | Constraint and reason to reconsider |
|---|---|---|
| Current service | A familiar pickup arrangement | Repeated calls take time away from inspections. Measure their frequency first. |
| Inspection update | A time to expect news, even when parts are delayed | Sending updates costs staff time. Stop if missed updates increase uncertainty. |
| Paid same-day promise | A shorter wait when parts are available | Excess commitments could displace existing bookings. Reconsider for stocked repairs if measured capacity and paid demand support it. |

**Proposed test:** The shop lead compares similar repair types across two weeks, first with current service and then with manual updates. Track repeat status calls per open repair, staff minutes and late pickups. Keep the update only if repeat calls fall without increasing staff time or late pickups. Check for changes in repair mix before attributing an effect.

**Handoff:** The rider must distinguish “Next update by 3 pm” from “Ready for pickup”. The designer can choose the layout. With a delayed part, verify that reopening the job still shows the next update and never offers pickup. This is a proposed check.
