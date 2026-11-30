# ADR-0044: Hidden or visible Tidystudy folder

- Status: proposed
- Date: 2026-11-29
- Applies to: project
- Decides: Tim

## Context

The planned folder `.tidystudy/` holds the raw store, the Merkle tree, the log and the timestamps ([Architecture](../design/architecture.md)). Hidden folders get lost when people copy a project ([Expected issues](../users/expected-issues.md)). Without the folder, the record is gone. Everything lives in the project folder ([ADR-0003](0003-no-hosted-service.md)), and the data must stay readable without Tidystudy (principle 9 in [Principles and constraints](../design/principles-and-constraints.md)). A hand edit in `raw/` breaks hashes, so the folder should not invite editing.

## Options

1. **Keep `.tidystudy/` hidden and check it on every call.** Clean project folder. Copies can still lose it; the check finds this only later.
2. **A visible folder `tidystudy/`.** Copies keep it. Users see it and may open, move or edit files in it.
3. **A visible folder with a short text file inside.** The file explains what the folder holds, that it contains answers, and that it must not be edited by hand.

## Proposed decision

Option 3, a visible folder `tidystudy/` with an explaining text file, and the completeness check on every call from option 1.

## Consequences

- Copying a project keeps the record.
- Users see one more folder in their project.
- The risk of hand edits rises; read-only files, as proposed in the expected issues, reduce it.
- The handbook pages and examples must change the folder name.

## Needs before deciding

- Check which systems and tools hide dot folders, and which copy tools skip them. This is not yet checked.
- Check that a visible folder fits CRAN rules for examples, which must write only to temporary folders.
