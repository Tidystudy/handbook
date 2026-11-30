# ADR-0018: Keep the raw store and corrections list out of Git

- Status: accepted
- Date: 2026-11-29
- Applies to: project

## Context

`raw/` and `corrections.csv` contain answers. A participant cannot be deleted from a Git history without rewriting it. A test confirmed this; the script was not kept ([Evidence](../evidence.md)). The Merkle tree and the log contain no answers ([Architecture](../design/architecture.md)).

## Decision

The tree and the log may be committed to Git. The raw store (`raw/`) and the corrections list (`corrections.csv`) stay out of Git.

## Consequences

- The sheet can also contain answers of single participants ([Trust model and privacy](../design/trust-model-and-privacy.md)). The decision does not say whether it stays out of Git.
- Git stays optional (ADR-0007).

## Alternatives

Tools that version whole files or tables, such as Git, DataLad, DVC and Dolt, were looked at for the data. Deletion needs a history rewrite, and they give no proof for parts ([Evidence](../evidence.md)).
