# ADR-0003: Keep everything in the project folder, with no service

- Status: accepted
- Date: 2026-11-29
- Applies to: project

## Context

Without a hosted service there are no running costs and no dependency on the team, and the data stay with the researcher. "No hosted service. No server, no account." is a constraint of the project ([Principles and constraints](../design/principles-and-constraints.md)).

## Decision

Tidystudy has no hosted service, no server and no account. Everything lives in the project folder, mainly in `.tidystudy/`. Access details for the survey are stored outside the project folder ([Architecture](../design/architecture.md)).

## Consequences

- Everything runs on the researcher's computer. Tidystudy makes honest work easy to show. It does not make fraud impossible. Someone can keep a second project folder and show only one, or cut off the end of the log ([Trust model and privacy](../design/trust-model-and-privacy.md)).
- Dating the record needs outside timestamp services (ADR-0015).
- Open: [ADR-0043](0043-simultaneous-fetches-on-a-group-drive.md) (two people fetch at the same time on a group drive) and [ADR-0044](0044-hidden-or-visible-project-folder.md) (whether `.tidystudy/` is hidden).

## Alternatives

From [Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md):

- A hosted service or witness service of its own. Rejected by the constraint.
- OSF as the place for daily hashes. Rejected: OSF projects become read-only in 2027.
