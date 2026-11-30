# ADR-0034: Handling of dense series such as sensor data

- Status: proposed
- Date: 2026-11-29
- Applies to: record format
- Decides: Tim

## Context

Tidystudy stores one hash per value ([ADR-0010](0010-store-every-value-as-row.md), [ADR-0013](0013-hash-per-value-in-merkle-tree.md)). A wearable can deliver millions of values per participant, so one hash per value does not fit. Naming apps and wearables as sources was rejected for the prototype ([Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md)). The project that Tidystudy started from combines a survey, a diary app and a wearable ([Personas and use cases](../users/personas-and-use-cases.md)). [ADR-0002](0002-build-one-small-component.md) asks for one small component.

## Options

1. **Out of scope for the first version.** `import()` refuses or warns on very large files. Wearable data stay outside the record.
2. **Treat a file as one value.** One hash for the whole file. Withdrawal works only if each file holds one participant, and a part cannot select single values from it.
3. **One value per block, such as one participant and one day.** Keeps withdrawal per participant. Needs a block rule per data type and a new leaf type in the format.

## Proposed decision

Dense series are out of scope for the first version, and the documentation states this limit. Option 2 is the candidate for a later stage.

## Consequences

- The record format stays simple for the prototype.
- A study with a survey, a diary app and a wearable gets a record for survey and diary data only.
- The README must not suggest support for sensor data.

## Needs before deciding

- Ask in the interviews how many target studies use sensor data. The current estimate rests on one project and the simulation (not interviews).
- Measure from which number of values per case the raw store becomes too large. See [ADR-0033](0033-raw-store-file-type.md).
