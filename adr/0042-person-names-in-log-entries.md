# ADR-0042: Person names in log entries

- Status: proposed
- Date: 2026-11-29
- Applies to: record format
- Decides: Tim

## Context

A name in a log entry helps at a handover, such as UC-7, where a supervisor takes over a project ([Personas and use cases](../users/personas-and-use-cases.md)). It conflicts with principle 4: Tidystudy records data, not people ([Principles and constraints](../design/principles-and-constraints.md)). The tool must not feel like surveillance. The log is append-only, each entry contains the hash of the entry before ([ADR-0014](0014-append-only-log-links-root-hashes.md)), and the log may be committed to Git ([ADR-0018](0018-keep-answers-out-of-git.md)). In the simulation (not interviews), supervisors worried about a tool that reads as control.

## Options

1. **No names.** Fits principle 4. A handover shows what happened to the data, not who did it.
2. **An optional free-text note.** The user may add a note to an entry, such as "handover to the new doctoral researcher". Tidystudy never fills it in.
3. **The name of the system user, added automatically.** Useful for handovers. It tracks people without asking, and a name in an append-only, timestamped log cannot be deleted without breaking the chain.

## Proposed decision

Option 2. Log entries contain no name by default, and Tidystudy never reads the system user; users may write a free-text note.

## Consequences

- Principle 4 holds for everything Tidystudy writes on its own.
- Handovers can be documented in the user's own words.
- The documentation must warn that a note, like any log entry, cannot be removed later. Users should not write names of others.
- Supervisors get less detail than with automatic names.

## Needs before deciding

- Ask supervisors and doctoral researchers in the interviews what they need at a handover.
- Include the free-text note in the privacy analysis that comes before the first trial ([Roadmap](../README.md#roadmap)).
