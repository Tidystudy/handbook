# ADR-0016: On withdrawal, delete values and keep hashes

- Status: accepted
- Date: 2026-11-29
- Applies to: record format

## Context

Principle 8 says that a withdrawal must not break the record ([Principles and constraints](../design/principles-and-constraints.md)). If the hashes stay, the root hash and earlier timestamps stay valid.

## Decision

On withdrawal, `withdraw()` deletes the kind, the value and the random value of every cell of the case. The hashes stay ([record format](https://github.com/Tidystudy/spec/blob/main/record-format.md)).

## Consequences

- A hash can no longer be matched to an answer once no copy of its random value is left. Anyone who still holds an earlier part or a backup with that case can still match it ([Trust model and privacy](../design/trust-model-and-privacy.md)).
- The researcher must also delete the participant in the survey tool, in hand-made files, in backups and in shared parts. `withdraw()` lists the files it knows.
- Tidystudy does not claim that remaining hashes are anonymous.
- Withdrawals are counted, not justified. Someone can call an omission a withdrawal.
- `withdraw()` works on a case. Open: [ADR-0035](0035-participant-with-several-cases.md) (a participant with several cases).

## Alternatives

Checksums over whole files. Rejected: they break when a row is deleted ([Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md)).
