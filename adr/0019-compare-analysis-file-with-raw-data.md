# ADR-0019: Compare the analysis file with the raw data, value by value

- Status: accepted
- Date: 2026-11-29
- Applies to: R package

## Context

Cleaning happens in many tools and many ways. The result can always be compared. In the simulation (not interviews), the comparison report ranked first of five variants, with a mean rank of 1.9. This finding led to this decision ([Personas and use cases](../users/personas-and-use-cases.md)). Principle 3 says that the workflow stays ([Principles and constraints](../design/principles-and-constraints.md)).

## Decision

`compare()` checks the analysis file (R data frame, .sav, .xlsx, .csv) against the raw data, value by value. It lists differences that the corrections list does not explain ([Architecture](../design/architecture.md)).

## Consequences

- Values that differ only in form need the codebook.
- If the case number was removed during cleaning, rows cannot be matched ([Expected issues](../users/expected-issues.md)).
- For now, `compare()` expects one row per case and the original variable names.
- Open: [ADR-0037](0037-comparison-of-reshaped-and-renamed-variables.md) (reshaped, renamed or derived variables) and [ADR-0039](0039-differences-that-count-as-form-only.md) (form only).

## Alternatives

- daff and diffdf compare two tables, but have no source, no reasons and no record ([Evidence](../evidence.md)).
- In the simulation (not interviews), the other variants ranked lower: R function at fetch, extension in the survey tool, workbook, local app.
