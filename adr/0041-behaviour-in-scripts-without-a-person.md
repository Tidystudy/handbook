# ADR-0041: Behaviour in scripts that run without a person

- Status: proposed
- Date: 2026-11-29
- Applies to: R package
- Decides: Tim

## Context

Scripts often run without a person, for example when a Quarto document is rendered. CRAN allows prompts only in interactive sessions ([Expected issues](../users/expected-issues.md)). Recording runs inside calls the researcher makes anyway (principle 2), and "not explained" is a list to look at, not an accusation (principle 5, [Principles and constraints](../design/principles-and-constraints.md)). A fetch works offline, and a missing timestamp is requested later ([Expected issues](../users/expected-issues.md)).

## Options

1. **Never prompt, record and continue.** Changes are marked "not yet explained". The script finishes; a short message gives the count. Unexplained changes can go unnoticed.
2. **Stop with an error.** The script fails while changes are unexplained. Safe, but it breaks rendering and reads as control.
3. **Option 1 with an opt-in strict mode.** An argument makes `compare()` stop on unexplained differences, for example in automatic checks before submission.

## Proposed decision

Option 3. Tidystudy never prompts outside interactive sessions, records the changes as "not yet explained", and stops only when the user asks for it.

## Consequences

- Quarto and scheduled scripts keep working.
- The record is complete even when nobody answers.
- Unexplained changes collect until the researcher looks at the sheet.
- The handbook uses both "not explained" and "not yet explained". One term must be chosen.

## Needs before deciding

- Check the current CRAN policy on prompts and on messages in non-interactive sessions.
- Decide the single term for unexplained changes and add it to the [glossary](../glossary.md).
