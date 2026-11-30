# ADR-0005: Build the verifier as a separate Python program

- Status: accepted
- Date: 2026-11-29
- Applies to: verifier

## Context

A second, separately written implementation makes the check credible. Reviewers do not need R. In the simulation (not interviews), the journal reviewer worries about installing a package written by the authors ([Personas and use cases](../users/personas-and-use-cases.md)).

## Decision

The verifier is a separate program in Python. It checks a part or a record independently of the R package. It is part of the first version.

## Consequences

- Both programs implement the [record format](https://github.com/Tidystudy/spec/blob/main/record-format.md). Shared test vectors in the `spec` repository keep them in step.
- The verifier, the parts and the part identifier fall into the same step of the [roadmap](../README.md#roadmap). This is a listed risk ([Open points](open-points.md)).
- Decided since: two implementations against one specification, sharing only the test vectors, with no Merkle tree library ([ADR-0049](0049-two-implementations-one-specification.md)).

## Alternatives

- One shared core library, for example in Rust, used from R and Python. The verifier would then no longer be separate. Rejected in [ADR-0049](0049-two-implementations-one-specification.md). A core that only the R package and a later Python package share is open as [ADR-0058](0058-shared-compiled-core-for-a-later-python-package.md).
- A full Python package. Deferred until after the R package ([Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md)).
