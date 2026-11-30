# ADR-0048: Timestamp services and renewal of tokens

- Status: proposed
- Date: 2026-11-29
- Applies to: project
- Decides: Tim

## Context

Independent RFC 3161 services sign the hash of the latest log entry ([ADR-0015](0015-timestamp-the-latest-log-entry.md)). Tidystudy has no service or witness service of its own ([ADR-0003](0003-no-hosted-service.md), [Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md)). Tokens rest on keys with a limited lifetime, so old tokens should be timestamped again, and two services should be used ([Trust model and privacy](../design/trust-model-and-privacy.md)). A missing timestamp is requested later ([Expected issues](../users/expected-issues.md)). Zeitwerk is deferred because it is not RFC 3161 ([Evidence](../evidence.md)).

## Options

1. **A fixed list of two services in the package.** Simple for users. If a service stops, every project needs a package update.
2. **A default list that users can change.** Two or more services by default; universities can add their own. Users can also remove services and weaken the record.
3. **Renewal on demand only.** Tokens are renewed only when a user calls a function. Old projects that nobody opens are never renewed.

## Proposed decision

Option 2 with at least two services required, and automatic renewal: during a normal call, Tidystudy timestamps the latest log entry and the existing tokens again when a service key nears its end.

## Consequences

- No extra step for renewal, which fits principle 2.
- Projects that nobody opens for years are not renewed.
- The package must read key end dates from tokens.

## Needs before deciding

- Choose services: check which free RFC 3161 services exist, their terms of use, rate limits and key lifetimes. None of this is checked yet.
- Check in RFC 3161 and related documents how a renewed token must refer to the old one.
