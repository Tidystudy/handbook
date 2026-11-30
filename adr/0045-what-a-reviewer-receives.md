# ADR-0045: What a reviewer receives with a part

- Status: proposed
- Date: 2026-11-29
- Applies to: project
- Decides: Tim

## Context

`share()` writes a part with its proof, and `verify()` checks it and prints the part identifier ([ADR-0022](0022-share-and-verify-parts.md)). The part holds raw values, not cleaned ones ([record format](https://github.com/Tidystudy/spec/blob/main/record-format.md)). The numbers in the paper come from cleaned data. The step between them is described by the corrections list and the sheet ([ADR-0020](0020-reasons-in-the-corrections-list.md), [ADR-0021](0021-sheet-for-the-methods-section.md)). Both can contain answers of single participants ([Trust model and privacy](../design/trust-model-and-privacy.md)). In the simulation (not interviews), reviewers had about 20 minutes and wanted to know what they can check.

## Options

1. **The part only.** Raw values, proof and a short text. Reviewers cannot get from raw values to the paper.
2. **The part plus the corrections list and the sheet, limited to the part's cases and variables.** Reviewers see the reasons for each difference. The proof covers these files only if their hashes are logged.
3. **Option 2 plus the analysis file.** Reviewers can repeat the comparison. More data leave the project.

## Proposed decision

Option 2 by default. The part text states that the corrections and the sheet are the researcher's statements.

## Consequences

- Reviewers can follow each difference between raw values and analysis.
- The comparison log entry should also record the hash of the corrections list, which extends [ADR-0014](0014-append-only-log-links-root-hashes.md).
- The researcher can exclude these files with an argument.
- Scripts stay outside the part; the step from cleaned data to the numbers is not shown.

## Needs before deciding

- Ask reviewers and editors in the interviews what they would open first.
- Check in the privacy analysis that filtered corrections reveal nothing beyond the part.
