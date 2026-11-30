# ADR-0011: Apply types and labels only to the returned data frame

- Status: accepted
- Date: 2026-11-29
- Applies to: R package

## Context

The raw store must not depend on interpretation. It keeps every value as text, exactly as delivered (ADR-0010). `fetch()` and `import()` return a data frame for the analysis ([Architecture](../design/architecture.md)).

## Decision

Tidystudy applies types and labels only to the data frame that `fetch()` or `import()` returns. The raw store stays untyped.

## Consequences

- A comparison sees values that differ only in form, for example 19 and 19.0, a code and its label, or date formats. The proposed handling brings both sides into one form per type, using the codebook, and reports "form only" separately ([Expected issues](../users/expected-issues.md)).
- Open: [ADR-0039](0039-differences-that-count-as-form-only.md) (which differences count as form only) and [ADR-0051](0051-sosci-survey-labels-on-import.md) (SoSci Survey keeps its labels in an R script, not in the CSV).

## Alternatives

None recorded.
