# ADR-0033: File type of the raw store

- Status: proposed
- Date: 2026-11-29
- Applies to: record format
- Decides: Tim

## Context

The raw store holds one row per value with case, variable, value, source and first seen ([ADR-0010](0010-store-every-value-as-row.md)). Withdrawal deletes single values and their random values ([ADR-0016](0016-withdrawal-deletes-values-keeps-hashes.md)). The [principles](../design/principles-and-constraints.md) require an open format that stays readable without Tidystudy (principle 9) and no special requirements (principle 7). The Python verifier must read the same files ([ADR-0005](0005-separate-python-verifier.md)). One row per value gets large for big studies ([Expected issues](../users/expected-issues.md)).

## Options

1. **CSV.** Readable by everyone. Excel opens it and can damage dates, leading zeros and encodings, as the expected issues describe.
2. **JSON lines.** One value per line, text is kept exactly as delivered, readable in Python without extra packages. R needs `jsonlite` or a small reader of its own (to check). Larger than CSV.
3. **Parquet.** Small and fast. Needs an extra package in R and in Python, and is not readable in a text editor.

## Proposed decision

JSON lines, one file per fetch or import, if a size measurement on a large synthetic study shows acceptable sizes.

## Consequences

- Values stay text, exactly as delivered, which fits [ADR-0010](0010-store-every-value-as-row.md) and [ADR-0011](0011-types-and-labels-only-on-output.md).
- Excel does not open the files by default, which lowers the risk of hand edits.
- A withdrawal rewrites every file that contains the case.
- Large studies need more disk space than with Parquet.
- The [record format](https://github.com/Tidystudy/spec/blob/main/record-format.md) does not yet say where random values and hashes are stored. This ADR does not decide that.

## Needs before deciding

- Measure size and read time for a synthetic study, for example 2,000 cases, 300 variables and 10 fetches, in all three types.
- Check that JSON lines needs no package outside base R for reading and writing.
