# ADR-0038: Rules that the corrections list can express

- Status: proposed
- Date: 2026-11-29
- Applies to: R package
- Decides: Tim

## Context

Reasons for differences live in the corrections list, as single rows or as rules ([ADR-0020](0020-reasons-in-the-corrections-list.md)). The list may be edited in Excel with German regional settings ([Expected issues](../users/expected-issues.md)). Two kinds of rules are needed: rules across variables, such as missing codes turned into NA in 200 variables, and rules for cases, such as all cases with an unfinished questionnaire. The only work Tidystudy adds is giving reasons (principle 2 in [Principles and constraints](../design/principles-and-constraints.md)).

## Options

1. **Single rows only.** Each difference gets its own row. Simple, but 200 variables with missing codes give thousands of rows.
2. **A small fixed set of rule types.** For example: a value mapping for a list or pattern of variables, and a case rule based on one raw variable. Covers the known needs; new needs require a new rule type.
3. **R expressions in the table.** Very flexible. It puts code into a table, the Python verifier cannot read it, and an expression from a shared file would run code.

## Proposed decision

Single rows plus a small fixed set of rule types for variables and for cases, with no code in the table.

## Consequences

- The Python verifier can apply the same rules.
- The format of the corrections list must be specified like the record format.
- Rare needs fall back to single rows.
- A broad rule can hide a real change. The sheet shows how many differences each rule explains.

## Needs before deciding

- Collect real cleaning steps from the trial studies and check which ones the rule types cover.
- Test that the rule syntax survives editing in Excel with German regional settings (separator, minus sign, encoding).
