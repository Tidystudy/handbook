# ADR-0013: Hash each value and combine the hashes in a Merkle tree

- Status: accepted
- Date: 2026-11-29
- Applies to: record format

## Context

A checksum over a file breaks when a row is deleted, and a part cannot be checked without the full file ([Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md)). With one hash per value, a deleted value leaves the tree intact, and a part can be checked without the rest.

## Decision

Each value gets one hash, together with its case, its variable and its source. The hash includes a random value created only for that value. All hashes form a Merkle tree with one root hash. Every fetch adds values and gives a new root hash ([record format](https://github.com/Tidystudy/spec/blob/main/record-format.md)).

## Consequences

- The random value keeps an answer from being found by trying likely values. The tree shows how many values were recorded and at which fetch, but nothing about what they are, because empty answers are recorded like any other value ([ADR-0031](0031-empty-answers-and-missing-codes.md), [Trust model and privacy](../design/trust-model-and-privacy.md)).
- One hash per value does not fit dense sensor series.
- Decided since: earlier root hashes are checked against later ones ([ADR-0028](0028-relation-of-later-root-hash-to-earlier.md)), leaves use length-prefixed UTF-8 fields and the RFC 9162 tree ([ADR-0029](0029-encoding-and-domain-separation.md)), random values have 256 bits ([ADR-0030](0030-random-value-length-and-source.md)), and two implementations use no Merkle tree library ([ADR-0049](0049-two-implementations-one-specification.md)).
- Open: [ADR-0034](0034-dense-series-such-as-sensor-data.md).

## Alternatives

Checksums over whole files. Rejected for the reasons above.
