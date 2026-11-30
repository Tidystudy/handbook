# ADR-0037: Comparison of reshaped, renamed or derived variables

- Status: proposed
- Date: 2026-11-29
- Applies to: R package
- Decides: Tim

## Context

`compare()` checks the analysis file against the raw data, value by value ([ADR-0019](0019-compare-analysis-file-with-raw-data.md)). For now it expects one row per case and the original variable names ([Expected issues](../users/expected-issues.md)). Researchers clean in their own way (principle 3 in [Principles and constraints](../design/principles-and-constraints.md)), so analysis files are often reshaped from wide to long or have renamed variables. The expected issues advise to recode into a new variable, so that nothing differs.

## Options

1. **Keep the requirement.** One row per case and original names. Rows and variables that cannot be matched are listed. Many real analysis files do not match.
2. **A rename mapping.** The user gives pairs of new and original names, as an argument or in a small table. Reshaped files are still not supported.
3. **Full mapping with reshaping.** The user states key columns and how long data map to cases. Covers more files, but costs much more effort and is harder to explain.

## Proposed decision

For the first version, option 2. Derived variables that have no original are listed as "not in raw data" and do not count as differences.

## Consequences

- Renamed variables, a common case, work with little effort.
- Reshaped files still fail; the sheet lists what could not be matched.
- New variables never appear as unexplained differences, which supports the advice to recode into new variables.
- The rename mapping must be logged with the comparison, or a reviewer cannot follow the match.

## Needs before deciding

- Count in the trial studies how often analysis files are reshaped or renamed.
- Check whether the questionnaire from LimeSurvey gives enough information to suggest renames.
