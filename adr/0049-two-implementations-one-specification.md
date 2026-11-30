# ADR-0049: Two implementations against one specification, no shared core

- Status: accepted
- Date: 2026-11-29
- Applies to: record format, R package, verifier
- Decided: Tim, 2026-11-30

## Context

Tidystudy records each value (one answer of one case to one variable) as a leaf. The leaf hash is defined in the specification, section 3. All leaf hashes form a Merkle tree with one root hash. Every fetch appends leaves. On withdrawal, Tidystudy deletes the value and its random value but keeps the hash. A part carries selected values, their random values and the hashes that rebuild the root hash.

Two programs read this format: the R package (ADR-0004) and a separately written verifier in Python (ADR-0005). [ADR-0005](0005-separate-python-verifier.md) exists because a second, separately written implementation makes the check credible. Constraints: no server (ADR-0003), Apache-2.0, a review at rOpenSci before the first release on CRAN, install without admin rights, a team of one or two people.

This ADR answers two questions: one shared core or two implementations, and whether to use a Merkle tree library. It touches [ADR-0028](0028-relation-of-later-root-hash-to-earlier.md) and [ADR-0029](0029-encoding-and-domain-separation.md), which are decided separately. Scale: 1,000 cases × 500 variables = 500,000 leaves.

## Decision

For version 1, Tidystudy has two implementations, one in pure R and one in pure Python, against one written specification in the `spec` repository. They share only the test vectors. Neither implementation uses a Merkle tree library. The specification adopts the Merkle Tree Hash of RFC 9162, section 2.1, unchanged: SHA-256, prefix `0x00` for leaves, prefix `0x01` for inner nodes, and a split at the largest power of two smaller than the number of leaves. Tidystudy defines only the leaf data, which [ADR-0029](0029-encoding-and-domain-separation.md) fixes. The leaf hash `h = SHA-256(0x00 ‖ leaf data)` is then exactly the RFC leaf hash, and it stays valid after withdrawal. The R package hashes with base R and takes random bytes from the `openssl` package ([ADR-0054](0054-hashing-and-random-bytes-in-r.md)). For the record format, the verifier uses only Python's standard library (`hashlib`). Its timestamp checks may use one reviewed package ([ADR-0047](0047-rfc-3161-timestamps-without-system-tools.md)). An existing RFC 6962 implementation, such as Go's `transparency-dev/merkle`, serves as a third, test-only oracle. It is never a runtime dependency. Whether it runs in CI or produces vectors once is still open ([Open points](open-points.md)).

A shared compiled core for a later Python package is a separate question for the long term ([ADR-0058](0058-shared-compiled-core-for-a-later-python-package.md)).

Revisit this decision when one of these holds:

- The benchmark in the first step of the roadmap shows that pure R needs more than about 30 seconds to hash and build the tree for 500,000 leaves on a normal laptop. First try a small C routine inside the R package. Consider a shared core only after that.
- The R and Python code disagree in a released version even though both pass the test vectors.
- A third implementation becomes necessary, for example a verifier that runs in a web browser.
- A maintainer with Rust experience joins and the CRAN Rust rules have stayed stable for a year.

## Consequences

- The verifier is written separately. A bug in one implementation shows up as a disagreement with the other, not as the same wrong answer twice.
- A reviewer audits a short Python program against a public RFC and the Tidystudy specification. Its record-format code uses only the standard library. The timestamp check adds one reviewed package ([ADR-0047](0047-rfc-3161-timestamps-without-system-tools.md)).
- The tree code is small. sigstore-python checks RFC 6962 inclusion proofs in a 126-line file.
- Drift is the main risk. The test vectors must cover leaf encoding, root hashes for tree sizes 1 to at least 600, proofs for parts, consistency proofs and withdrawal. A cross-implementation CI job will run on every change once the verifier exists.
- The R package has no compiled code of its own. CRAN accepts it without a Rust toolchain, and an install from GitHub or r-universe also needs no compiler.
- Using RFC 9162 unchanged gives [ADR-0028](0028-relation-of-later-root-hash-to-earlier.md) a ready option: RFC consistency proofs work without extra design.
- RFC 9162 defines only single-leaf inclusion proofs. Tidystudy must specify the proof for a part itself. For version 0, [ADR-0053](0053-part-carries-all-leaf-hashes.md) decides it.
- With the RFC split, a tree built bottom-up that carries an unpaired node up one level gives the same root hash as the recursive definition. A local check confirmed this for 1 to 599 leaves. Implementations may build the tree either way.
- [ADR-0054](0054-hashing-and-random-bytes-in-r.md) reports R speed measured on Linux. Python hashes 500,000 leaves and builds the tree in about one second.

## Alternatives

**One shared core in Rust, used from R (extendr or savvy) and Python (PyO3 and maturin).** Loses on independence: the verifier would run the same code that wrote the record, which defeats [ADR-0005](0005-separate-python-verifier.md). Installation from CRAN is not the problem, because CRAN builds Windows and macOS binaries for Rust packages (for example `gifski`). The cost falls on the maintainer: vendored and xz-compressed crates, a source tarball that extendr warns may be rejected above 5 MB, tests with a cargo two to four years old, at most two build jobs, and the `rustc` version in the install log. A source install, which happens for older R versions and in the first days after a release, needs Rust. CRAN archived `string2path`, the package its own Rust guide cites as the example, in May 2026 for repeated policy violation. PyO3 is still at version 0.x and has had three minor releases in 2026. For one or two people this is a second toolchain and a larger supply chain for a task Python finishes in about a second. A core that the R package and a later Python package share, with the verifier kept separate, is the question of [ADR-0058](0058-shared-compiled-core-for-a-later-python-package.md).

**Shared Rust core for R only, separately written Python verifier.** Keeps independence but keeps all the Rust maintenance cost for R. It pays off only if pure R is too slow, which is the first revisit condition.

**Adopt a Merkle tree library.** No library fits in both languages. CRAN has no Merkle tree package. `pymerkle` is GPL-3.0-or-later, which does not fit an Apache-2.0 verifier, and it hashes raw entries without a documented way to add a stored leaf hash. `merkly` uses keccak-256 by default and does not document domain separation. `merkletools` had its last release in 2018. `rs_merkle` carries an unpaired node up one level (this matches the RFC root hash shape) but has no domain separation by default, no consistency proofs, and an undocumented proof byte format. `ct-merkle` follows RFC 6962 and has consistency proofs, but it is not audited, and it documents neither batch proofs nor input of a stored leaf hash. A library in one language would still need a matching implementation in the other.

**Design a new tree construction.** Loses because RFC 9162 already solves domain separation, the tree shape for any number of leaves and consistency proofs. It also has independent implementations that can serve as test oracles.

## Evidence

### A. Comparison by criterion

| Criterion | Two implementations (pure R + pure Python) | Shared Rust core | Source | Status |
|---|---|---|---|---|
| Independence of the verifier (ADR-0005) | Two code bases; disagreement reveals bugs | One code base; a shared bug passes both | [ADR-0005](0005-separate-python-verifier.md) | design argument |
| Drift risk | Real; controlled by test vectors and cross-implementation CI | Low | — | design argument |
| CRAN Rust rules | Not applicable | Vendor crates with `cargo vendor`, tar with xz; avoid downloads; list Rust authors in DESCRIPTION; test with cargo ≥ 2, ideally ≥ 4 years old; `-j 1` or `-j 2`; report `rustc` version | https://cran.r-project.org/web/packages/using_rust.html (page "Simplified 2023-07-13") | verified 2026-11-29 |
| CRAN size and threads | Not a concern | Tarball "should if possible not exceed 10MB"; never more than two threads | https://cran.r-project.org/web/packages/policies.html | verified 2026-11-29 |
| extendr tooling | Not applicable | rextendr 0.5.0 (2026-04-18); templates CRAN-ready except vendoring via `vendor_crates()`; built package above 5 MB may be rejected | https://cran.r-project.org/web/packages/rextendr/index.html ; https://cran.r-project.org/web/packages/rextendr/refman/rextendr.html | verified 2026-11-29 (vignette page itself returned 404) |
| savvy tooling | Not applicable | README requires R ≥ 4.5 and Rust ≥ 1.81; helper R package from r-universe; no CRAN guide found | https://github.com/yutannihilation/savvy ; https://stat.ethz.ch/pipermail/r-package-devel/2024q2/010901.html | verified 2026-11-29 |
| CRAN binaries for Rust packages | Not applicable | `gifski` (Rust) has Windows and macOS binaries for r-release and r-oldrel | https://cran.r-project.org/web/packages/gifski/index.html | verified 2026-11-29 |
| Rust in Rtools (source installs on Windows) | Not needed | Rtools45 lists no Rust toolchain | https://cran.r-project.org/bin/windows/Rtools/rtools45/rtools.html | verified 2026-11-29 |
| Precedent risk | — | `string2path` archived 2026-05-15 "for repeated policy violation"; reason not stated | https://cran.r-project.org/web/packages/string2path/index.html | verified 2026-11-29 (reason not verified) |
| rOpenSci stance | No issue | No Rust-specific rule found; dev guide says packages with "large amounts of compiled code" are "heavy" | https://devguide.ropensci.org/pkg_building.html ; https://devguide.ropensci.org/softwarereview_policies.html | verified 2026-11-29 |
| Python packaging | Pure Python wheel, `hashlib` only | maturin builds manylinux, macOS and Windows wheels; sdist installs need cargo | https://www.maturin.rs/distribution.html | verified 2026-11-29 (abi3 not covered on that page) |
| PyO3 stability | Not applicable | Still 0.x; 0.28.0 (2026-02-01), 0.29.0 (2026-06), 0.30.0 (2026-10-13) | https://pyo3.rs/main/changelog | verified 2026-11-29 |
| SHA-256 in base R | `tools::sha256sum(bytes=)` since R 4.5.0 | — | https://cran.r-project.org/doc/manuals/r-release/NEWS.html ; https://svn.r-project.org/R/tags/R-4-5-0/src/library/tools/man/sha256sum.Rd | verified 2026-11-29 |
| SHA-256 via `openssl` | 2.6.0 (2026-11-17), MIT, binaries for Windows and macOS; accepts raw vectors; vectorised only for character vectors | — | https://cran.r-project.org/web/packages/openssl/index.html ; https://search.r-project.org/CRAN/refmans/openssl/html/hash.html | verified 2026-11-29 |
| SHA-256 via `digest` / `sodium` | `digest` 0.6.39, GPL-2 \| GPL-3; `sodium` 1.4.0 (2024-12-16), MIT, needs libsodium | — | https://cran.r-project.org/web/packages/digest/index.html ; https://cran.r-project.org/web/packages/sodium/index.html | verified 2026-11-29 |
| Speed, Python | 500,000 leaves + tree ≈ 1 s (Python 3.11, local run) | — | https://docs.python.org/3/library/hashlib.html | verified 2026-11-29 (local benchmark) |
| Speed, pure R | Expected seconds, not measured | — | — | not verified |
| Supply chain | `openssl` (R) + Python standard library | Rust toolchain, vendored crates, extendr or savvy, PyO3, maturin | — | design argument |
| Auditability | Reviewer reads short Python against RFC + spec | Reviewer reads Rust plus two binding layers | https://github.com/sigstore/sigstore-python/blob/main/sigstore/_internal/merkle.py (126 lines) | verified 2026-11-29 |

### B. Library fit per candidate

| Candidate | Licence | Last release | Hash | Stored leaf hash as input | Leaf/node domain separation | Odd leaf count | Append | Inclusion | Multi-leaf | Consistency | Documented proof format | Source | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RFC 9162 §2.1 (construction) | IETF | Dec 2021, Experimental, obsoletes RFC 6962 | any; CT uses SHA-256 | yes (leaf hash is a node) | `0x00` / `0x01`, "required to give second preimage resistance" | split at largest power of two | yes | yes | no | yes | yes (algorithms) | https://www.rfc-editor.org/rfc/rfc9162.html | verified 2026-11-29 |
| transparency-dev/merkle (Go) | Apache-2.0 | v0.0.2, 2023-05-05 | pluggable `LogHasher`; `rfc6962` package | yes (`VerifyInclusion` takes `leafHash`) | yes (`HashLeaf` / `HashChildren`) | RFC split | yes (`compact`) | yes | no | yes | RFC algorithms | https://pkg.go.dev/github.com/transparency-dev/merkle/proof ; https://pkg.go.dev/github.com/transparency-dev/merkle?tab=versions | verified 2026-11-29 |
| rs_merkle (Rust) | MIT | 1.5.0, 2025-02-24 | configurable trait; SHA-256 | yes (`from_leaves` takes hashes) | no by default (overridable) | carries unpaired node up | yes (`append`, `commit`) | yes | yes | no | `to_bytes`, layout not documented | https://docs.rs/crate/rs_merkle/latest ; https://docs.rs/rs_merkle/latest/rs_merkle/trait.Hasher.html | verified 2026-11-29 |
| ct-merkle (Rust) | MIT or Apache-2.0 | 0.3.0, 2026-05-23 | generic `digest` | not documented (`HashableLeaf`) | RFC 6962 (prefix not shown in docs) | RFC split | yes (`push`) | yes | not documented | yes | serde for tree; proof bytes not documented | https://docs.rs/crate/ct-merkle/latest ; https://docs.rs/ct-merkle/latest/ct_merkle/ | verified 2026-11-29; "not audited" per README |
| sigstore-merkle (Rust) | not shown | 0.17.0 | SHA-256 | yes | `0x00` / `0x01` | RFC | no (verify only) | verify | no | verify | RFC | https://docs.rs/sigstore-merkle/latest/sigstore_merkle/ | verified 2026-11-29 (licence, date not verified) |
| pymerkle (Python) | GPL-3.0-or-later | 7.0.0, 2026-10-18 | SHA-2, SHA-3, keccak | not documented | `0x00` / `0x01`; can be disabled | RFC 9162 shape | yes | yes | no | yes | JSON `serialize` | https://pypi.org/project/pymerkle/ ; https://pymerkle.readthedocs.io/en/stable/api.html | verified 2026-11-29 |
| merkly (Python) | MIT | 1.0.2, 2023-12-31 | keccak-256 default | not documented | not documented | not documented | not documented | yes | no | no | no | https://pypi.org/project/merkly/ | verified 2026-11-29 |
| merkletools (Python) | MIT | 1.0.3, 2018-02-14 | not documented | not documented | not documented | not documented | — | — | — | — | — | https://pypi.org/pypi/merkletools/json | verified 2026-11-29 (features not verified) |
| sigstore-python `_internal/merkle.py` | Apache-2.0 (project) | — | SHA-256 | yes | `0x00` / `0x01` | RFC | no | verify only | no | no | private API | https://github.com/sigstore/sigstore-python/blob/main/sigstore/_internal/merkle.py | verified 2026-11-29 (licence not verified) |
| R / CRAN | — | — | — | — | — | — | — | — | — | — | — | search of cran.r-project.org found no Merkle tree package | not verified (absence) |

## Decided since

- **Proof for a part.** In version 0, a part carries all leaf hashes and the verifier rebuilds the root hash ([ADR-0053](0053-part-carries-all-leaf-hashes.md)).
- **Consistency between root hashes.** Log entries store the tree size, and RFC 9162 is the normative reference. Version 0 needs no separate consistency proof ([ADR-0028](0028-relation-of-later-root-hash-to-earlier.md)).
- **Leaf encoding.** Length-prefixed UTF-8 fields ([ADR-0029](0029-encoding-and-domain-separation.md)).
- **Minimum R version.** R 4.5.0 or later, with base R for the hash ([ADR-0054](0054-hashing-and-random-bytes-in-r.md)).
