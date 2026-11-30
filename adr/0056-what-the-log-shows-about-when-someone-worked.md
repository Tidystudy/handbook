# ADR-0056: What the log shows about when someone worked

- Status: proposed
- Date: 2026-11-30
- Applies to: record format
- Decides: Tim

## Context

Principle 4 says that Tidystudy does not track people, and a constraint says that the tool must not feel like surveillance ([Principles and constraints](../design/principles-and-constraints.md)).

The log holds the time of each entry ([ADR-0014](0014-append-only-log-links-root-hashes.md)). After each entry, Tidystudy asks for a timestamp, and the token holds the time of the request ([ADR-0015](0015-timestamp-the-latest-log-entry.md)). A fetch runs when someone analyses (assumed from simulated workflows, not interviews), and every comparison is an entry. Whoever reads the log, for example a supervisor after a handover, sees on which days and at which hours someone worked, and how often the analysis file was compared.

The log is append-only and may be committed to Git ([ADR-0018](0018-keep-answers-out-of-git.md)). An entry cannot be removed later.

## Options

1. **Timestamp every entry at once.** This is the plan today. Each entry gets the earliest possible proof. The log shows every call with its hour.
2. **Timestamp at most once a day, and at milestones.** Entries hold the date, not the hour. Tidystudy asks for a token for the first entry of a day and at milestones: the first fetch, a withdrawal, a shared part, a recorded result. The next token covers the other entries.
3. **Do not log a comparison unless the researcher records a result.** `compare()` still reports the differences. The log gets an entry only when the researcher records a result ([ADR-0017](0017-recorded-result-without-script-hash.md)).

## Proposed decision

Options 2 and 3 together. The log then shows on which days the data changed and which results the researcher chose to record. It does not show each call.

## Consequences

- A later timestamp proves a later time. A change that a second fetch on the same day finds is dated by the next token, which can be a day or more later. For the dates that matter in a paper, this is precise enough. A researcher who needs an earlier proof can ask for a token at any time.
- A token still holds the hour of its request. With one token a day, the record shows the hour of the first call of a day, not of every call.
- The log no longer shows how often the analysis file was compared. A reader also cannot see that a comparison ran before a recorded result.
- If accepted, [ADR-0014](0014-append-only-log-links-root-hashes.md) and [ADR-0015](0015-timestamp-the-latest-log-entry.md) change: comparisons are not logged on their own, and not every entry is timestamped at once.
- Each request for a token also shows the timestamp service that this computer is in use. Fewer requests show less ([ADR-0048](0048-timestamp-services-and-renewal.md)).

## Needs before deciding

- Ask in the interviews what doctoral researchers and supervisors expect to see after a handover (UC-7).
- Decide [ADR-0042](0042-person-names-in-log-entries.md) together with this record. Both decide what the log says about people.
- Define the log in the specification. Version 0 does not define it yet.
