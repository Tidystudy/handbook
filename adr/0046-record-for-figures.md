# ADR-0046: Usefulness of recorded results for figures

- Status: proposed
- Date: 2026-11-29
- Applies to: R package
- Decides: Tim

## Context

`record()` logs the hash of a result file with the raw data state and, if Git is used, the commit ([ADR-0017](0017-recorded-result-without-script-hash.md)). A hash matches only a file that is identical byte for byte. Figure files are rarely reproduced byte for byte, because drawing tools can write dates, fonts or versions into them. The documentation names the limits (principle 6 in [Principles and constraints](../design/principles-and-constraints.md)).

## Options

1. **Keep `record()` for any file and document the limit.** A recorded result for a figure shows that this file existed with this raw data state. It does not show that a rerun gives the same file.
2. **Record the data behind a figure.** The documentation recommends recording a table of the plotted numbers, which can be reproduced exactly.
3. **Leave figures out.** `record()` accepts only tables and text results. Fewer false hopes, but users lose a simple step.

## Proposed decision

Options 1 and 2 together. `record()` accepts any file, and the documentation recommends recording the numbers behind a figure as a table.

## Consequences

- No extra code; the change is in the documentation and in the message `record()` prints.
- Users who record only an image get a weaker recorded result, and the documentation says so.
- Recording a table of plotted numbers adds one line to the analysis script.

## Needs before deciding

- Test how often common R plotting tools write identical files twice in a row.
- Ask in the interviews which results researchers would record at all.
