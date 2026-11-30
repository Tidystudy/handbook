# ADR-0035: Participants with several cases

- Status: proposed
- Date: 2026-11-29
- Applies to: R package
- Decides: Tim

## Context

A case is one row of the source. A participant can have several cases ([Glossary](../glossary.md)), for example in diary and longitudinal studies or with several sources. `withdraw()` works on a case today ([Architecture](../design/architecture.md)). A withdrawal deletes values and random values and keeps the hashes ([ADR-0016](0016-withdrawal-deletes-values-keeps-hashes.md)). Deletion is part of the design (principle 8 in [Principles and constraints](../design/principles-and-constraints.md)). In the simulation (not interviews), everyone wanted deletion on withdrawal ([Personas and use cases](../users/personas-and-use-cases.md)).

## Options

1. **The user lists the cases.** `withdraw()` takes several cases. No new concept, but the user must find all cases and can miss some.
2. **A participant key.** At fetch or import the user names a variable that identifies the participant. `withdraw()` then accepts a participant and deletes all cases with that key. The key can contain typing errors (see [ADR-0036](0036-linking-several-sources.md)).
3. **A separate participant table.** A file maps each case to a participant. Flexible across sources, but it is one more file that holds personal links.

## Proposed decision

An optional participant key that the user names at fetch or import, and `withdraw()` accepts either a participant or a list of cases.

## Consequences

- Single-case studies keep working without a key.
- `withdraw()` lists the cases it found for a participant before it deletes them.
- A wrong key deletes the wrong cases or misses some. The user carries this risk.

## Needs before deciding

- Ask in the interviews how diary and longitudinal studies identify participants across cases.
- Decide [ADR-0036](0036-linking-several-sources.md) together with this ADR, because both use the same key.
