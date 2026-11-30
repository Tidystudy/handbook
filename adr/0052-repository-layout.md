# ADR-0052: Separate repositories, created when they have content

- Status: accepted
- Date: 2026-11-29
- Applies to: project
- Decided: Tim, 2026-11-30

## Context

The project needs a home for the R package, the verifier, the record format, the documentation and the experiments. The GitHub organisation `Tidystudy` exists. The names `tidystudy` (CRAN, PyPI, crates.io) and `tidystudy-verify` (PyPI) are free (checked on 29 November 2026).

Three facts shape the layout:

- The verifier must stay independent of the R package ([ADR-0005](0005-separate-python-verifier.md)).
- The record format is the contract between both programs. It needs its own version.
- One or two people maintain everything. Every repository adds settings, CI and an issue tracker.

## Options

1. **One repository per part**: `tidystudy-r`, `tidystudy-python`, `spec`, `handbook`, `experiments`.
2. **One repository** with folders `r/`, `python/`, `spec/`, `docs/`. A change to the format, the test vectors and both programs is one commit. But the verifier no longer looks independent, the format has no version of its own, and an R package in a subfolder is unusual for CRAN users and for an rOpenSci review (the rOpenSci guide states no rule on this; checked on 29 November 2026).
3. **Three repositories**: `tidystudy-r`, `tidystudy-python`, and one for `spec` plus `handbook`. Fewer places, but the format then shares a version history with prose that changes daily.

## Decision

Option 1, with three rules.

1. **Create a repository when it has content.** No empty repositories. `spec`, `tidystudy-r`, `handbook` and `experiments` exist. `tidystudy-python` is created when it has content: a skeleton, CI and the first failing test against a test vector.
2. **The verifier stays one small package.** `tidystudy-python` holds the verifier only, published as `tidystudy-verify`. If a full Python package comes later, it is a separate package that depends on the verifier. Reviewers install only the verifier.
3. **One ADR log, in `handbook`.** Each ADR states what it applies to. The other repositories link to it. Split the log only if people outside the project start to implement the format.

Two more repositories hold no part of the product. `.github` holds the profile page of the organisation.

`spec` holds the specification, the test vectors and the tools that generate and check them. Each code repository keeps a copy of the test vectors of one `spec` release, with its hash, and CI checks the copy. No Git submodules: an R package must build from its own folder.

## Consequences

- A format change touches three repositories in a fixed order: `spec` release, then both code repositories update their copy of the vectors. This is slower than one commit. It also makes every format change visible and versioned.
- A visitor sees real content in every repository.
- One ADR log means one place to look. ADRs about the R package are not next to its code.
- `experiments` is archived once the first code repository has a passing end-to-end test.
- When rOpenSci accepts the R package, it moves to the `ropensci` organisation under the package name. The repository name `tidystudy-r` is then gone.

