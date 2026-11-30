# ADR-0004: Build the R package first, Python later

- Status: accepted
- Date: 2026-11-29
- Applies to: project

## Context

Many target users analyse in R. The record format does not depend on a language. It is a specification that both programs implement ([Architecture](../design/architecture.md)).

## Decision

The first implementation is the R package `tidystudy`. A Python package comes later.

## Consequences

- Researchers who clean in SPSS or Excel still call Tidystudy from R. `compare()` reads .sav, .xlsx and .csv files, so their workflow stays ([Architecture](../design/architecture.md); [Principles and constraints](../design/principles-and-constraints.md), principle 3).
- The package must follow CRAN rules ([Expected issues](../users/expected-issues.md)).
- Several planned function names collide with popular R packages. Open as [ADR-0040](0040-function-names.md).
- Decided since: version 1 has two implementations that share only the test vectors ([ADR-0049](0049-two-implementations-one-specification.md)). A shared core for a later Python package is open as [ADR-0058](0058-shared-compiled-core-for-a-later-python-package.md).

## Alternatives

From [Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md):

- A package for Python. Deferred until after the R package. The Python verifier comes first (ADR-0005).
- An interface for people who do not use R. Deferred.
- A shared core in another language, for example Rust. Not for version 1 (ADR-0049). Open for the long term (ADR-0058).
