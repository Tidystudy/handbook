# Decisions

Every decision about Tidystudy is one record in this folder.

- **Accepted**: the design follows it.
- **Proposed**: a recommendation that waits for a decision. It lists the options and what is needed first. The design does not rely on it until it is accepted.

An accepted record has four parts: context, decision, consequences, alternatives. Some accepted records list the options instead of the alternatives. A proposed record has options, a proposed decision, and what must be known before deciding.

Questions that have no record yet are in [Open points](open-points.md).

## Accepted

| ADR | Title | Applies to |
|---|---|---|
| 0001 | [Start recording when data are fetched or imported](0001-start-at-fetch-or-import.md) | project |
| 0002 | [Build one small component that is useful on its own](0002-build-one-small-component.md) | project |
| 0003 | [Keep everything in the project folder, with no service](0003-no-hosted-service.md) | project |
| 0004 | [Build the R package first, Python later](0004-r-package-first.md) | project |
| 0005 | [Build the verifier as a separate Python program](0005-separate-python-verifier.md) | verifier |
| 0006 | [Fetch from LimeSurvey, import from other tools](0006-fetch-limesurvey-import-others.md) | R package |
| 0007 | [Make Git optional](0007-git-is-optional.md) | project |
| 0008 | [License Tidystudy under Apache-2.0](0008-license-under-apache-2.md) | project |
| 0009 | [Name the project Tidystudy](0009-name-the-project-tidystudy.md) | project |
| 0010 | [Store every value as its own row, as delivered](0010-store-every-value-as-row.md) | record format |
| 0011 | [Apply types and labels only to the returned data frame](0011-types-and-labels-only-on-output.md) | R package |
| 0012 | [Do not keep original files by default](0012-do-not-keep-original-files.md) | record format |
| 0013 | [Hash each value and combine the hashes in a Merkle tree](0013-hash-per-value-in-merkle-tree.md) | record format |
| 0014 | [Link the states of the raw data in an append-only log](0014-append-only-log-links-root-hashes.md) | record format |
| 0015 | [Timestamp the latest log entry with independent services](0015-timestamp-the-latest-log-entry.md) | record format |
| 0016 | [On withdrawal, delete values and keep hashes](0016-withdrawal-deletes-values-keeps-hashes.md) | record format |
| 0017 | [Record results without hashing scripts outside Git](0017-recorded-result-without-script-hash.md) | record format |
| 0018 | [Keep the raw store and corrections list out of Git](0018-keep-answers-out-of-git.md) | project |
| 0019 | [Compare the analysis file with the raw data, value by value](0019-compare-analysis-file-with-raw-data.md) | R package |
| 0020 | [Keep reasons for differences in the corrections list](0020-reasons-in-the-corrections-list.md) | R package |
| 0021 | [Produce a sheet for the methods section](0021-sheet-for-the-methods-section.md) | R package |
| 0022 | [Share parts with a proof and verify them](0022-share-and-verify-parts.md) | R package |
| 0023 | [Publish a part only if the consent covers it](0023-publish-parts-only-with-consent.md) | project |
| 0026 | [Show a simple diagram first in the README](0026-readme-shows-simple-diagram-first.md) | project |
| 0028 | [Earlier root hashes are checked from the leaf hashes; log entries store the tree size](0028-relation-of-later-root-hash-to-earlier.md) | record format |
| 0029 | [Leaves use length-prefixed UTF-8 fields and the RFC 9162 tree](0029-encoding-and-domain-separation.md) | record format |
| 0030 | [Random values are 256 bits from a generator seeded by the operating system](0030-random-value-length-and-source.md) | record format |
| 0031 | [Every cell a fetch delivers gets a leaf, including empty answers and missing codes](0031-empty-answers-and-missing-codes.md) | record format |
| 0049 | [Two implementations against one specification, no shared core](0049-two-implementations-one-specification.md) | record format, R package, verifier |
| 0052 | [Separate repositories, created when they have content](0052-repository-layout.md) | project |
| 0053 | [In version 0, a part carries all leaf hashes](0053-part-carries-all-leaf-hashes.md) | record format |
| 0054 | [Hashing and random bytes in the R package](0054-hashing-and-random-bytes-in-r.md) | R package |

## Proposed

| ADR | Title | Applies to |
|---|---|---|
| 0032 | [Which value a part shows after an answer changed](0032-value-in-part-after-change.md) | record format |
| 0033 | [File type of the raw store](0033-raw-store-file-type.md) | record format |
| 0034 | [Handling of dense series such as sensor data](0034-dense-series-such-as-sensor-data.md) | record format |
| 0035 | [Participants with several cases](0035-participant-with-several-cases.md) | R package |
| 0036 | [Linking several sources in one project](0036-linking-several-sources.md) | R package |
| 0037 | [Comparison of reshaped, renamed or derived variables](0037-comparison-of-reshaped-and-renamed-variables.md) | R package |
| 0038 | [Rules that the corrections list can express](0038-rules-in-the-corrections-list.md) | R package |
| 0039 | [Differences that count as form only](0039-differences-that-count-as-form-only.md) | R package |
| 0040 | [Function names of the R package](0040-function-names.md) | R package |
| 0041 | [Behaviour in scripts that run without a person](0041-behaviour-in-scripts-without-a-person.md) | R package |
| 0042 | [Person names in log entries](0042-person-names-in-log-entries.md) | record format |
| 0043 | [Simultaneous fetches on a group drive](0043-simultaneous-fetches-on-a-group-drive.md) | R package |
| 0044 | [Hidden or visible Tidystudy folder](0044-hidden-or-visible-project-folder.md) | project |
| 0045 | [What a reviewer receives with a part](0045-what-a-reviewer-receives.md) | project |
| 0046 | [Usefulness of recorded results for figures](0046-record-for-figures.md) | R package |
| 0047 | [RFC 3161 timestamps in R without system tools](0047-rfc-3161-timestamps-without-system-tools.md) | R package |
| 0048 | [Timestamp services and renewal of tokens](0048-timestamp-services-and-renewal.md) | project |
| 0050 | [Fetch with university logins in LimeSurvey](0050-fetch-with-university-logins-in-limesurvey.md) | R package |
| 0051 | [SoSci Survey labels on import](0051-sosci-survey-labels-on-import.md) | R package |
| 0055 | [Give the root hash to a third party](0055-give-the-root-hash-to-a-third-party.md) | R package |
| 0056 | [What the log shows about when someone worked](0056-what-the-log-shows-about-when-someone-worked.md) | record format |
| 0057 | [What remains of a withdrawn case](0057-what-remains-of-a-withdrawn-case.md) | record format |
| 0058 | [A shared compiled core for a later Python package](0058-shared-compiled-core-for-a-later-python-package.md) | record format, R package |

## Add or change a record

1. Take the next number after the highest one. Name the file `NNNN-short-title.md`. Numbers are not reused, so a missing number is a record that was removed. Records 0024, 0025 and 0027 were removed because they were outside the design.
2. Copy the header lines of an existing record: status, date, what it applies to.
3. Run `python adr/make-index.py`. This file is generated. CI checks that it is up to date.
