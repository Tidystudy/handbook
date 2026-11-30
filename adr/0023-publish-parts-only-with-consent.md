# ADR-0023: Publish a part only if the consent covers it

- Status: accepted
- Date: 2026-11-29
- Applies to: project

## Context

Study data are often personal ([Principles and constraints](../design/principles-and-constraints.md)). A published file can hardly be removed after a withdrawal. On Zenodo, the owner can delete a file for 30 days. After that, deletion is possible only in justified cases through support ([Trust model and privacy](../design/trust-model-and-privacy.md)).

## Decision

The documentation mentions Zenodo with caution. A researcher publishes a part only if the consent covers it.

## Consequences

- Proposed: Tidystudy says so before `share()` writes a part meant for publication. Tidystudy cannot handle this without the user ([Expected issues](../users/expected-issues.md)).
- After a withdrawal, the researcher must also delete the participant in parts that were already shared ([Trust model and privacy](../design/trust-model-and-privacy.md)).
- Anyone who holds an earlier part with that case can still match its hashes.

## Alternatives

None recorded.
