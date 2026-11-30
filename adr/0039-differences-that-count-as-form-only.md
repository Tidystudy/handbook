# ADR-0039: Differences that count as form only

- Status: proposed
- Date: 2026-11-29
- Applies to: R package
- Decides: Tim

## Context

After Excel or SPSS, values can differ in form: 19 and 19.0, a code and its label, date formats. The expected handling is to bring both sides into one form per type and to report "form only" separately, never as a change ([Expected issues](../users/expected-issues.md)). An experiment found 300 form-only changes without a false alarm and 300 real changes ([Evidence](../evidence.md)). It used synthetic data and is unreviewed. The raw store keeps values before any type conversion ([ADR-0010](0010-store-every-value-as-row.md), [ADR-0011](0011-types-and-labels-only-on-output.md)).

## Options

1. **Codebook only.** Form-only rules apply only when a codebook exists, for example the questionnaire from a fetch. Without a codebook, every difference counts.
2. **A fixed safe set plus the codebook.** Some rules need no codebook: equal numbers in different notation, surrounding spaces. Labels and dates need the codebook.
3. **Rules set by the user.** The user states formats, such as a date format, in the corrections list. Flexible, but one more thing to learn.

## Proposed decision

Option 2. Without a codebook, label and date differences are listed as "possibly form only" in a separate section, not as changes and not as form only.

## Consequences

- Fetched data get the full rules, because the questionnaire acts as the codebook.
- Imported data without labels leave more items to check.
- A date like 01/02 stays ambiguous without a codebook and is never treated as form only.
- The safe rules must be specified so the verifier applies them too.

## Needs before deciding

- Repeat the form experiment with reviewed scripts and with real exports from SPSS and Excel.
- Check which codebook information LimeSurvey delivers through `get_fieldmap`.
