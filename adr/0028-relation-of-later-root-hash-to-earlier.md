# ADR-0028: Earlier root hashes are checked from the leaf hashes; log entries store the tree size

- Status: accepted
- Date: 2026-11-29
- Applies to: record format
- Decided: Tim, 2026-11-29

## Context

Every fetch appends leaf hashes and gives a new root hash. Withdrawal deletes a value and its random value but never removes a leaf hash. So the tree after fetch `j` is exactly the first `n_j` leaves of the tree after any later fetch `k`. Today only the log links the two root hashes.

A verifier with only a part does not see the other leaf hashes.

## Options

1. **Log alone.** Entry `e_k` holds `r_k` and `H(e_(k-1))`. Cost: it shows the order of root hashes, not that `r_k` contains the leaves of `r_j`.
2. **Comparison of leaf hashes.** Recompute both root hashes from all leaf hashes in `tree.json` (RFC 9162, section 2.1.2). Cost: a verifier with only a part cannot do it.
3. **Consistency proof.** RFC 6962, section 2.1.2: consistency proofs "prove the append-only property of the tree". RFC 9162 obsoletes RFC 6962 and gives explicit algorithms in sections 2.1.4.1 (generating) and 2.1.4.2 (verifying). Cost: one more algorithm in both implementations, with test vectors.

## Decision

Options 2 and 3 together, with RFC 9162 as the normative reference.

- Each log entry stores the tree size `n_k` next to the root hash `r_k`.
- `tree.json` keeps every leaf hash in order. A verifier that holds it recomputes every logged root hash.
- `share()` adds one consistency proof (RFC 9162, section 2.1.4.1) from the root hash of each earlier timestamped log entry that the part cites, for example the preregistration entry, to the root hash of the part.
- `verify()` checks each proof with RFC 9162, section 2.1.4.2.
- A withdrawal entry repeats the current root hash and tree size. No proof changes.

## Consequences

- From the part alone, a reviewer can check that the tree timestamped before the preregistration is a prefix of the tree the part belongs to. This needs a part that carries the cited log entry and its token, which version 0 does not define.
- A leaf with index below `n_j` can also get an inclusion proof (RFC 9162, section 2.1.3) against the earlier root hash `r_j`. This shows that the value was recorded by that earlier timestamp.
- The tree size in the log, together with a leaf index, shows the fetch that first recorded a leaf. [ADR-0032](0032-value-in-part-after-change.md) needs this.
- The tree must follow RFC 9162, section 2.1.1 exactly (ADR-0029).
- Cutting off the end of the log stays possible. Consistency proofs do not detect it.

## Version 0

In version 0 of the specification, a part carries all leaf hashes ([ADR-0053](0053-part-carries-all-leaf-hashes.md)). The verifier recomputes every earlier root hash from the first `n` leaf hashes, so version 0 needs no separate consistency proof. The proof of RFC 9162, section 2.1.4, comes with the compact form of a part.
