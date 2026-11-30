# Architecture

This page describes the design. The R package implements the record format, version 0, as internal functions. Everything a user calls is planned, and the function names can still change ([ADR-0040](../adr/0040-function-names.md)).

## Components

| Component | Language | Purpose |
|---|---|---|
| `tidystudy` package | R | Will fetch, import, compare, record, withdraw, share and verify. |
| Verifier (planned) | Python | Checks a part or a record independently of the R package. |
| Record format | none (specification) | Defines hashes, the Merkle tree, withdrawal and the check of a part. Both programs implement it independently ([ADR-0049](../adr/0049-two-implementations-one-specification.md)). See the [record format](https://github.com/Tidystudy/spec/blob/main/record-format.md) in `spec`. The log and the timestamps are planned and not specified yet. |

## Data flow

```mermaid
flowchart TB
    S["Sources<br/><i>LimeSurvey, exported files</i>"] -- "fetch / import" --> R[("Raw store<br/><i>every value as delivered</i>")]
    R --> A["Cleaning and analysis by the researcher<br/><i>R, SPSS, Excel</i>"]
    A --> O["Results<br/><i>analysis file, tables</i>"]
    R -- "share" --> P["Parts for reviewers"]
    R -. "hash per value" .-> D["Merkle tree"]
    D -. "root hash" .-> L["Log"]
    A -. "commit hash (optional)" .-> L
    O -. "hash of result" .-> L
    L -. "hash of latest entry" .-> W{{"Timestamp services"}}
```

Solid arrows carry data, and dotted arrows carry hashes.

Every value gets its own hash, and all hashes form a Merkle tree with one root hash:

![Merkle tree](merkle-tree.svg)

The figure is simplified. The exact leaf also contains a format version byte, the source label and the kind of the cell, and leaves and inner nodes are hashed with different prefixes. Sections 3 and 4 of the [record format](https://github.com/Tidystudy/spec/blob/main/record-format.md) give the exact definitions.

## Layers

| Layer | Contains | Contains answers | Can be deleted per participant |
|---|---|---|---|
| Raw store | one row per value, as delivered | yes | yes |
| Merkle tree and log | hashes, root hashes, log entries | no | not needed |
| Timestamps | signed tokens from outside services | no | not needed |

## Project folder

The layout below is an example. The folder name ([ADR-0044](../adr/0044-hidden-or-visible-project-folder.md)) and the file types ([ADR-0033](../adr/0033-raw-store-file-type.md)) are still open.

```
my-study/
├── analysis.R
├── corrections.csv        reasons for differences (contains answers)
├── sheet.html             refreshed on every comparison
└── .tidystudy/
    ├── raw/               one row per value
    ├── tree.json          hashes and root hashes
    ├── log.jsonl          append-only
    └── timestamps/        signed timestamps for the log
```

Access details for the survey are stored outside the project folder.

## Functions

| Function | What it does | Writes to |
|---|---|---|
| `fetch(survey)` | Gets responses and the questionnaire from LimeSurvey. Reports new cases, changed answers and questionnaire changes. Returns a data frame with types and labels. | raw store, tree, log, timestamps |
| `import(file)` | Reads an exported file. Same as `fetch()`, but without questionnaire versions. | raw store, tree, log, timestamps |
| `compare(x)` | Compares an analysis data frame or file (.sav, .xlsx, .csv) with the raw data, value by value. Lists differences that have no reason in `corrections.csv`. | log, sheet. Whether it also writes to `corrections.csv` is open ([open points](../adr/open-points.md)). |
| `record(file)` | Logs the hash of a result file with the raw data state and, if Git is used, the commit. | log |
| `withdraw(case)` | Deletes the values and random values of one case of one source. Lists known files that contain the case. | raw store, log |
| `share(cases, variables, to)` | Writes a part: values, random values and the hashes that connect them to a root hash. | a folder |
| `verify(folder)` | Checks a part. Prints the part identifier line. | nothing |
| `overlap(a, b)` | Reports which cases and variables two parts have in common. | nothing |

## Planned and not specified yet

The specification, version 0, does not cover the log, the timestamps and the part identifier. This section describes the plan.

### Log

```
e_k = (m_k, r_k, H(e_(k-1)))
```

A log entry contains what happened (`m`), the current root hash (`r`) and the hash of the entry before.

| Kind of entry | Extra content |
|---|---|
| fetch or import | source, number of new and changed values |
| questionnaire change | what changed, the reason once given |
| withdrawal | which case. Proposed: only the number of deleted leaves ([ADR-0057](../adr/0057-what-remains-of-a-withdrawn-case.md)) |
| comparison | hash of the analysis file, Git commit if available |
| recorded result | hash of the result file, Git commit if available |
| preregistration | the DOI. This alone proves nothing, see [ADR-0055](../adr/0055-give-the-root-hash-to-a-third-party.md) |

### Timestamps

After an entry is written, Tidystudy sends the hash of the entry to timestamp services (RFC 3161) and stores the signed tokens. A token shows that the entry, and all entries before it, existed by that time. It does not show when they were written.

### Part identifier

The check of a part ends with an identifier line that a reviewer can quote:

```
part 7f3a…c1 · 403 cases, 22 variables · raw data e9b2…04 · timestamped 2 March 2027
```

Two parts are compared by their hashes, which also means that whoever holds two parts can join them case by case.

## LimeSurvey interface

The interface is called RemoteControl 2 and speaks JSON-RPC or XML-RPC. It is disabled in a default installation, and a user with the permission "Settings & Plugins" must enable it.

- No call exports the questionnaire as one file, so Tidystudy must build the structure from `list_questions`, `get_question_properties` and `get_fieldmap`.
- `export_responses` returns all responses by default, including incomplete ones. Proposed: fetch only completed responses by default, so that running responses do not appear as changes.
- Accounts in the LimeSurvey database and LDAP accounts can log in to the interface. Accounts that exist only through SAML, Shibboleth or a login of the web server cannot. This was checked against the manual and the source code, not on a server ([Evidence](../evidence.md#who-can-use-the-limesurvey-interface)). [ADR-0050](../adr/0050-fetch-with-university-logins-in-limesurvey.md) proposes what `fetch()` supports.

## Known naming conflicts

The planned names exist in popular R packages: `import` in rio, `compare` in waldo and testthat, `fetch` in DBI, `verify` in assertr and `overlap` in bayestestR. A data frame named `data` hides `base::data`. rOpenSci recommends an `object_verb()` naming scheme ([ADR-0040](../adr/0040-function-names.md)).
