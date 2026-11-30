# ADR-0002: Build one small component that is useful on its own

- Status: accepted
- Date: 2026-11-29
- Applies to: project

## Context

The full chain from plan to publication is about twice the effort that is available for the first version. OSF shows the risk of doing too much. A constraint of the project says: do not become as broad as OSF ([Principles and constraints](../design/principles-and-constraints.md)).

## Decision

Tidystudy is one small component that helps on its own. It does not cover the whole path from plan to publication. Extensions come later.

## Consequences

- Tidystudy is not a project management or collaboration tool ([Handbook overview](../README.md)).
- The need that the project started from is only partly covered. Several data types in one project remain open as [ADR-0035](0035-participant-with-several-cases.md) and [ADR-0036](0036-linking-several-sources.md) ([Personas and use cases](../users/personas-and-use-cases.md)).

## Alternatives

From [Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md):

- A logbook that covers plan, collection, analysis, submission and review. Rejected: about twice the effort that is available for the first version.
- A tool for project organisation and collaboration with roles, rights and read-only links. Rejected as too broad. Tidystudy covers one building block of it.
