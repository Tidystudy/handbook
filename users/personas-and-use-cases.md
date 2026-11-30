# Personas and use cases

These personas and use cases are assumptions. They come from ten workflows that were played through as scenarios and from the description of one doctoral project. Nobody has been interviewed yet. We will check and consolidate them in 20 interviews.

## Personas

| Persona | Works with | Wants | Worries about |
|---|---|---|---|
| Doctoral researcher | SoSci Survey, a diary app, a wearable, R. No Git. | Several papers from one study without opening all data. Less time spent on documentation. | Extra work. Having to explain recodes twice. |
| Master's student | SPSS and Excel. R only from a course. | A thesis that the supervisor accepts. | A README that starts with "It is an R package". |
| Supervisor or group lead | Takes over theses and projects. | To see what happened to the data at a handover. | A tool that reads as control. Personal data on the group drive. |
| Journal reviewer | Receives a part of the data and has 20 minutes. | To know what they can check and what not. | Installing a package written by the authors. Losing anonymity. |
| Editor or meta-analyst | Several papers from the same group. | To see whether two papers rest on the same participants. | Nothing specific. |
| Research data office, data protection officer | Data management plans. | A text module and a clear privacy description. | Hashes of personal data, backups. |
| LimeSurvey administrator | Runs the survey server. | No extra work. | Enabling RemoteControl for everyone. |
| Study participant | Answers the survey, sometimes over weeks in daily life. Never uses Tidystudy. | To know that their answers are handled with care, and to withdraw without a trace of their answers. | Being recognised in shared data. A record that shows they took part and withdrew. |

## What the scenarios showed

Ten workflows were played through against five variants. This was a simulation, not an observation of researchers.

| Variant | Mean rank (1 is best) |
|---|---|
| comparison report | 1.9 |
| R function at fetch | 2.4 |
| extension in the survey tool | 3.0 |
| workbook | 3.7 |
| local app | 4.0 |

In the scenarios, every persona wanted reasons for changes, deletion on withdrawal and matching by key. Nobody opened the tool before the last evening before submission, and a fetch ran only when someone analysed the data.

These results led to [ADR-0001](../adr/0001-start-at-fetch-or-import.md), [ADR-0019](../adr/0019-compare-analysis-file-with-raw-data.md) and [ADR-0020](../adr/0020-reasons-in-the-corrections-list.md).

## Use cases

| # | Use case | Persona |
|---|---|---|
| UC-1 | Fetch during collection and see what is new. | doctoral researcher |
| UC-2 | The questionnaire changed during collection. See which cases answered which version. | doctoral researcher |
| UC-3 | Before submission, compare the analysis file with the raw data and get the sheet. | doctoral researcher, master's student |
| UC-4 | A participant withdraws. Delete their data. | doctoral researcher |
| UC-5 | Share a part with reviewers of one paper. | doctoral researcher, reviewer |
| UC-6 | Share a different part for a second paper and show the overlap. | doctoral researcher, editor |
| UC-7 | Take over a project and see what happened to the data. | supervisor |
| UC-8 | Show a funder that the data existed in this form, without sharing answers. | doctoral researcher |
| UC-9 | Import a file exported from SoSci Survey or SPSS and compare later. | master's student |

The doctoral researcher works with SoSci Survey, but `fetch()` will support only LimeSurvey at first. For SoSci Survey she will use `import()` on each export, as in UC-9. LimeSurvey comes first because it is open source and has an interface that Tidystudy can call; `fetch()` for SoSci Survey is deferred until after the first version ([ADR-0006](../adr/0006-fetch-limesurvey-import-others.md)). Whether SoSci Survey needs more than `import()` is open ([ADR-0051](../adr/0051-sosci-survey-labels-on-import.md)).

## The need the project started from

Tidystudy started from one doctoral project in psychology:

- One project combines several data types: SoSci Survey, a diary app (movisensXS) and a wearable (Oura).
- The data are not published all at once, because follow-up papers are planned.
- Data protection is very important.
- Extra information is kept in Excel.
- Shared work in a research group is hard to keep in order.

Tidystudy is planned to cover the second and third points. It will cover the first only in part, see [ADR-0035](../adr/0035-participant-with-several-cases.md) and [ADR-0036](../adr/0036-linking-several-sources.md).
