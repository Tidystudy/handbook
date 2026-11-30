# ADR-0055: Give the root hash to a third party

- Status: proposed
- Date: 2026-11-30
- Applies to: R package
- Decides: Tim

## Context

The researcher keeps the record. A researcher can keep several records, or start a new one from changed data, and show one of them. Each can have its own timestamps, so a timestamp does not tell a reader which record is the one of the study ([Trust model and privacy](../design/trust-model-and-privacy.md)).

This changes once someone else holds a root hash. Every later state must contain that tree as its beginning, and a verifier can check this from a part ([ADR-0028](0028-relation-of-later-root-hash-to-earlier.md)).

[ADR-0014](0014-append-only-log-links-root-hashes.md) writes the DOI of the preregistration into the log. That link points the wrong way. The researcher writes the log, so the entry shows only that the researcher knew the DOI.

A preregistration that is written before the collection cannot contain a root hash of data, because there are no data yet. The earliest useful moment is the first fetch.

## Options

1. **Nothing.** The documentation states the limit. No extra step.
2. **The root hash in the preregistration or in an amendment to it.** The registry holds it with its own date. It fits a step that researchers already know. Not every registry allows an amendment.
3. **A public deposit, for example on Zenodo.** It gives a DOI and a date. It is one more public object with the researcher's name.
4. **A transparency log.** It gives the strongest proof. It adds a second kind of outside service next to the timestamp services, and it is unclear how a researcher could submit to one without an account ([ADR-0003](0003-no-hosted-service.md)).

## Proposed decision

Options 2 and 3, as an offer and not as a duty. An optional function prints the current root hash and the tree size as one line. The researcher puts this line where a third party holds it: into the preregistration, into an amendment, or into a deposit. The researcher then records the place, for example a DOI, in the log.

The sheet states from which date a third party held a root hash, with the place, so that a reader can look it up. Tidystudy does not check the place itself.

## Consequences

- The record binds from that date. What happened before stays the researcher's word.
- A part can name the root hash that the third party holds as an earlier state. The verifier then checks that the part continues it.
- The step is optional (principle 2). Without it, the sheet names no such date, in neutral words (principle 5).
- The line contains a hash and a number. It contains no answers.
- The log entry "preregistration" in [Architecture](../design/architecture.md) changes its meaning: it names the place that holds a root hash.

## Needs before deciding

- Check which registries accept an amendment or an update after registration. Not checked yet.
- Ask in the interviews at which moment researchers would do this step: at the first fetch, at the end of the collection, or at submission.
- Choose the name of the function with [ADR-0040](0040-function-names.md).
