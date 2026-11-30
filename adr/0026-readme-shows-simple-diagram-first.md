# ADR-0026: Show a simple diagram first in the README

- Status: accepted
- Date: 2026-11-29
- Applies to: project

## Context

The technical detail is not relevant for most users. Principle 10 says that the first screen of the README must make sense to a master's student who works in SPSS ([Principles and constraints](../design/principles-and-constraints.md)). In the simulation (not interviews), the master's student worries about a README that starts with "It is an R package" ([Personas and use cases](../users/personas-and-use-cases.md)).

## Decision

The README shows a simple diagram first. The Merkle tree and the formulas go into a section at the end.

## Consequences

The Merkle tree gets its own figure, as on the [Architecture](../design/architecture.md) page. No further consequences are recorded.

## Alternatives

One combined technical diagram in the README. Rejected as too complicated and replaced by a simple diagram and a separate Merkle tree figure ([Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md)).
