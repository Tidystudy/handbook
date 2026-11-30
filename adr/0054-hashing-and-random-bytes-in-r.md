# ADR-0054: Hashing and random bytes in the R package

- Status: accepted
- Date: 2026-11-30
- Source: [ADR-0030](0030-random-value-length-and-source.md), and the question of 29 November 2026 whether `openssl` makes a later compiled core harder
- Applies to: R package
- Decided: Tim, 2026-11-30

## Context

The record format needs two things from the R package: SHA-256 over bytes, and 32 random bytes from the operating system ([ADR-0030](0030-random-value-length-and-source.md)). The project prefers few dependencies. The question is whether a dependency on the `openssl` package causes trouble if the core later moves to C++ or Rust ([ADR-0058](0058-shared-compiled-core-for-a-later-python-package.md)).

The package has no compiled code today. It hashes with base R and has no source of random bytes yet.

### Measured

In containers (`rocker/r-ver`, Linux), on 29 November 2026:

| Check | R 4.4.2 | R 4.5.0 | R 4.6.2 |
|---|---|---|---|
| `tools::sha256sum(bytes = )` exists and is correct | no | yes | yes |
| `openssl::rand_bytes()` leaves the stream of `set.seed()` unchanged | yes | yes | yes |
| Reading `/dev/urandom` leaves the stream of `set.seed()` unchanged | yes | yes | yes |
| `sort(method = "radix")` sorts UTF-8 text by its bytes | yes | yes | yes |
| Default `sort()` sorts by bytes | no | no | no |

The full path from bytes to a hash of 32 bytes, on 30 November 2026 (R 4.6.2, `openssl` 2.6.0, inputs of 90 bytes):

| Source | 20,000 hashes | 200,000 hashes |
|---|---|---|
| Base R, result as text | 0.06 s | 0.71 s |
| Base R, result turned into bytes (the package today) | 0.29 s | 3.05 s |
| `openssl::sha256()`, result is bytes | 0.56 s | 5.59 s |

Base R returns the hash as text. Turning the text into bytes in R code costs four times as much as the hash. In use, base R is about twice as fast as `openssl`. Speed does not decide between the options.

Not measured: anything on Windows or macOS.

### Checked

On 30 November 2026, against the package index of CRAN and the documentation of Microsoft:

- `openssl` 2.6.0 imports one package, `askpass`. CRAN has binaries for Windows and macOS. A source install on Linux needs the OpenSSL headers.
- `httr` and `httr2` import `openssl`. `tidyverse` imports `httr`. Most R installations of researchers therefore have `openssl` already. The `curl` package imports nothing.
- `openssl` has no function that checks an RFC 3161 token. It offers building blocks: certificates and signature checks.
- CRAN offers binaries of `openssl` for R 4.5 to 4.7 on Windows and for R 4.5 and 4.6 on macOS. An older R gets no new binaries of any package.
- Ubuntu 24.04 ships R 4.3.3. Ubuntu 26.04 ships R 4.5.2.
- No data was found on which R versions researchers run.
- Base R has no function for random bytes from the operating system. On Linux and macOS a program can read `/dev/urandom`. On Windows the system function is `BCryptGenRandom`, which needs compiled code.

## Options

1. **`openssl` for both.** One dependency, one source. No minimum R version. The hash comes back as bytes. About half the speed of option 2.
2. **Base R for hashing, `openssl` for random bytes.** Needs R 4.5.0 or later (released in April 2025). The package stays pure R.
3. **No dependency.** Base R for hashing, and one small C file for random bytes: `BCryptGenRandom` on Windows, `getentropy` elsewhere. Needs R 4.5.0 or later. The package gets compiled code.

A call to PowerShell for random bytes on Windows is not an option: it is a system tool, and a university can block it.

## Arguments

The strongest points for and against each option:

| Option | For | Against |
|---|---|---|
| 1 | No minimum R version. One well-known library for the bytes that protect privacy. The hash needs no conversion. | Half the speed. Uses a package for a hash that R has. Support for older R is a claim that needs test runs on older R. |
| 2 | Fastest without compiled code. The dependency is on most machines already and does one thing. | Two sources. Excludes R older than 4.5.0, for a gain of a factor of two. |
| 3 | No dependency. A Linux user needs no system library. A hex decoder in C would remove most of the hashing time. | Hand-written C on the path that protects privacy. A development version from GitHub then needs Rtools on Windows, which hurts the trials before the CRAN release. A shared core would replace this code anyway. |

## Decision

Option 2. The R package requires R 4.5.0 or later. It hashes with `tools::sha256sum(bytes = )` and takes random bytes from `openssl::rand_bytes()`. Each sits behind one internal function, so that the source can change in one place.

Reasons:

1. **The dependency does not reach the record format.** The format needs SHA-256 and random bytes, nothing from OpenSSL. A core in Rust or C++ computes SHA-256 itself and asks the operating system for random bytes. The R package then drops `openssl`. So the dependency does not make a later move harder.
2. **The dependency costs little.** Most researchers have it installed. `fetch()` needs an HTTP package, and `httr2` brings `openssl` with it.
3. **Compiled code can wait.** Option 3 pays the cost of compiled code now, for 32 bytes. If [ADR-0058](0058-shared-compiled-core-for-a-later-python-package.md) leads to a shared core, compiled code arrives then, with its own build and tests.
4. **The minimum R version can go down later, not up.** Lowering it breaks nobody: the hash moves to `openssl` in one function, without a new dependency. Raising it later would lock out users who already work with the package. So the package starts with the higher minimum. It also tests one R version in CI, and a lower minimum would need more test runs.

Option 1 is close. The two differ only in the source of the hash, and with it in speed and in the minimum R version. If the trial groups run older R, option 1 becomes the better choice.

## Consequences

- Researchers with R older than 4.5.0 cannot install the package.
- A Linux user who installs `openssl` from source needs the OpenSSL headers. Binary packages for Linux, for example from Posit Package Manager, avoid this.
- Checking RFC 3161 tokens ([ADR-0047](0047-rfc-3161-timestamps-without-system-tools.md)) is a separate matter. Its proposed option does the full check in the verifier and needs no `openssl` in R.
- The package sorts with `method = "radix"` wherever the specification asks for byte order.

## Decide again when

- [ADR-0058](0058-shared-compiled-core-for-a-later-python-package.md) leads to a shared core. The core then provides the hash and the random bytes.
- Trial groups run R older than 4.5.0. Then the hash moves to `openssl` (option 1).
- Linux users without admin rights cannot install `openssl`. Then option 3 is worth its cost.

## Still to check

- Run the same checks on Windows and macOS.
- Ask which R versions the trial groups use.
