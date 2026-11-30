# Rejected and deferred ideas

Many ideas were already discussed. Read this page before you propose a feature.

## Rejected

| Idea | Why it was rejected |
|---|---|
| A logbook that covers the full chain: plan, collection, analysis, submission, review | About twice the effort that is available for the first version. |
| Logging every analysis step in R, for example `tidystudy::run("analysis.R")` | Tracking script changes is the job of Git, and logging every step feels like surveillance. |
| Signed receipts in the style of in-toto, with keys for researchers | Too much machinery. Key handling is a burden for the target users. |
| Checksums over whole files | They break when a row is deleted, and a part cannot be checked without the full file. |
| A hosted service of our own, or a witness service | The project runs no service of its own ([ADR-0003](../adr/0003-no-hosted-service.md)). |
| OSF as the place for daily hashes | OSF projects become read-only in 2027. |
| A tool for project organisation and collaboration (roles, rights, read-only links) | Too broad. This was part of the original idea, and Tidystudy covers one building block of it. |
| A Nextcloud app as front end | It is unclear whether Nextcloud is used for sensitive research data. Out of scope. |
| A verification page in the browser | Rejected as weak in [ADR-0022](../adr/0022-share-and-verify-parts.md). |
| Hashing scripts when Git is not used | The hash cannot be checked once the script is overwritten. See [ADR-0017](../adr/0017-recorded-result-without-script-hash.md). |
| One combined technical diagram in the README | Too complicated. Replaced by a simple diagram and a separate Merkle tree figure ([ADR-0026](../adr/0026-readme-shows-simple-diagram-first.md)). |
| Naming apps and devices (wearables) as sources | The prototype covers LimeSurvey and exported files, and one hash per value does not fit dense sensor series. |

## Deferred

| Idea | When it could come back |
|---|---|
| An extension that records answers inside the survey tool | Later. The first step is a talk with a computing centre about what it would take. |
| More survey tools for `fetch()`, such as formr and SoSci Survey | After the first version, depending on what users need. |
| A package for Python | After the R package. The verifier in Python comes first. |
| An interface for people who do not use R | Later. |
| Signatures by reviewers with keys linked from their ORCID record | Later, although this conflicts with anonymous review. |
| A connection to dtrackr for exclusions inside the script | Later. |
| Marking sensitive variables, connections to other data services | Not planned. Discussed and left out. |
| Keeping the original files byte for byte, as an option | Deferred. By default Tidystudy does not keep them ([ADR-0012](../adr/0012-do-not-keep-original-files.md)). |
| A shared core in another language, for example Rust | The R package and the verifier stay two separately written implementations ([ADR-0049](../adr/0049-two-implementations-one-specification.md)). A shared core for a later Python package is proposed in [ADR-0058](../adr/0058-shared-compiled-core-for-a-later-python-package.md). |
| Recording a whole file, such as audio, an image or a document, as one value | Later. The leaf has a version byte, so a new kind of value can be added. Most of the benefit is lost inside a file, because no part of it can be shared and the comparison does not apply. The mechanism is the same as for dense series ([ADR-0034](../adr/0034-dense-series-such-as-sensor-data.md)). |
| Using Zeitwerk (Prototype Fund class 02) as a further timestamp source | Deferred. Zeitwerk follows the OpenTimestamps model, not RFC 3161, and its README says not to rely on its receipts yet. |
| A self-check as a feature of its own | At most a small extra. |
