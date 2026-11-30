# ADR-0022: Share parts with a proof and verify them

- Status: accepted
- Date: 2026-11-29
- Applies to: R package

## Context

The project started from this need: open a study step by step, one part per paper, and do not publish all data at once, because follow-up papers are planned ([Personas and use cases](../users/personas-and-use-cases.md)). Several reviewers see different parts of the same raw data.

## Decision

`share()` writes a part with its proof. `verify()` checks it. The check ends with a part identifier line that reviewers can quote. `overlap()` compares two parts ([Architecture](../design/architecture.md)).

## Consequences

- A part holds raw values, not cleaned ones. It stays valid against the root hash it was made with ([record format](https://github.com/Tidystudy/spec/blob/main/record-format.md)).
- The check shows that a part belongs to the recorded raw data. It does not show that real people gave the answers, or that the part is complete ([Trust model and privacy](../design/trust-model-and-privacy.md)).
- Whoever holds two parts can join them case by case.
- Open: [ADR-0032](0032-value-in-part-after-change.md), [ADR-0040](0040-function-names.md) and [ADR-0045](0045-what-a-reviewer-receives.md).

## Alternatives

From [Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md):

- Signatures by reviewers with keys linked from their ORCID record. Deferred: it conflicts with anonymous review.
- A verification page in the browser. Rejected as weak.
