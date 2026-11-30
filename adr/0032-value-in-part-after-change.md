# ADR-0032: Which value a part shows after an answer changed

- Status: proposed
- Date: 2026-11-29
- Applies to: record format
- Decides: Tim

## Context

An answer can change between two fetches. The raw store keeps both values, each with its own first seen time ([ADR-0010](0010-store-every-value-as-row.md)). Both values are leaves of the Merkle tree ([ADR-0013](0013-hash-per-value-in-merkle-tree.md)). A part holds raw values and stays valid against the root hash it was made with ([record format](https://github.com/Tidystudy/spec/blob/main/record-format.md)). The question is which of the two values `share()` puts into a part.

## Options

1. **The latest value at the chosen root hash.** Simple for reviewers. A reviewer does not see that the answer changed.
2. **All values of the case and variable, with first seen.** Complete. The part is larger, and reviewers must understand the history.
3. **The latest value, plus the hashes of earlier values.** The part shows that earlier values exist without showing them. The proof gets a little larger.

## Proposed decision

A part holds the latest value at the root hash it is made with, and earlier values only when the user asks for them. The text in the part states how many values in the part had an earlier value.

## Consequences

- Reviewers see one value per case and variable by default.
- The part text must explain that earlier values exist and are not included.
- The format needs a way to mark which value is the latest at a given root hash. It builds on the tree sizes in the log ([ADR-0028](0028-relation-of-later-root-hash-to-earlier.md)) and the leaf order of [ADR-0029](0029-encoding-and-domain-separation.md).
- Users who want full transparency must add an argument to `share()`.

## Needs before deciding

- Ask reviewers in the interviews whether they want to see changed answers.
- The leaf does not hold the time first seen ([ADR-0029](0029-encoding-and-domain-separation.md)). The index of a leaf and the tree sizes in the log show at which fetch a value was recorded. Check that this is enough for the verifier to tell which value is the latest.
