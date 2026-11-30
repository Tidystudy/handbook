# ADR-0014: Link the states of the raw data in an append-only log

- Status: accepted
- Date: 2026-11-29
- Applies to: record format

## Context

Every fetch gives a new root hash. The log links these states of the raw data over time. A hash chain, where each entry holds the hash of the entry before, detects an edit in the middle of the chain.

## Decision

An append-only log records fetches, questionnaire changes, withdrawals, comparisons, recorded results and, if given, the DOI of the preregistration. Each entry contains the current root hash and the hash of the entry before. Version 0 of the [record format](https://github.com/Tidystudy/spec/blob/main/record-format.md) does not define the log yet.

## Consequences

- A chain alone does not detect a fully rewritten chain. Timestamps are needed for that (ADR-0015).
- Someone can still cut off the end of the log or use a modified package that writes any entry. Withdrawals are counted, not justified ([Trust model and privacy](../design/trust-model-and-privacy.md)).
- [ADR-0028](0028-relation-of-later-root-hash-to-earlier.md) adds the tree size to each entry and checks earlier root hashes from the leaf hashes, which is stronger than the log alone.
- The DOI of the preregistration in the researcher's own log proves nothing. The link must go the other way: a root hash in the preregistration or in an amendment to it ([ADR-0055](0055-give-the-root-hash-to-a-third-party.md)).
- Open: [ADR-0042](0042-person-names-in-log-entries.md) (whether an entry names the person who made it) and [ADR-0043](0043-simultaneous-fetches-on-a-group-drive.md) (sync conflicts on `log.jsonl`).

## Alternatives

Signed receipts in the style of in-toto, with keys for researchers. Rejected: too much machinery, and key handling is a burden for the target users ([Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md)).
