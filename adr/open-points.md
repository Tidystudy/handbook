# Open points

Questions that wait for a decision are proposed records in [Decisions](README.md). This page holds questions that have no record of their own yet, including smaller questions that a record leaves open.

## Questions without a record

| Question | Where it shows |
|---|---|
| How are log entries encoded before they are hashed? | The specification, version 0, does not define the log. |
| How does a fetch turn a delivered number, for example a JSON number, into text? | A value is text "as delivered" ([ADR-0010](0010-store-every-value-as-row.md)). |
| How does a source get its label, and what makes a copied survey the same source? | The leaf holds a source label ([ADR-0029](0029-encoding-and-domain-separation.md)). See also [ADR-0036](0036-linking-several-sources.md). |
| How does Tidystudy link a variable that was renamed in the survey tool to its old name? | [Expected issues](../users/expected-issues.md), I-33 |
| Is removing a test response a withdrawal, an exclusion or a step of its own? | [Expected issues](../users/expected-issues.md), I-37 |
| How does a record continue after the raw store and its random values are lost? | [Expected issues](../users/expected-issues.md), I-41 |
| In which form does the verifier reach a reviewer who cannot install Python? | [Expected issues](../users/expected-issues.md), I-44 |
| Where does the first call create the project folder, and when does it refuse? | [Expected issues](../users/expected-issues.md), I-28 |
| Does the sheet stay out of Git? It can contain answers of single participants. | [ADR-0018](0018-keep-answers-out-of-git.md), [Trust model and privacy](../design/trust-model-and-privacy.md) |
| Does `compare()` add rows to the corrections list, or does only the researcher edit it? | [Architecture](../design/architecture.md), [ADR-0020](0020-reasons-in-the-corrections-list.md) |
| Which one wording marks a difference without a reason: "not explained", "not yet explained" or "needs a reason"? | [Principles and constraints](../design/principles-and-constraints.md), [ADR-0041](0041-behaviour-in-scripts-without-a-person.md), [Expected issues](../users/expected-issues.md), I-19 |
| What is the largest tree size, and the largest number of earlier states, that a part may have? | [Coding practices](../development/coding-practices.md), rule 9. The specification, version 0, sets no maximum. |
| Does Tidystudy offer to keep the original files as an option? It does not keep them by default. | [ADR-0012](0012-do-not-keep-original-files.md), [Rejected and deferred ideas](../design/rejected-and-deferred-ideas.md) |
| Does the CI of `spec` run Go's `transparency-dev/merkle` as a test oracle, or are oracle vectors generated once and frozen? | [ADR-0049](0049-two-implementations-one-specification.md) |
| What does a later fetch do with a withdrawn case that the source still delivers? | [ADR-0057](0057-what-remains-of-a-withdrawn-case.md) |
| What does a withdrawal keep besides the leaf hash: the labels of source, case and variable, or nothing? | [ADR-0057](0057-what-remains-of-a-withdrawn-case.md) |

## Settled by the plan

- The review at rOpenSci comes first, and the first release on CRAN follows it. The project plans this order, and rOpenSci suggests it ([Evidence](../evidence.md)).

## Risks

- The name suggests data cleaning ("tidy"). The tool does not clean data.
- Parts, the part identifier and the verifier fall into the same step, just before the format is fixed.
- Trials with `fetch()` depend on administrators who enable the LimeSurvey interface. `import()` is the fallback.
