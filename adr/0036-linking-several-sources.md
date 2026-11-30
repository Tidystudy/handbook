# ADR-0036: Linking several sources in one project

- Status: proposed
- Date: 2026-11-29
- Applies to: R package
- Decides: Tim

## Context

Each row stores its source ([ADR-0010](0010-store-every-value-as-row.md)). Studies with a survey and a diary app link sources through a participant code that people type by hand, often with errors. The project that Tidystudy started from has three sources, and Tidystudy covers this need only partly ([Personas and use cases](../users/personas-and-use-cases.md)). Tidystudy must not decide on its own what belongs together.

## Options

1. **Exact match on a named key.** Tidystudy links cases with the same participant code and lists codes that appear in only one source. Typing errors stay unlinked until the user fixes them.
2. **Fuzzy match with suggestions.** Tidystudy suggests likely pairs, such as codes that differ by one character. Wrong suggestions can link two people.
3. **A linking table edited by the researcher.** Like the corrections list, a table maps a code in one source to a code in another. The researcher fixes typing errors there.

## Proposed decision

Exact match on the participant key from [ADR-0035](0035-participant-with-several-cases.md), plus a linking table that the researcher edits for typing errors. Tidystudy lists unmatched codes but does not link them on its own.

## Consequences

- No automatic link can join two different people.
- The raw store keeps codes as delivered; the linking table never changes raw data.
- The linking table contains participant codes. Like `corrections.csv`, it stays out of Git ([ADR-0018](0018-keep-answers-out-of-git.md)) and `withdraw()` must list it.
- Researchers add one more file to maintain.

## Needs before deciding

- Ask in the interviews how often codes do not match across sources, and how researchers fix this today.
- Decide whether the corrections list can also hold the links.
