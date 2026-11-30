# ADR-0058: A shared compiled core for a later Python package

- Status: proposed
- Date: 2026-11-30
- Source: section moved out of [ADR-0049](0049-two-implementations-one-specification.md)
- Applies to: record format, R package
- Decides: Tim

## Context

For version 1, the record format has two implementations: one in pure R inside the R package and one in pure Python inside the verifier. They share only the test vectors ([ADR-0049](0049-two-implementations-one-specification.md)). A full Python package for researchers may come after the R package ([ADR-0004](0004-r-package-first.md)). It would need the record format too, which would make a third implementation.

The question is whether the R package and a later Python package should then share one compiled core instead. This is an architecture decision for the long term. It does not change version 1.

The verifier is not part of this question. [ADR-0005](0005-separate-python-verifier.md) requires a second, separately written implementation. A core shared by the R package and a later Python package does not conflict with that, as long as the verifier stays a small program of its own that does not use the core.

## Options

1. **No shared core.** The R package stays pure R. A later Python package implements the specification in Python, separately from the R package. Every implementation passes the same test vectors.
2. **A shared core in Rust.** The record format lives in one compiled library. The R package becomes a wrapper around it, and a later Python package uses the same core. [ADR-0049](0049-two-implementations-one-specification.md) lists the cost of Rust on CRAN and in Python packaging under its alternatives and evidence.
3. **A shared core in C++.** The same structure as option 2, in a language that CRAN and Rtools support without an extra toolchain.

## Proposed decision

Decide later. If a shared core is built, Rust is the more likely language than C++. Until the decision, the R package keeps the record format in a small set of internal functions without file or network access, so that a compiled core can replace them later without touching the rest.

## Consequences

- A shared core needs its own repository, a build for Windows, macOS and Linux, and CI for all three. That cost is the reason to wait.
- If a core arrives, it provides the hash and the random bytes, and the R package drops `openssl` ([ADR-0054](0054-hashing-and-random-bytes-in-r.md)).
- The verifier stays separate in every option.

## When to decide

Take up this question when a Python package for researchers is planned, or when one of the revisit conditions of [ADR-0049](0049-two-implementations-one-specification.md) holds:

- Pure R needs more than about 30 seconds to hash and build the tree for 500,000 leaves on a normal laptop, and a small C routine inside the R package does not fix it.
- The R and Python code disagree in a released version even though both pass the test vectors.
- A third implementation becomes necessary, for example a verifier that runs in a web browser.
- A maintainer with Rust experience joins and the CRAN Rust rules have stayed stable for a year.

## Needs before deciding

- Find a maintainer with experience in the chosen language.
- Check the CRAN rules for Rust again. [ADR-0049](0049-two-implementations-one-specification.md) records them as of 29 November 2026.
