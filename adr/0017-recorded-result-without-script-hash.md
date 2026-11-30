# ADR-0017: Record results without hashing scripts outside Git

- Status: accepted
- Date: 2026-11-29
- Applies to: record format

## Context

A hash of a script that is later overwritten cannot be checked. Keeping copies of scripts would rebuild version control. Git is optional (ADR-0007).

## Decision

A recorded result logs the raw data state, the hash of the result file and, if the project uses Git, the commit. `record()` writes it to the log ([Architecture](../design/architecture.md)). Without Git, scripts are not hashed.

## Consequences

- The record shows which raw data, and with Git which commit, a result was recorded with. It does not show that the scripts produced that result ([Trust model and privacy](../design/trust-model-and-privacy.md)).
- Open: [ADR-0046](0046-record-for-figures.md) (figure files are rarely reproduced byte for byte).

## Alternatives

From [Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md):

- Hashing scripts when Git is not used. Rejected for the reason above.
- Logging every analysis step in R. Rejected: tracking script changes is the job of Git, and it feels like surveillance.
