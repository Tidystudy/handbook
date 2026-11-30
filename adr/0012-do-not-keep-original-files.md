# ADR-0012: Do not keep original files by default

- Status: accepted
- Date: 2026-11-29
- Applies to: record format
- Decided: Tim, 2026-11-30

## Context

On a withdrawal, the participant would have to be removed from the original files and API responses too. That breaks checksums over whole files. Principle 8 says that a withdrawal must not break the record ([Principles and constraints](../design/principles-and-constraints.md)).

## Decision

Tidystudy does not keep the original file or API response by default. It keeps only the values in the raw store.

Whether Tidystudy offers to keep the original files as an option is still open ([Open points](open-points.md)).

## Consequences

- The record does not show what happened to the data before Tidystudy first saw them ([Trust model and privacy](../design/trust-model-and-privacy.md)).
- A file saved in Excel before `import()` is no longer raw. The proposed handling: the documentation says to import the untouched export ([Expected issues](../users/expected-issues.md)).

## Alternatives

Keeping the original files byte for byte. Deferred as a possible option ([Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md)).
