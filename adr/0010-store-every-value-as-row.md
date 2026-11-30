# ADR-0010: Store every value as its own row, as delivered

- Status: accepted
- Date: 2026-11-29
- Applies to: record format

## Context

One structure works for all sources. It is needed for one hash per value, for comparing fetches and for deleting single participants. It follows the statement model of OpenSanctions, which stores every value with source and time ([Evidence](../evidence.md)).

## Decision

The raw store holds one row per value with the fields case, variable, kind, value, source and first seen. The kind says whether the source delivered a text for the cell or nothing. The value is text, exactly as delivered, before any type conversion ([record format](https://github.com/Tidystudy/spec/blob/main/record-format.md)). A withdrawal deletes the kind, the value and the random value ([ADR-0016](0016-withdrawal-deletes-values-keeps-hashes.md)).

## Consequences

- If an answer changes between two fetches, both values are kept. [ADR-0032](0032-value-in-part-after-change.md) asks which value a part shows.
- "First seen" is the time of a fetch, not of the change. A questionnaire that changed and changed back between two fetches is not detected ([Expected issues](../users/expected-issues.md)).
- One row per value gets large for big studies. Open: [ADR-0033](0033-raw-store-file-type.md) (file type of the raw store) and [ADR-0034](0034-dense-series-such-as-sensor-data.md) (dense series such as sensor data).

## Alternatives

Tools that version whole files or tables (Git, DataLad, DVC, Dolt) were looked at. With them, deletion needs a history rewrite, and they give no proof for parts ([Evidence](../evidence.md)).
