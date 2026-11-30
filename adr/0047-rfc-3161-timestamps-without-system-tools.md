# ADR-0047: RFC 3161 timestamps in R without system tools

- Status: proposed
- Date: 2026-11-29
- Applies to: R package
- Decides: Tim

## Context

Timestamp services sign the hash of the latest log entry ([ADR-0015](0015-timestamp-the-latest-log-entry.md)). Tidystudy must install without admin rights and without special requirements (principle 7) ([Principles and constraints](../design/principles-and-constraints.md)). A search on 29 November 2026 found no R package that checks RFC 3161 tokens, on CRAN, r-universe or GitHub ([Evidence](../evidence.md)). An experiment built a request in base R that is byte-identical to the request from the `openssl` command line; checking a token in R without system tools is open ([Evidence](../evidence.md)). The experiment is unreviewed. The independent verifier in Python is part of the first version ([ADR-0005](0005-separate-python-verifier.md)).

## Options

1. **Request in base R, full check only in the verifier.** R sends the request, stores the token and checks only that the token contains the right hash. The Python verifier checks the signature.
2. **Full check in R with an existing package.** One tool does everything. No such package was found.
3. **Full check written in base R.** No dependency. Checking signatures by hand is a large effort and a security risk.

## Proposed decision

Option 1. The R package requests and stores tokens and does a basic check; the verifier does the full signature check.

## Consequences

- The R package installs without system tools on Windows and macOS. On Linux, a source install of `openssl` needs the OpenSSL headers ([ADR-0054](0054-hashing-and-random-bytes-in-r.md)).
- A user of the R package alone sees "timestamp received", not "timestamp checked".
- A full check needs the verifier, which supports [ADR-0005](0005-separate-python-verifier.md).
- A full check in R can be added later if a suitable package is found.

## Needs before deciding

- Review `rfc3161-client` for the verifier. It is a Python package under Apache-2.0 that checks RFC 3161 tokens.
- Review the request experiment in `timestamp-request/` of the [experiments](https://github.com/Tidystudy/experiments) repository.
