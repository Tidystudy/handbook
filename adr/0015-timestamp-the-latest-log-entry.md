# ADR-0015: Timestamp the latest log entry with independent services

- Status: accepted
- Date: 2026-11-29
- Applies to: record format

## Context

A timestamp shows that a state existed by a certain time, without a service of its own. A hash chain alone does not detect a fully rewritten chain ([Evidence](../evidence.md)).

## Decision

After an entry is written, Tidystudy sends the hash of the latest log entry to independent timestamp services (RFC 3161) and stores the signed tokens. Only hashes leave the computer. Version 0 of the [record format](https://github.com/Tidystudy/spec/blob/main/record-format.md) does not define timestamps yet.

## Consequences

- A timestamp is an upper bound. It does not show when an entry was written. Someone can get the first timestamp late ([Trust model and privacy](../design/trust-model-and-privacy.md)).
- Tokens rest on keys with a limited lifetime, so old tokens should be timestamped again. Use two services.
- Proposed: without network, fetch still works, and the timestamp is requested later ([Expected issues](../users/expected-issues.md)).
- Open: [ADR-0047](0047-rfc-3161-timestamps-without-system-tools.md) (checking tokens in R without system tools) and [ADR-0048](0048-timestamp-services-and-renewal.md) (which services, how to renew).

## Alternatives

From [Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md):

- A hosted service or witness service of its own. Rejected.
- OSF as the place for daily hashes. Rejected.
- Zeitwerk as a further timestamp source. Deferred: it follows the OpenTimestamps model, not RFC 3161.
