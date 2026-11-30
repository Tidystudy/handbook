# ADR-0006: Fetch from LimeSurvey, import from other tools

- Status: accepted
- Date: 2026-11-29
- Applies to: R package

## Context

LimeSurvey is open source and has an interface. `import()` covers SoSci Survey and other tools without extra work.

## Decision

`fetch()` supports LimeSurvey first. `import()` reads exported files from any other tool.

## Consequences

- The LimeSurvey interface, RemoteControl 2, is disabled by default. A user with the permission "Settings & Plugins" must enable it. Tidystudy must build the questionnaire from several calls ([Architecture](../design/architecture.md)).
- The trials depend on administrators enabling the interface. `import()` is the fallback.
- `import()` has no questionnaire versions.
- A file saved in Excel before `import()` is no longer raw ([Expected issues](../users/expected-issues.md)).
- Open: [ADR-0050](0050-fetch-with-university-logins-in-limesurvey.md) (university logins) and [ADR-0051](0051-sosci-survey-labels-on-import.md) (whether SoSci Survey needs more than `import()`).

## Alternatives

From [Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md):

- More survey tools for `fetch()`, such as formr and SoSci Survey. Deferred until after the first version.
- Apps and devices (wearables) as sources. Rejected: one hash per value does not fit dense sensor series (ADR-0034).
