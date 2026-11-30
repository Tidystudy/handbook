# ADR-0053: In version 0, a part carries all leaf hashes

- Status: accepted
- Date: 2026-11-29
- Source: open point in [ADR-0049](0049-two-implementations-one-specification.md)
- Applies to: record format
- Decided: Tim, 2026-11-29

## Context

A part shares some values and must connect them to a root hash ([ADR-0022](0022-share-and-verify-parts.md)). RFC 9162 defines an inclusion proof for one leaf only. A part usually shares many values.

## Decision

In version 0 of the specification, a part carries every leaf hash of the tree, in order. For each shared value it also carries the value, its random value and the index of its leaf. The verifier recomputes the leaf hash of each shared value, compares it with the hash at that index, and rebuilds the root hash from all leaf hashes.

## Consequences

- No new proof algorithm. Both implementations need only the leaf hash and the tree of [ADR-0029](0029-encoding-and-domain-separation.md).
- A part is large for a large study: 32 bytes for every recorded value, about 16 MB at 500,000 values.
- The verifier can recompute every earlier root hash from the first `n` leaf hashes. Version 0 needs no separate consistency proof ([ADR-0028](0028-relation-of-later-root-hash-to-earlier.md)).
- A part shows how many values the study recorded at each fetch. The tree shows this anyway.
- A leaf hash reveals nothing about its value as long as the random value stays secret.
- The format of a part states its form, so that a compact form can come later.

## Alternatives

- One RFC 9162 inclusion proof per shared value. No new design, but many repeated hashes.
- A compact proof for many leaves. Smallest parts, but an algorithm of our own and more test vectors. Deferred to a later version.
