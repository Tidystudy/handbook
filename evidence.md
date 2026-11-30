# Evidence

This page lists the sources behind the claims, the tools that were looked at and the experiments. "Confirmed" means that the source was opened and the claim was found there on 29 November 2026.

## Sources for the claims

| Claim | Source | Status |
|---|---|---|
| In 14 of 34 psychology articles that reported no exclusions, sample size and degrees of freedom did not match. | Bakker & Wicherts 2014, PLOS ONE 9(7): e103360, "Outlier Removal and the Relation with Reporting Errors and Quality of Psychological Research" | Confirmed. 41 %, articles with at least one t-test. |
| Of 1,792 manuscripts whose authors promised data on request, 123 provided them. | Gabelica, Bojčić & Puljak 2022, J Clin Epidemiol 150:33–41 | Confirmed from the abstract (123, 6.8 %). A table in the paper says 122. The unit is manuscripts in biomedical journals. |
| OSF freezes its project storage in 2027. | cos.io/osf-changes | Confirmed. No new projects from 16 Nov 2026. All projects read-only after 19 Feb 2027. Links and DOIs keep resolving. Registrations and preprints stay. |
| OpenSanctions stores every value with source and time. | OpenSanctions documentation on statements | Confirmed. Fields `dataset`, `first_seen`, `last_seen`. |
| Bellingcat's Auto Archiver preserves evidence automatically. | Project README | Confirmed. |
| PeQES is a research prototype from Ulm University (2021) that needs special processor technology. | Meißner, Engelmann, Kargl, Erb, ACM SAC '21, arXiv 2103.05544 | Confirmed. Built on Intel SGX. |
| Zeitwerk (Prototype Fund class 02) builds timestamp infrastructure. | Project README | Confirmed, with a caveat: it follows the OpenTimestamps model, not RFC 3161, and says not to rely on its receipts yet. |
| Celine Bencker's review: 104 studies, three meta-analyses, R code, coding scheme at osf.io/mcjsb. | Bencker, Tran, Roth, Nayman, Nater 2025, British Journal of Psychiatry, DOI 10.1192/bjp.2025.10311 | Confirmed from the article page. The OSF page itself could not be read. |
| A hash with a single-use, deleted random value may be considered anonymised, given a risk analysis and organisational measures. The position of a hash in a chain can reveal relationships. | AEPD and EDPS 2019, "Introduction to the hash function as a personal data pseudonymisation technique", joint paper of the Spanish data protection authority and the European Data Protection Supervisor ([EDPS page](https://edps.europa.eu/data-protection/our-work/publications/papers/introduction-hash-function-personal-data_en)) | Not yet verified. Title and year found on the EDPS website; the text was not read. |

## Tools that were looked at

The rows on DataLad, DVC and Dataverse UNF were checked on 30 November 2026 against the documentation of [`datalad drop`](https://docs.datalad.org/en/stable/generated/man/datalad-drop.html), [`dvc gc`](https://doc.dvc.org/command-reference/gc) and [UNF version 6](https://guides.dataverse.org/en/latest/developers/unf/unf-v6.html).

| Tool | What it does | Relation to Tidystudy |
|---|---|---|
| dtrackr (R) | counts exclusions inside a dplyr pipeline | works after import, does not know the raw data |
| daff, diffdf (R) | compare two tables | no source, no reasons, no record |
| CODECHECK | independent people re-run analyses | a shared part gives them a fixed starting point |
| renv, WORCS, workflowr | code and environment | complementary |
| Git, DataLad, DVC, Dolt | version whole files or tables | In Git and Dolt, deletion needs a history rewrite. DataLad and DVC can drop the content of a file while its hash stays in the history, but that hash covers all participants in the file. No proof for parts. |
| Dataverse UNF | fingerprint of the content of data | computed per variable and combined into one per file and one per dataset; nothing per value |
| OpenRefine | cleaning with a history | interactive tool, other approach |
| Zenodo | repository | published files are fixed; owner can delete for 30 days |

## Experiments

All experiments used synthetic data. The scripts are in the repository [experiments](https://github.com/Tidystudy/experiments). Its README states what each script showed when it was run again. The scripts are not a basis for the implementation.

| Experiment | Result | Caveat |
|---|---|---|
| Compare two fetches of the same data regardless of file format, encoding and row order (`compare-fetches/`) | 300 of 300 second fetches with changes of form only reported as equal. 300 of 300 second fetches with one real change found. | The data, the changes and the comparison were written together, so this is not an independent test. The test checks the verdict, not that the right value is named. |
| RFC 3161 request built in base R (`timestamp-request/`) | Byte-identical to the request from the `openssl` command line. | Only the request. Checking a token in R without system tools is open. |
| Proof for 2 of 5 shared files, checked independently in Python (`part-proof/`) | Works, and detects a changed file and a changed proof. | A simplified setup: one hash per file, a flat list instead of the planned Merkle tree, and a signing key. The design uses one hash per value and timestamps instead. |
| Compare two tables with a numeric tolerance (`table-diff/`) | Tells changes of form from changes of value in four cases. | The tolerance misses small real changes. The design keeps every value as delivered instead. |

## Checked on 29 November 2026

These three points were open. They were checked against the documentation and the source code named below; nothing was tested on a running server.

### Who can use the LimeSurvey interface

- RemoteControl 2 is off in a default installation. An administrator with the permission "Settings & Plugins" switches it on in the global settings, tab "Interfaces" ([manual](https://www.limesurvey.org/manual/RemoteControl_2_API), [global settings](https://www.limesurvey.org/manual/Global_settings)).
- After that, an account logs in with its own user name and password and has the same permissions as in the administration: `export_responses` needs the permission to export responses. `list_questions`, `get_question_properties` and `get_fieldmap` need the permission to read the survey content.
- Accounts in the LimeSurvey database and LDAP accounts can log in, and an LDAP account must name the plugin `AuthLDAP`. The manual says: "only AuthDB and AuthLDAP can be used to authenticate via remote control" ([authentication plugins](https://www.limesurvey.org/manual/Authentication_plugin_development)).
- Accounts that exist only through SAML, Shibboleth or a login of the web server cannot log in, and there is no login with a token alone. The newer REST interface accepts database accounts only.
- This was checked in the source of LimeSurvey 7.12.1 ([repository](https://github.com/LimeSurvey/LimeSurvey)). Not checked: which plans of the hosted LimeSurvey Cloud include the interface.

[ADR-0050](adr/0050-fetch-with-university-logins-in-limesurvey.md) proposes what follows from this.

### Whether Tidystudy fits the scope of rOpenSci

Tidystudy is borderline to likely in scope if the package is presented as a tool for data validation and reproducibility rather than as a LimeSurvey client. A pre-submission inquiry is advisable.

- The closest categories in the [policies](https://devguide.ropensci.org/softwarereview_policies.html) are "data validation and testing" and "field and laboratory reproducibility tools". "Data retrieval" packages "should do more than just download data".
- Packages "should solve a problem as broadly as possible". Support for one survey tool only is a risk, and `import()` for exported files answers part of it.
- Packages that handle personal data can get a closer review, and the policy asks for documented workflows for de-identification and secure storage.
- Accepted packages of a similar kind: qualtRics and ruODK (survey clients, data retrieval), assertr (data validation), targets (workflow).
- rOpenSci suggests a review before a CRAN release. The project follows this order.

### Whether an R package checks RFC 3161 tokens

No such package was found on CRAN, r-universe or GitHub.

- The `openssl` package checks certificates and plain signatures, but not the signed data of a timestamp token.
- `trustedtimestamping` on CRAN is not RFC 3161: it writes a hash to a blockchain.
- For the planned verifier in Python, `rfc3161-client` (Apache-2.0, maintained) checks tokens, including the certificate chain and the message imprint.

[ADR-0047](adr/0047-rfc-3161-timestamps-without-system-tools.md) describes what follows from this.

## Not yet verified

- A fetch from the LimeSurvey server of a university with an LDAP account.
- Whether ZPID, the Leibniz Institute for Psychology, would host or maintain an R package from outside.
- What the AEPD and EDPS paper on hashes (2019) says about salted hashes and about the position of a hash in a chain, as cited in [Trust model and privacy](design/trust-model-and-privacy.md). The title and the year were found on the EDPS website; the text of the paper was not read.
- The scope question at rOpenSci. Only a pre-submission inquiry settles it.
