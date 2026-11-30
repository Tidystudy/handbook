# ADR-0020: Keep reasons for differences in the corrections list

- Status: accepted
- Date: 2026-11-29
- Applies to: R package

## Context

Researchers can edit a table. In the simulation (not interviews), everyone wanted reasons for changes ([Personas and use cases](../users/personas-and-use-cases.md)). Giving reasons is the only work Tidystudy adds (principle 2), and "not explained" is a list to look at, not an accusation (principle 5) ([Principles and constraints](../design/principles-and-constraints.md)).

## Decision

Reasons for differences live in the corrections list, `corrections.csv`, as single rows or as rules.

## Consequences

- The corrections list can contain answers of single participants. It stays out of Git (ADR-0018), and copies remain after a withdrawal ([Trust model and privacy](../design/trust-model-and-privacy.md)).
- Excel with German regional settings may change the separator, the encoding and the minus sign. Proposed: detect them when reading ([Expected issues](../users/expected-issues.md)).
- In scripts without a person, a change stays "not yet explained" until a reason is given.
- Open: [ADR-0038](0038-rules-in-the-corrections-list.md) (which rules the list can express) and [ADR-0041](0041-behaviour-in-scripts-without-a-person.md) (scripts that run without a person).

## Alternatives

A connection to dtrackr for exclusions inside the script. Deferred ([Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md)).
