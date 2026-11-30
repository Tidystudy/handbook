# ADR-0040: Function names of the R package

- Status: proposed
- Date: 2026-11-29
- Applies to: R package
- Decides: Tim

## Context

The planned names `import`, `compare`, `fetch`, `verify` and `overlap` exist in popular R packages such as rio, waldo, testthat, DBI and assertr ([Architecture](../design/architecture.md)). rOpenSci recommends an `object_verb()` naming scheme. A review at rOpenSci is planned, and the names are fixed before the first release ([Roadmap](../README.md#roadmap)). The README must make sense to a master's student who works in SPSS (principle 10 in [Principles and constraints](../design/principles-and-constraints.md)). The name should sound helpful, not like monitoring ([ADR-0009](0009-name-the-project-tidystudy.md)).

## Options

1. **Keep the short verbs.** Easy to read. Loading the package hides functions of other packages, or the other way round.
2. **A common prefix.** For example `tidystudy_fetch()`. No collisions, but long names.
3. **`object_verb()` names.** For example `responses_fetch()`, `file_import()`, `data_compare()`, `part_share()`, `part_verify()`, `parts_overlap()`. Follows rOpenSci and groups functions by object. Names get longer and need care to stay plain.

## Proposed decision

`object_verb()` names, following rOpenSci. The examples in option 3 are a starting point, not the final list.

## Consequences

- No collisions with the packages named above.
- Autocomplete groups functions that act on parts.
- All handbook pages and the README must change their names when the list is fixed.
- Some names may read less naturally for SPSS users than short verbs.

## Needs before deciding

- Check the chosen names against CRAN for collisions.
- Show two or three name sets to master's students in the interviews and ask which ones they understand.
- Ask rOpenSci in the pre-submission inquiry whether the scheme fits their guide.
