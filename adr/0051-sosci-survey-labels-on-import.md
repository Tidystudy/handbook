# ADR-0051: SoSci Survey labels on import

- Status: proposed
- Date: 2026-11-29
- Applies to: R package
- Decides: Tim

## Context

`import()` reads exported files from tools other than LimeSurvey, including SoSci Survey ([ADR-0006](0006-fetch-limesurvey-import-others.md)). SoSci Survey keeps its labels in an R script that comes with the export, not in the CSV. Labels are applied only to the returned data frame, never to the raw store ([ADR-0011](0011-types-and-labels-only-on-output.md)). Without labels there is no codebook ([ADR-0039](0039-differences-that-count-as-form-only.md)). In the simulation (not interviews), the doctoral researcher persona uses SoSci Survey.

## Options

1. **CSV only.** `import()` ignores the R script. Values are imported, but code and label differences cannot be told apart.
2. **Run the R script.** Labels are applied exactly as SoSci Survey intends, but code from a file runs.
3. **Read the labels from the script without running it.** `import()` takes the script as an optional second file and reads only the label definitions. It breaks if SoSci Survey changes the script form.

## Proposed decision

Option 3. `import()` accepts the SoSci Survey script as an optional label file and reads it without running it; the raw store stays unchanged.

## Consequences

- SoSci Survey users get labels and a codebook for the comparison.
- No code from an export runs inside Tidystudy.
- Tidystudy must follow changes in the script form.

## Needs before deciding

- Check the SoSci Survey documentation for the form of the label script and whether other export types, such as SPSS, carry the labels in the file. Not checked yet.
- Collect real SoSci Survey exports from trial studies.
