# ADR-0057: What remains of a withdrawn case

- Status: proposed
- Date: 2026-11-30
- Applies to: record format
- Decides: Tim

## Context

On withdrawal, Tidystudy deletes the kind, the value and the random value of every cell of the case and keeps every leaf hash ([ADR-0016](0016-withdrawal-deletes-values-keeps-hashes.md)). The [specification](https://github.com/Tidystudy/spec/blob/main/record-format.md), section 7, does not say what happens to the case label.

Today the label stays in two places. The R package keeps source, case and variable of a deleted leaf. The planned log entry of a withdrawal names the case ([Architecture](../design/architecture.md)). Whoever holds the list that links case labels to people can then see that this person took part and withdrew. The log may be committed to Git and cannot be changed later.

The label is kept for a reason. A withdrawal in Tidystudy does not delete the case in the survey tool. If the source still delivers the case at the next fetch, Tidystudy must recognise it. Otherwise it records the withdrawn answers again. The R package refuses such a fetch for now.

The leaf hashes stay in every option, and so do their positions. They show at which fetches the case had cells.

## Options

1. **Keep the case label.** A later fetch recognises the case and can refuse it or leave it out. The label stays for good, in the raw store and in the log.
2. **Delete the case label and keep only the leaf positions.** Nothing readable remains. A later fetch that still delivers the case records it again as new, without notice.
3. **Keep a salted hash of the case label.** A later fetch hashes the delivered labels in the same way and recognises the case. No label is readable. But case labels are often short numbers, and whoever holds the salt can try them all.
4. **Keep the label only as long as the source delivers the case.** The label moves to a list of withdrawn cases in the raw store. A fetch that delivers the case leaves it out and tells the researcher to delete it in the survey tool. The first fetch that no longer delivers the case removes the label from the list.

## Proposed decision

Option 4, and the log entry of a withdrawal holds the number of deleted leaves, not the case.

## Consequences

- The log never contains the label of a withdrawn case. This matters most, because the log cannot be changed later.
- The raw store holds the label for a limited time. The raw store stays out of Git ([ADR-0018](0018-keep-answers-out-of-git.md)).
- A fetch that delivers a withdrawn case is not refused. It records the other cases and reports the withdrawn one.
- After the label is removed, Tidystudy cannot recognise the case. If the source delivers it again later, for example after a restore, it is recorded as new. The documentation must say this.
- `import()` has no source to ask. The label stays until an imported file no longer contains the case.
- If accepted, section 7 of the specification and the test vectors change. The R package changes with them.

## Needs before deciding

- Check with [ADR-0035](0035-participant-with-several-cases.md) how a participant with several cases is withdrawn.
- Ask data protection officers in the interviews whether a label that is kept for a limited time is acceptable.
- Decide what the stored record keeps of a deleted leaf besides its hash: the source and the variable, or nothing.
- Decide whether case IDs, variable labels or only hashes may stay, and whether the researcher may choose.
- Check how a researcher can match cases again if the data get mixed up, for example after a broken export, once the label is gone.
- Decide whether reviewers can get an export of selected data together with their hashes, as an alternative to a part.
