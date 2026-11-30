# Test plan

This plan derives tests from the documentation before the code they check exists. The shared test vectors of version 0 exist, and the R package passes them. Everything else here is planned. The issue IDs I-01 to I-45 refer to [Expected issues](../users/expected-issues.md).

## 1. Purpose and rules

- Write each test before the code it checks. A test fails until the code exists.
- Shared test vectors live in `spec`, and both code repositories run them.
- R tests (testthat) live in `tidystudy-r`. Python tests (pytest) will live in `tidystudy-python`, which is created once it has content ([ADR-0052](../adr/0052-repository-layout.md)).
- Cross-implementation tests and package checks will run in CI.
- Usability tasks will live in `handbook` (planned) and run in the interviews.
- The R package and the verifier never share code. They share only the vectors in `spec` ([ADR-0005](../adr/0005-separate-python-verifier.md), [ADR-0049](../adr/0049-two-implementations-one-specification.md)).
- Tests follow the CRAN rules: no network, no writes outside temporary folders, no prompts outside interactive sessions.
- A test that depends on an open question says "blocked by ADR-NNNN", or "blocked: needs a new open question" if the question has no number yet. It does not assume an answer.

## 2. Test kinds

### Shared test vectors (V)

Fixed inputs with fixed expected outputs: values and random values to hashes, hashes to a root hash, a record over several fetches, a part, and later a log chain and a timestamp token. testthat and pytest read the same vector files from `spec`. The vectors show that both implementations compute the same results for the same inputs. They cannot show that the format is secure or that it covers every input.

### Property tests (P)

A generator creates many random inputs, and the test checks a rule for each one. This shows that a rule holds across a wide range of inputs, including cases nobody thought of, but not for all inputs, and only as well as the generator allows. Python will use Hypothesis with pytest. For R the choice is open; candidates are hedgehog and quickcheck (to check).

### Golden files (G)

Real or imitated files with known content, stored in the test folder and run with testthat. They show that `import()`, `compare()` and the corrections list handle the shapes that real tools produce. They say nothing about versions or settings of a tool that nobody captured. The sheet is tested with testthat snapshots.

### Cross-implementation tests (X)

The R package writes a part or a record with testthat, the verifier checks it with pytest, and CI runs both. These tests show that the two implementations agree on real output, not only on vectors. They cannot find an error that both implementations make in the same way.

### Fake LimeSurvey RemoteControl server (F)

A local stand-in that answers like LimeSurvey, used from testthat. It shows that `fetch()` handles normal answers, errors and changes between fetches without network access. It cannot show that the real API behaves the same way. A candidate helper is webfakes (to check). Whether CRAN policy accepts a local server process is also to check; the fallback is to replace the HTTP call inside the package during tests.

### Package checks (K)

`R CMD check` and checks on test behaviour, run in CI with testthat and pytest. They show that the package installs and meets the CRAN rules, not that its functions are correct.

### Usability tasks (U)

Interview participants do tasks taken from the use cases. The tasks show whether people understand the output and the wording, and they give no pass or fail in CI. The personas behind them are assumptions from a simulation, not interview results. The tasks will use an interview guide in `handbook`, which does not exist yet.

### Tests of kinds X, K and U

| ID | Kind | Test |
|---|---|---|
| X-01 | cross-implementation | A part written by R passes the verifier. Both print the same part identifier line. |
| X-02 | cross-implementation | The X-01 part with a value changed, a random value changed, or a hash removed fails the verifier. |
| X-03 | cross-implementation | A part written after a withdrawal passes the verifier. |
| X-04 | cross-implementation | A record (tree, log, timestamps, no values) written by R passes the verifier. |
| X-05 | cross-implementation | Every part holds the short text on what it contains and what the check shows and does not show. Content: [ADR-0045](../adr/0045-what-a-reviewer-receives.md). |
| K-01 | package check | `R CMD check` passes without errors or warnings. |
| K-02 | package check | The R tests and the verifier tests pass with the network switched off (method to check). |
| K-03 | package check | Tests and examples write only inside temporary folders: the home folder is unchanged afterwards. |
| K-04 | package check | No function prompts when `interactive()` is false. |
| K-05 | package check | The R package installs without a compiler. [ADR-0049](../adr/0049-two-implementations-one-specification.md) rules out compiled code of its own; dependencies for timestamps are blocked by [ADR-0047](../adr/0047-rfc-3161-timestamps-without-system-tools.md). |
| K-06 | package check | Exported names do not collide with the listed packages. Blocked by [ADR-0040](../adr/0040-function-names.md). |
| K-07 | package check | The verifier installs and runs without R, and imports nothing from `tidystudy`. |
| K-08 | package check | Measure size and time of the raw store for 1,000 to 100,000 cases. Thresholds blocked by [ADR-0033](../adr/0033-raw-store-file-type.md). |
| K-09 | package check | The vector tests pass on the oldest and newest supported R and Python versions. From the second release on, a record written by the previous release passes the check. Encoding: [ADR-0029](../adr/0029-encoding-and-domain-separation.md). |
| K-10 | package check | The first output line of the verifier says that it works offline and sends nothing. |
| U-01 | usability | Master's student: start from the README, install, import an SPSS or SoSci Survey file, run the comparison, read the sheet. |
| U-02 | usability | Reviewer: check a part with the verifier in 10 minutes and say what it contains. |
| U-03 | usability | Supervisor: take over a project and say what happened to the data. Note wording that reads as control. |
| U-04 | usability | Doctoral researcher: withdraw a participant and name the copies that remain. |
| U-05 | usability | LimeSurvey administrator: enable RemoteControl from the instructions. |
| U-06 | usability | Doctoral researcher: show a funder that the data existed, using the record without answers. |

## 3. Shared test vectors

Specification version 0 (draft) in `spec/record-format.md` fixes the leaf, the tree, recording a fetch, withdrawal and the part ([ADR-0028](../adr/0028-relation-of-later-root-hash-to-earlier.md) to [ADR-0031](../adr/0031-empty-answers-and-missing-codes.md), [ADR-0053](../adr/0053-part-carries-all-leaf-hashes.md)). Its vectors are in `spec/vectors/`. Two of its decisions shape the tests:

- The leaf holds a source label as well as case, variable and value (ADR-0029).
- A part in version 0 carries all leaf hashes (ADR-0053). The proof is the full list of leaf hashes, so the vectors test a leaf hash that is missing or changed.

The log and timestamps are not in specification version 0. Random values in vectors are fixed inputs and are never generated at test time.

| ID | Input | Expected output | Depends on | File in spec |
|---|---|---|---|---|
| V-01 | One cell with random value | Leaf input and leaf hash | [ADR-0029](../adr/0029-encoding-and-domain-separation.md), [ADR-0030](../adr/0030-random-value-length-and-source.md) | `leaf.json` |
| V-02 | Tree with 1 leaf | Root hash | [ADR-0029](../adr/0029-encoding-and-domain-separation.md) | `tree.json` |
| V-03 | Tree with 2 leaves | Root hash | [ADR-0029](../adr/0029-encoding-and-domain-separation.md) | `tree.json` |
| V-04 | Tree with 3 leaves | Root hash | [ADR-0029](../adr/0029-encoding-and-domain-separation.md) | `tree.json` |
| V-05 | Tree with 5 leaves | Root hash | [ADR-0029](../adr/0029-encoding-and-domain-separation.md) | `tree.json` |
| V-06 | Tree with 8 leaves | Root hash | [ADR-0029](../adr/0029-encoding-and-domain-separation.md) | `tree.json` |
| V-07 | Empty text, nothing delivered, missing code `-99`, the texts `NA` and `null` | One leaf each, all hashes differ; only "nothing delivered" has the kind none | [ADR-0031](../adr/0031-empty-answers-and-missing-codes.md) | `leaf.json` |
| V-08 | Values that differ only in Unicode form (NFC and NFD `é`), leading or trailing space, CRLF and LF, a character outside the basic multilingual plane; non-breaking space; `−` (U+2212) and `-` | All hashes differ; no normalisation | [ADR-0029](../adr/0029-encoding-and-domain-separation.md) | `leaf.json`; non-breaking space and U+2212: not yet |
| V-09 | Leading zeros in case and value; non-ASCII in source, case and variable; field borders (`ab`,`c`) and (`a`,`bc`); the same cell in another source; variable `Q1` and `q1` | All hashes differ | [ADR-0029](../adr/0029-encoding-and-domain-separation.md) | `leaf.json`; `Q1` and `q1`: not yet |
| V-10 | Fetch 1 with 9 cells, then fetch 2 adds 9 leaves | Tree sizes 9 and 18 with their root hashes | [ADR-0028](../adr/0028-relation-of-later-root-hash-to-earlier.md) | `record.json` |
| V-11 | Withdrawal of one case | Value and random value deleted at the listed indexes; leaf hashes, tree size and root hash unchanged | [ADR-0016](../adr/0016-withdrawal-deletes-values-keeps-hashes.md) | `record.json` |
| V-12 | Valid part with cells from two sources and earlier states | Check passes | [ADR-0053](../adr/0053-part-carries-all-leaf-hashes.md); which value a part shows after a change: blocked by [ADR-0032](../adr/0032-value-in-part-after-change.md) | `part.json` |
| V-13 | V-12 with one leaf hash missing or changed, or two swapped | Check fails | [ADR-0053](../adr/0053-part-carries-all-leaf-hashes.md) | `part.json` |
| V-14 | V-12 with one value changed, or a trailing space added | Check fails | [ADR-0053](../adr/0053-part-carries-all-leaf-hashes.md) | `part.json` |
| V-15 | V-12 with one random value changed, or 31 bytes long | Check fails | [ADR-0030](../adr/0030-random-value-length-and-source.md) | `part.json` |
| V-16 | Log of 3 entries | Chain check passes | Log entry encoding: not in specification version 0; needs a new open question | not yet |
| V-17 | V-16 with entry 2 edited | Check fails at entry 3 | as V-16 | not yet |
| V-18 | V-16 with entry 3 (the last) edited | Detected only if a timestamp covers entry 3. Without one, the check passes. | as V-16 | not yet |
| V-19 | V-16 with entry 3 removed | Not detected. The check passes and reports entry 2 as the latest entry. [Trust model](../design/trust-model-and-privacy.md) lists cutting off the end of the log as a known limit; [ADR-0028](../adr/0028-relation-of-later-root-hash-to-earlier.md) confirms it. | as V-16 | not yet |
| V-20 | Timestamp token over the hash of a log entry, from a local test timestamp authority | Check passes | Not in specification version 0; [ADR-0047](../adr/0047-rfc-3161-timestamps-without-system-tools.md), [ADR-0048](../adr/0048-timestamp-services-and-renewal.md) | not yet |
| V-21 | V-20 token checked against a different hash | Check fails | as V-20 | not yet |
| V-22 | Two parts of one root hash with 2 shared cases and 1 shared variable | `overlap()` reports those cases and that variable | [ADR-0022](../adr/0022-share-and-verify-parts.md) | not yet |
| V-23 | Pairs of case and variable as delivered | The pairs sorted by UTF-8 bytes: `10` before `9`, upper case before lower case, a prefix first, UTF-8 bytes and not UTF-16 units | [ADR-0029](../adr/0029-encoding-and-domain-separation.md) | `order.json` |
| V-24 | A fetch with no new cells, and a fetch that delivers nothing | Tree size and root hash unchanged | [ADR-0028](../adr/0028-relation-of-later-root-hash-to-earlier.md) | `record.json` |
| V-25 | A fetch that delivers two cells with the same case and variable | Refused; the record is unchanged | spec section 5 | `record.json` |
| V-26 | Later fetches with a changed value | One new leaf per changed cell | [ADR-0031](../adr/0031-empty-answers-and-missing-codes.md) | `record.json` |
| V-27 | An import from a second source | New leaves carry the second source label | [ADR-0029](../adr/0029-encoding-and-domain-separation.md) | `record.json` |
| V-28 | Withdrawal of an unknown case, and the same withdrawal twice | Nothing changes | spec section 7 | `record.json` |
| V-29 | A part with earlier states: tree size 0, the size of the part, a changed root hash, a size too large, a negative size | Valid states pass; the others fail | [ADR-0028](../adr/0028-relation-of-later-root-hash-to-earlier.md), [ADR-0053](../adr/0053-part-carries-all-leaf-hashes.md) | `part.json` |
| V-30 | Malformed parts: unknown kind, kind none with a value, kind text without a value, an index listed twice, an index equal to the tree size or negative, hex in upper case | Rejected without an unhandled error | spec section 8 | `part.json` |
| V-31 | Trees with 0, 4, 6, 7, 9, 15, 16, 17 and 33 leaves; values of 300 and 70,000 bytes | Root hashes; leaf hashes | [ADR-0029](../adr/0029-encoding-and-domain-separation.md) | `tree.json`, `leaf.json` |

The local test timestamp authority will use a key and certificate made only for tests, for example with OpenSSL's `ts` command (to check). The tokens are made once and stored in `spec`, and no test contacts a real timestamp service.

## 4. Property tests

| ID | Property | Generator |
|---|---|---|
| P-01 | A change of form never counts as a change of value; it is reported as "form only". Blocked by [ADR-0039](../adr/0039-differences-that-count-as-form-only.md). | Table, codebook, random form changes |
| P-02 | Any change of one value is reported by `compare()` and makes the check fail. | Table, random cell, random edit of one character, space or letter case |
| P-03 | Withdrawing any case keeps every leaf hash, the tree size and every root hash. | Table, random case |
| P-04 | A part with any one leaf hash missing or changed fails the check. | Table, random part, random leaf hash |
| P-05 | The same source, case, variable, kind, value and random value always give the same leaf hash; changing any one of them changes it. | Random strings with Unicode, empty strings, separators |
| P-06 | No two values share a random value. | Table, several fetches |
| P-07 | Each value in the raw store is the delivered text, unchanged. | Random cells with leading zeros, decimal commas, dates, Unicode |
| P-08 | A later fetch never makes an earlier part invalid against its own root hash. | Table, random part, random later fetch |
| P-09 | Editing any log entry except the last makes the chain check fail. | Random log, random entry, random field |
| P-10 | After `withdraw()`, the raw store holds no value or random value of the case, other cases are unchanged, and the output lists every known file with that case. | Project with corrections list, sheet and parts |
| P-11 | Removing or truncating any file in `.tidystudy/` is reported on the next call. | Project, random file, random cut |
| P-12 | The first fetch gives one leaf for each delivered case and delivered variable, whatever is empty or not delivered (ADR-0031). | Table, random pattern of empty and missing cells |
| P-13 | `fetch()` and `import()` leave the state of R's random number generator unchanged. [ADR-0054](../adr/0054-hashing-and-random-bytes-in-r.md) measured this on Linux; Windows and macOS are still to measure. | Random seed, random table |
| P-14 | Reading and writing the corrections list keeps every row; writing always gives one fixed form. The fixed form is not yet defined. | Random rows with semicolons, quotes, Unicode, both minus signs |
| P-15 | Importing the same file again, or an export that repeats earlier responses, adds only new cases and changed values; with nothing new, the root hash stays the same and the output says "nothing new". | Table, random later export that contains the earlier one |
| P-16 | Under any time zone setting, values stay as delivered and every time in the log carries its offset. | Table, random time zone |
| P-17 | After the project folder is moved or renamed, every check still passes, and no stored file contains an absolute path. | Project, random new path inside a temporary folder |

## 5. Golden files

A person with the named tool makes each real file and records the tool version. Every golden file contains synthetic data only. A file that only imitates a tool's output carries the label "synthetic imitation" in its file name and in the test.

| ID | File | How it is produced | What the test asserts |
|---|---|---|---|
| G-01 | LimeSurvey response export (CSV) | LimeSurvey, version recorded | `import()` stores every value as delivered, with case and variable |
| G-02 | SoSci Survey export (CSV plus the R label script) | SoSci Survey, date of export recorded | Values import as delivered. Labels from the R script: blocked by [ADR-0051](../adr/0051-sosci-survey-labels-on-import.md) |
| G-03 | SPSS `.sav` analysis file | SPSS, version recorded | `compare()` finds the planted value changes. Labels and `19.0` as form only: blocked by [ADR-0039](../adr/0039-differences-that-count-as-form-only.md) |
| G-04 | CSV re-saved by a German Excel: semicolon, decimal comma, Windows encoding, dates, lost leading zeros | Excel with German settings, version recorded | `import()` logs the hash of the imported file. Re-import compared by value: blocked by [ADR-0039](../adr/0039-differences-that-count-as-form-only.md) |
| G-05 | G-04 with `−` (U+2212) typed in numbers | synthetic imitation | Both minus signs are read as values; the raw store keeps the delivered text |
| G-06 | `.xlsx` analysis file | Excel, version recorded | `compare()` reads it and finds the planted changes |
| G-07 | `corrections.csv` edited in a German Excel | Excel with German settings, version recorded | Separator and encoding are detected; both minus signs are accepted; the file is written back in the fixed form |
| G-08 | Analysis file without the case column | synthetic imitation | `compare()` names the missing column and lists rows that cannot be matched |
| G-09 | Analysis file in long format with renamed variables | synthetic imitation | `compare()` stops with a clear message. A mapping is blocked by [ADR-0037](../adr/0037-comparison-of-reshaped-and-renamed-variables.md) |
| G-10 | Sheet for a small project | Output of `compare()`, stored as a testthat snapshot | Cases, exclusions and changed values appear; differences that need a reason are listed; while any reason is missing, the sheet is marked as a draft |
| G-11 | CSV export with a free text answer of 40,000 characters and line breaks, and an `.xlsx` analysis file where Excel cut it | synthetic imitation | The raw store keeps the full text. The comparison names the likely cause "cut at the Excel cell limit" |
| G-12 | Two exports whose case numbers both start at 1, and one export with a case number twice | synthetic imitation | `import()` names the duplicate case numbers and writes nothing. A participant key is blocked by [ADR-0035](../adr/0035-participant-with-several-cases.md) |

## 6. Fake LimeSurvey RemoteControl server

The fake server will answer JSON-RPC calls with stored responses. It imitates:

- the session key: getting one, using it, releasing it;
- `list_questions`, `get_question_properties`, `get_fieldmap` and `export_responses`, as named in [Architecture](../design/architecture.md);
- the encoding of the `export_responses` result and its filter for completed responses;
- RemoteControl disabled;
- incomplete or cut-off responses;
- a questionnaire that changes between fetches;
- a network failure during a fetch.

The method names for the session key, the encoding and filter of `export_responses`, and the exact response when RemoteControl is disabled are still to check against the LimeSurvey manual.

| ID | Case | Expected result |
|---|---|---|
| F-01 | Normal session | Session key is requested and released. No access details are written to the project folder. |
| F-02 | First fetch | Raw store rows, one log entry, a root hash. New cases are reported. |
| F-03 | Second fetch with one changed answer | Both values are kept. The change is reported. "First seen" is the time of fetch 2. |
| F-04 | Incomplete responses present | Not fetched by default. This follows a proposal in [Architecture](../design/architecture.md), not a decision; confirm before writing. |
| F-05 | Questionnaire changed between fetches | A questionnaire-change log entry. Cases are linked to the version they answered. |
| F-06 | Questionnaire changed and changed back between fetches | No change is reported. This is the documented limit. |
| F-07 | RemoteControl disabled | Clear error that explains how the administrator enables it and names `import()`. Nothing is written. |
| F-08 | Network failure during the fetch | Error. Raw store, tree and log are unchanged. |
| F-09 | Expired or invalid session key | Clear error. Nothing is written. |
| F-10 | Cut-off JSON response | Clear error. Nothing is written. |
| F-11 | Fetch in a non-interactive session with a change | No prompt. How the change is marked: blocked by [ADR-0041](../adr/0041-behaviour-in-scripts-without-a-person.md). |
| F-12 | Timestamp authority unreachable | Fetch succeeds. The log notes the missing timestamp. A later request logs that it came later. Uses the local test timestamp authority. R side blocked by [ADR-0047](../adr/0047-rfc-3161-timestamps-without-system-tools.md). |
| F-13 | No access details stored on this computer, non-interactive session | No prompt. The error names the one call to run. Nothing is written. |
| F-14 | A variable renamed in the survey between fetches | A questionnaire change: one variable gone, one new. Both are kept. Linking them is blocked: needs a new open question. |
| F-15 | A case deleted in the survey between fetches | `fetch()` reports the case and keeps it in the raw store. Marking test responses is blocked: needs a new open question. |

## 7. Traceability

| Issue or use case | Covered by |
|---|---|
| I-01 Excel before import | G-04, P-07; compare by value blocked by [ADR-0039](../adr/0039-differences-that-count-as-form-only.md) |
| I-02 Analysis file through Excel or SPSS | G-03, G-06, P-01 (blocked by [ADR-0039](../adr/0039-differences-that-count-as-form-only.md)) |
| I-03 Corrections list in a German Excel | G-07, P-14 |
| I-04 Raw store edited by hand | P-02, V-14, X-02 |
| I-05 Case number removed | G-08 |
| I-06 Reshaped or renamed | G-09; mapping blocked by [ADR-0037](../adr/0037-comparison-of-reshaped-and-renamed-variables.md) |
| I-07 Recoded in place | blocked by [ADR-0038](../adr/0038-rules-in-the-corrections-list.md) |
| I-08 Missing codes to NA across variables | blocked by [ADR-0038](../adr/0038-rules-in-the-corrections-list.md) |
| I-09 Several cases per participant or several sources | blocked by [ADR-0035](../adr/0035-participant-with-several-cases.md), [ADR-0036](../adr/0036-linking-several-sources.md) |
| I-10 RemoteControl disabled | F-07, U-05 |
| I-11 Running responses | F-04 |
| I-12 Questionnaire changed and changed back | F-06 |
| I-13 Script without a person | F-11, K-04 |
| I-14 No network, timestamp service down | F-08, F-12 |
| I-15 Copies remain after withdrawal | P-10, U-04 |
| I-16 Part published in a repository | not testable automatically: documentation review and U-02 |
| I-17 Two people fetch at once, sync conflict | blocked by [ADR-0043](../adr/0043-simultaneous-fetches-on-a-group-drive.md) |
| I-18 `.tidystudy/` lost | P-11 |
| I-19 Tool reads as control | not testable automatically: U-03; names in the log blocked by [ADR-0042](../adr/0042-person-names-in-log-entries.md) |
| I-20 Reviewer will not install R | K-07, X-01, U-02 |
| I-21 Reviewer does not know the part content | X-05, U-02 |
| I-22 Name collisions | K-06 (blocked by [ADR-0040](../adr/0040-function-names.md)) |
| I-23 CRAN rules | K-01, K-02, K-03, K-04 |
| I-24 RFC 3161 without system tools | V-20, V-21, F-12 (R side blocked by [ADR-0047](../adr/0047-rfc-3161-timestamps-without-system-tools.md)) |
| I-25 Large studies | K-08 (thresholds blocked by [ADR-0033](../adr/0033-raw-store-file-type.md)) |
| I-26 README loses SPSS users | not testable automatically: U-01 |
| I-27 No admin rights, no compiler | K-05 (timestamp dependencies blocked by [ADR-0047](../adr/0047-rfc-3161-timestamps-without-system-tools.md)) |
| I-28 Raw store in the wrong working directory | blocked: needs a new open question |
| I-29 Very long free text | G-11, P-07 |
| I-30 Duplicate case numbers | G-12, V-25 (participant key blocked by [ADR-0035](../adr/0035-participant-with-several-cases.md)) |
| I-31 Same file imported twice | P-15, V-24 |
| I-32 Survey password in the script | F-01, F-13; storage in the system credential store not testable automatically: manual check on Windows and macOS; university logins blocked by [ADR-0050](../adr/0050-fetch-with-university-logins-in-limesurvey.md) |
| I-33 Variable renamed in the survey | F-14 (linking blocked: needs a new open question) |
| I-34 Copied survey or new survey ID | blocked: needs a new open question |
| I-35 Update of R, a dependency or Tidystudy | K-09 |
| I-36 Time zones | P-16 |
| I-37 Test responses deleted or kept | F-15 (marking blocked: needs a new open question) |
| I-38 Co-author sends a .sav file | G-03, G-07 |
| I-39 Network drive or synced folder | P-11, F-08; conflict copies blocked by [ADR-0043](../adr/0043-simultaneous-fetches-on-a-group-drive.md); online-only files not testable automatically: manual trial in a OneDrive and a Nextcloud folder |
| I-40 Sheet requested while reasons are missing | G-10 |
| I-41 Only copy of the project folder lost | blocked: needs a new open question; README advice not testable automatically: documentation review |
| I-42 Project folder moved | P-17 |
| I-43 Handover without access details | F-13, U-03 (names in the log blocked by [ADR-0042](../adr/0042-person-names-in-log-entries.md)) |
| I-44 Reviewer without Python | blocked: needs a new open question |
| I-45 Reviewer fears losing anonymity | K-02, K-10 |
| UC-1 Fetch and see what is new | F-02, F-03, V-10, V-26 |
| UC-2 Questionnaire changed | F-05, F-06 |
| UC-3 Comparison before submission | G-03, G-06, G-10, P-02, U-01 |
| UC-4 Withdrawal | V-11, V-28, P-03, P-10, X-03, U-04 |
| UC-5 Part for reviewers | V-12 to V-15, V-30, P-04, X-01, X-02, U-02 |
| UC-6 Second part and overlap | V-22, P-08 |
| UC-7 Take over a project | V-16 to V-19, P-09, P-11, U-03 |
| UC-8 Show a funder | V-20, V-21, V-29, X-04, U-06 |
| UC-9 Import SoSci Survey or SPSS | G-02 (labels blocked by [ADR-0051](../adr/0051-sosci-survey-labels-on-import.md)), G-03, U-01 |

## 8. Order of work

The first five steps, smallest first, give one end-to-end cycle: import, record, part, check. Steps 1 to 3 are done for the R package. The verifier does not exist yet, so its side of these steps is pending.

1. Run the existing vectors V-01 to V-09, V-23 and V-31 from `leaf.json`, `tree.json` and `order.json` in both code repositories, with K-01 and K-07. R: done, and `R CMD check` (K-01) runs in CI. Verifier: pending; it will run the vectors with pytest, and K-07 applies to it.
2. Run `record.json` in the R package: V-10, V-11 and V-24 to V-28. Done.
3. Run `part.json` in both code repositories: V-12 to V-15, V-29 and V-30. R: done. Verifier: pending.
4. `import()` a small synthetic CSV. With fixed random values given through a test hook, it writes raw store rows and the leaf hashes and root hash that the specification gives.
5. Run X-01 with one case of X-02. R writes a part of one case; the verifier accepts it and rejects a changed value.
