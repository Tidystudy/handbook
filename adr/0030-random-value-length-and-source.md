# ADR-0030: Random values are 256 bits from a generator seeded by the operating system

- Status: accepted
- Date: 2026-11-29
- Applies to: record format
- Decided: Tim, 2026-11-29

## Context

The random value keeps a value from being found by trying likely values. Someone who holds the leaf hash, the case and the variable must guess it. R's own generator is predictable after `set.seed()`, and drawing from it shifts the random stream of the analysis.

The hash is SHA-256. RFC 6962 (section 2.1) fixes SHA-256. The registry of RFC 9162 (section 10.2.1) starts with SHA-256 only. An RFC 3161 request names its hash algorithm in `MessageImprint` (section 2.4.1), and a service should refuse an unknown or weak one. Base R has `tools::sha256sum()` since R 4.5.0; Python has `hashlib.sha256`.

## Options

1. **128 bits.** NIST SP 800-132, section 5.1, requires at least 128 random bits, from an approved random bit generator, in the random input of password-based key derivation. The use differs, but it is a useful floor. Cost: less margin when one guess is tried against many leaf hashes.
2. **256 bits.** Equal to the hash length. The Python `secrets` documentation says 32 bytes were believed sufficient as of 2015. Cost: 16 more bytes per value in the raw store and in parts.

Sources in R:

- **`openssl::rand_bytes(n)`.** OpenSSL's default generator follows NIST SP 800-90A and seeds itself from the operating system (OpenSSL RAND(7)). Version 2.6.0 has CRAN binaries for Windows and macOS. On Linux it builds from source and needs the OpenSSL headers.
- **`sodium::random(n)`.** libsodium uses `RtlGenRandom()` on Windows and `getrandom` on Linux. Cost: same Linux need, less often installed.
- **Base R only.** `readBin("/dev/urandom", "raw", n)` works on Linux and macOS, not on Windows.

Python: `secrets.token_bytes(32)` uses the most secure source the operating system provides.

## Decision

256 bits (32 bytes) from a cryptographic generator seeded by the operating system: the operating system's source in Python, OpenSSL's generator in R. Python uses `secrets.token_bytes(32)`. R uses `openssl::rand_bytes(32)` ([ADR-0054](0054-hashing-and-random-bytes-in-r.md)). The specification defines every hash with the random value as an input, never as something the hash function creates. Test vectors list fixed random values, for example the bytes `00 01 … 1f`.

## Consequences

- The R package depends on `openssl` for random bytes only ([ADR-0054](0054-hashing-and-random-bytes-in-r.md)).
- A test must show that `set.seed(1); runif(1)` gives the same number with and without a call to `rand_bytes()` in between. [ADR-0054](0054-hashing-and-random-bytes-in-r.md) confirms this on Linux for R 4.4.2 to 4.6.2. Windows and macOS are not checked.
- `tools::sha256sum(bytes = )` exists and is correct from R 4.5.0 on ([ADR-0054](0054-hashing-and-random-bytes-in-r.md)).
- The random value is 64 hex characters in the raw store. [ADR-0033](0033-raw-store-file-type.md) should count it.

## Notes

Where the R package gets the hash function and the random bytes is a matter of the R package, not of the record format. See [ADR-0054](0054-hashing-and-random-bytes-in-r.md).
