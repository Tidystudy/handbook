# ADR-0001: Start recording when data are fetched or imported

- Status: accepted
- Date: 2026-11-29
- Applies to: project

## Context

A fetch happens whenever someone analyses (assumed from simulated workflows, not interviews), so recording at that moment needs no extra step. In the simulation (not interviews), a fetch only ran when someone analysed, and the variant "R function at fetch" ranked second of five ([Personas and use cases](../users/personas-and-use-cases.md)). A server plugin needs IT. Logging analysis steps is the job of Git and feels like surveillance.

## Decision

Tidystudy starts at the moment data are fetched or imported. It does not start in the survey tool or in the analysis script.

## Consequences

- Recording runs inside calls the researcher makes anyway ([Principles and constraints](../design/principles-and-constraints.md), principle 2).
- The record does not show what happened to the data before Tidystudy first saw them. Someone can change the data before the first fetch or import ([Trust model and privacy](../design/trust-model-and-privacy.md)).

## Alternatives

- A LimeSurvey plugin that seals responses on the server. This was part of an earlier concept of the project. An extension in the survey tool is deferred. The first step is a talk with a computing centre ([Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md)).
- Logging every analysis step in R, for example `tidystudy::run("analysis.R")`. Rejected for the reasons above.
