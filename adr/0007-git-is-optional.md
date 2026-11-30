# ADR-0007: Make Git optional

- Status: accepted
- Date: 2026-11-29
- Applies to: project

## Context

Many researchers do not use Git. In the simulation (not interviews), the doctoral researcher works without Git ([Personas and use cases](../users/personas-and-use-cases.md)). Principle 7 says that Tidystudy works without Git, without admin rights and without a server ([Principles and constraints](../design/principles-and-constraints.md)).

## Decision

Tidystudy works with and without Git. Git is never required.

## Consequences

- Without Git, a recorded result logs no commit, and scripts are not hashed (ADR-0017). The record then shows which raw data a result was recorded with, but not which scripts ([Trust model and privacy](../design/trust-model-and-privacy.md)).
- With Git, the tree and the log may be committed. The raw store and the corrections list stay out of Git (ADR-0018).

## Alternatives

None recorded.
