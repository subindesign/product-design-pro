# System Usability Scale (SUS) Score

Phase: Test

Use this when a SUS number appears or is wanted: "we ran SUS on the new checkout", "give me a usability score for this release", "did the redesign improve perceived usability", "is 72 good", "can we benchmark against industry". Also when someone proposes to modify the ten items for a mobile context. It is not a way to diagnose one screen, and it is not a task success measure.

Returns: an anonymised raw response file that runs through `scripts/sus.py`, individual scores, a summary carrying n, mean, spread and a confidence interval, and a diagnostic note tying low items to observed behaviour.

## Procedure

1. **Confirm the object and the moment.** SUS rates a whole system after several tasks, at the end of the session; applied to one page, one task or a half-built prototype it produces a number with nothing behind it. → done when the version under test and the tasks completed before the questionnaire are recorded.
2. **Field the ten standard items verbatim**, each on a five-point strongly-disagree to strongly-agree scale with both ends labelled, all ten answered. → done when the fielded wording matches the standard instrument word for word.
3. **Keep the alternating polarity.** Odd items are positive, even items are negative; this is deliberate — it catches straight-lining and counters the tendency to agree with any statement — and it is why the scoring is not an average. → done when the item order and polarity are unchanged from the standard.
4. **Score one participant at a time with the standard arithmetic:** for odd items subtract 1 from the response, for even items subtract the response from 5, sum the ten contributions, multiply by 2.5. → done when a hand-worked row reproduces `scripts/sus.py` on the same ten values.
5. **Store complete anonymised rows.** One participant per row, ten integers from 1 to 5, no partial rows, no imputed items and no identifiers. → done when `python3 scripts/sus.py < scores.csv` runs without a validation error and prints the n it found.
6. **Report n, mean, spread and an interval — never a bare score.** A mean over a small round carries a wide interval; publish the interval so nobody reads precision into the number. → done when the summary line shows n, mean, the range or standard deviation, and the confidence interval or an explicit reason it is unavailable, such as one valid response.
7. **Read the distribution before the mean.** Item-level deltas and the lowest participants: the average is exactly what hides the severe cases the score exists to reveal. → done when the outliers and the items they marked are named.
8. **Benchmark with the comparison stated.** On published SUS data a score of 68 sits at the 50th percentile and 52 at the 15th; quote the figure, its source and the fact that it comes from other systems, not from this study. → done when every benchmark claim names its source and the conditions it assumes.
9. **Attach the why, and prefer observation when they conflict.** Pair low items with the behaviour on that task; self-reported ease can be inflated, so a session in which the participant struggled outranks a high score. → done when every interpretation cites an item pattern or an observation, never the number alone.

## Output

### Worked example · editorial simulation

**Cataloguing tool v2 · after the complete task set.** Three complete responses in collection order. Exclude one further response missing item 10. Save only these ten-column rows in responses.csv.

```csv
4,2,5,1,4,2,4,2,4,1
4,2,4,2,4,2,4,2,4,2
3,2,4,2,4,2,4,2,4,2
```

Run `python3 -B scripts/sus.py --details < responses.csv`. P01 contributes 3 + 3 + 4 + 4 + 3 + 3 + 3 + 3 + 3 + 4 = 33, or 82.5 after multiplication by 2.5. P02 scores 75 and P03 scores 72.5.

Mean 76.67, n=3, sample SD 5.20, 95% interval 63.74–89.60. Item 1 has the lowest adjusted mean, 2.67. Ask P03 about expected use before inferring a cause. No comparable benchmark was supplied.

Acceptable when the summary is reproducible from the CSV and every diagnostic sentence points at an item or a recorded behaviour.

## Rules

- Use the canonical ten items and the canonical five-point scale. A modified questionnaire is a custom instrument, not SUS, and cannot borrow SUS benchmarks.
- Score per participant, then summarise; never average raw responses across people first.
- Never impute a missing item and never drop one silently; an incomplete row is excluded and counted as excluded.
- Report n and spread with every mean, and state the interval when comparing two rounds.
- The result runs 0–100 and is not a percentage, not a success rate and not a measure of task performance; pair it with completion and time data.
- Do not score an unfinished design whose core function is missing; the rating describes the absence, not the experience.

## Failure modes

- **Bare average as the finding.** "SUS was 72" with no n, no spread and no task behind it. Fix: add n, spread, interval and the observed behaviour per low item.
- **Adapted items under the SUS name.** Reworded statements, a seven-point scale, or items dropped, then benchmarked against published scores. Fix: restore the standard instrument or rename the metric.
- **Scoring by eye.** Averaging the ten responses instead of applying the odd/even reversal. Fix: run `scripts/sus.py`; it rejects malformed rows.
- **Averaging incomplete responses.** Missing items filled with the row mean so the sample looks whole. Fix: exclude and count the row.
- **SUS as a problem detector.** Treating the score as a diagnosis of where the design fails. Fix: use the item pattern to open a question, and observe the task to answer it.

## Switch or chain

- **Switch to:** [Post-Test Usability Surveys](post-test-surveys.md) for per-task difficulty ratings; [Task Completion Rate](task-completion-rate.md) and [Usability Testing](usability-testing.md) for diagnosing where users actually fail.
- **Pairs with:** [Usability Testing](usability-testing.md), [Task Completion Rate](task-completion-rate.md), [Post-Test Usability Surveys](post-test-surveys.md), `scripts/sus.py`.

## Source

[AIforPro method article](https://aiforpro.ai/sus-score-prompts/) plus video notes: [the System Usability Scale](https://www.youtube.com/watch?v=UMv_OW9__qY) — the zero-to-four rescaling and ×2.5 conversion, the reason for alternating item polarity, the percentile anchors at 68 and 52, and the warning that a self-reported score must be read alongside completion and task time.
