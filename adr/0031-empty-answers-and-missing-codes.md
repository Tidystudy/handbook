# ADR-0031: Every cell a fetch delivers gets a leaf, including empty answers and missing codes

- Status: accepted
- Date: 2026-11-29
- Applies to: record format
- Decided: Tim, 2026-11-29

## Context

Three situations look alike after type conversion but differ in what was delivered:

- **Empty string delivered.** The source gives the text `""`. An empty CSV field is this case.
- **Variable not delivered for a case.** The fetch gives other cases this variable but not this case, for example a JSON response without the key or with `null`.
- **Missing code delivered.** The source gives `-99`. This is text like any other. Its meaning comes from the codebook and applies only to the returned data frame (ADR-0011).

`tree.json` may be in Git (ADR-0018), and a part reveals leaf positions and the tree size. If some cells of a first fetch get no leaf, leaf counts per case and per fetch show the pattern of missing answers ([Trust model and privacy](../design/trust-model-and-privacy.md)).

## Options

1. **A leaf for every delivered cell.** A fetch defines a grid: every case it delivers times every variable it delivers. Cost: size. 500 cases and 300 variables give 150,000 leaves at the first fetch, and branched questionnaires leave many empty.
2. **A leaf only for non-empty text.** Cost: counts and positions leak which answers are missing, and empty and "not delivered" can no longer be told apart.
3. **A leaf for every variable in the questionnaire.** Cost: `import()` has no questionnaire structure.

## Decision

Option 1, with the value kind byte of [ADR-0029](0029-encoding-and-domain-separation.md).

- Empty string delivered: kind `0x01`, length 0.
- Variable not delivered for a case, or JSON `null`: kind `0x00`, no value bytes.
- Missing code such as `-99`: kind `0x01`, text `-99`. Tidystudy does not interpret it.
- A case that a fetch does not deliver at all gets no leaf in that fetch.
- A later fetch adds a leaf for a cell only if its kind or text differs from the last recorded one ([ADR-0032](0032-value-in-part-after-change.md)).

## Consequences

- At the first fetch of a case, the tree reveals only the number of cases and variables. Later fetches reveal how many cells changed, and the leaf positions show near which cases.
- Readers must not turn empty fields into `NA`. In R, read every column as text with `na.strings = character(0)`.
- An answer that goes from empty to filled adds a leaf, like any changed value.
- `null` and a missing key give the same leaf. If a source uses them with different meanings, a new kind byte is needed.
- The size cost lands on [ADR-0033](0033-raw-store-file-type.md) (file type of the raw store) and [ADR-0034](0034-dense-series-such-as-sensor-data.md) (dense series).
