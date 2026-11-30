# ADR-0029: Leaves use length-prefixed UTF-8 fields and the RFC 9162 tree

- Status: accepted
- Date: 2026-11-29
- Applies to: record format
- Decided: Tim, 2026-11-29

## Context

Base R and the Python standard library must produce the same bytes and root hash. The value stays as delivered (ADR-0010). An empty string and a missing value need different bytes (ADR-0031).

## Options

1. **Length-prefixed UTF-8 fields.** Each field is its byte length as a 4-byte big-endian integer, then its UTF-8 bytes. Base R: `charToRaw(enc2utf8(x))`, `writeBin(n, raw(), size = 4, endian = "big")`. Python: `str.encode("utf-8")`, `int.to_bytes(4, "big")`. No field can run into the next. Cost: a custom layout.
2. **Canonical JSON (RFC 8785).** Cost: base R has no JSON writer, Python's `json` does not implement RFC 8785, and keys sort by UTF-16 code units (section 3.2.3).
3. **Deterministic CBOR (RFC 8949, section 4.2.1).** Cost: neither base R nor the Python standard library has CBOR.

RFC 6962 (section 2.1) and RFC 9162 (section 2.1.1) hash a leaf as `HASH(0x00 || d)` and a node as `HASH(0x01 || left || right)`. This domain separation "is required to give second preimage resistance". For `n` leaves they split at `k`, the largest power of two smaller than `n`. Bitcoin instead duplicates the last node on odd levels, so `[A, B, C]` and `[A, B, C, C]` give the same root hash (CVE-2012-2459, per Bitcoin Optech).

## Decision

Option 1, the tree of RFC 9162, section 2.1.1, and SHA-256 (ADR-0030). The leaf also holds a source label.

```
leaf_hash  = SHA-256(0x00 || leaf_input)
leaf_input = 0x01                             format version
          || random value                     32 bytes
          || u32be(len(source))   || source
          || u32be(len(case))     || case
          || u32be(len(variable)) || variable
          || 0x01 || u32be(len(value)) || value   text delivered
           | 0x00                                 nothing delivered
node_hash  = SHA-256(0x01 || left || right)
empty tree = SHA-256("")
```

- The source is a short label that the researcher chooses at the first fetch or import, for example `survey-1`. It is not a URL or a file path.
- All text is UTF-8 without Unicode normalisation. Text from a non-UTF-8 source is decoded and re-encoded; that is not normalisation.
- Leaf order: leaves of earlier fetches come first. Within a fetch, new leaves sort by case, then variable, comparing UTF-8 bytes. A fetch or import has one source.

Computed with Python: random value `00 01 … 1f`, source `survey-1`, case `17`, variable `age`, value `34`:

```
leaf_input 01 000102…1e1f 00000008 7375727665792d31 00000002 3137 00000003 616765 01 00000002 3334
leaf_hash  bd5ad9e6173f0368fd337a1d321aff096946baef48139ec4dd0a762d7a471439
```

The [specification](https://github.com/Tidystudy/spec/blob/main/record-format.md), section 3, is the authority for these bytes. This record explains the choice.

## Consequences

- Case and variable names compare byte by byte. `Café` in NFC and NFD are two variables. R must read sources with `check.names = FALSE` and case numbers as text, so `017` stays `017`.
- R's `sort()` depends on the locale. `sort(method = "radix")` sorts UTF-8 text by its bytes in R 4.4.2 to 4.6.2 on Linux ([ADR-0054](0054-hashing-and-random-bytes-in-r.md)). A test vector must cover it.
- The leaf holds no time. A leaf index and the tree sizes in the log show its fetch (ADR-0028).
- A part shows the source label of every value it shares. How a source gets its label, and when a copied survey counts as the same source, is still open (ADR-0036).

