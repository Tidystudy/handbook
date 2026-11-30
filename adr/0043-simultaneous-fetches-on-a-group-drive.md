# ADR-0043: Simultaneous fetches on a group drive

- Status: proposed
- Date: 2026-11-29
- Applies to: R package
- Decides: Tim

## Context

Everything lives in the project folder ([ADR-0003](0003-no-hosted-service.md)), often on a group drive. Two people can fetch at the same time, or a sync tool can create a conflict copy of `log.jsonl` ([Expected issues](../users/expected-issues.md)). The log is append-only and each entry contains the hash of the entry before ([ADR-0014](0014-append-only-log-links-root-hashes.md)), so two entries written in parallel split the chain. Git is optional ([ADR-0007](0007-git-is-optional.md)) and cannot be used to merge.

## Options

1. **A lock file.** A call writes a lock into `.tidystudy/` and removes it at the end. Simple. Sync tools can deliver the lock late, and a crash leaves a stale lock.
2. **Merge entries by their hashes.** Parallel entries are joined later. The log becomes a tree of branches, which makes the format and the verifier more complex.
3. **Detect and stop.** Before each write, Tidystudy checks for conflict copies and for a changed last entry, and stops with a clear message.

## Proposed decision

A lock file plus detection; Tidystudy stops with an explanation when it finds a conflict copy or a lock, and does not merge.

## Consequences

- The log stays one chain, and the format stays simple.
- A user sometimes has to wait, or remove a stale lock by hand with an explained command.
- Conflicts on sync drives are found, not solved; a person must pick the right copy.

## Needs before deciding

- Test the lock with the sync tools that target users have, for example OneDrive, Nextcloud and network drives. Their behaviour is not checked.
- Ask in the interviews how groups share project folders today.
