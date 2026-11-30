# ADR-0021: Produce a sheet for the methods section

- Status: accepted
- Date: 2026-11-29
- Applies to: R package

## Context

The sheet is the benefit at submission time. In the simulation (not interviews), nobody opened the tool voluntarily before the last evening before submission ([Personas and use cases](../users/personas-and-use-cases.md)).

## Decision

Each comparison produces a sheet with cases, exclusions and changed values, with reasons ([Glossary](../glossary.md)). The file `sheet.html` is refreshed on every comparison ([Architecture](../design/architecture.md)).

## Consequences

- The sheet belongs to the researcher. "Not explained" is a list of things to look at before submission ([Principles and constraints](../design/principles-and-constraints.md), principle 5).
- The sheet shows which values differ and the reasons given. It does not show whether a change was right, or reasons the researcher did not give ([Trust model and privacy](../design/trust-model-and-privacy.md)).
- The sheet can contain answers of single participants, and copies remain after a withdrawal.
- Open: [ADR-0045](0045-what-a-reviewer-receives.md) (whether a reviewer receives the sheet with a part).

## Alternatives

None recorded.
