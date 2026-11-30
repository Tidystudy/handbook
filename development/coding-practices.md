# Coding practices

These rules apply to all Tidystudy code: the R package, the planned Python verifier and the tools of the specification. A reviewer can check each rule on a change. Where a test enforces a rule, the rule names the test.

## Tests and the specification

1. Write the test first. A change starts with a failing test in its own commit. The [test plan](test-plan.md) says where the tests come from.
2. The specification decides. The code follows the [record format](https://github.com/Tidystudy/spec/blob/main/record-format.md) section by section, and its comments name the section. Where the specification says nothing, the code refuses or stops, and the gap becomes a question in [Open points](../adr/open-points.md).
3. Share test vectors, not code. The verifier will be written separately from the R package, and both must pass the same test vectors ([ADR-0005](../adr/0005-separate-python-verifier.md), [ADR-0049](../adr/0049-two-implementations-one-specification.md)).
4. Test what must fail. Each check has tests with input that is not valid. For a check of hashes, a test changes one bit of each hash and expects "not valid". Example: `test-part.R` in `tidystudy-r`.

## Checks in the code

5. Check every argument, including values that no caller should pass. Example: `record_cell()` once returned leaf 1 for the index 1.5. Now it refuses every index that is not a whole number inside the record.
6. Check the result. A function that returns a record checks the record against the rules of its columns. It also checks what must not have changed: a fetch only appends, and a withdrawal changes no leaf hash.
7. Keep three kinds of failure apart.

   | What happened | What the code does |
   |---|---|
   | A mistake in the code | It stops with an error. |
   | Input that is not valid, for example a fetch with the same case and variable twice | It refuses, changes nothing and says why. In R this is a condition of the class `tidystudy_refused`. |
   | A part or a record that does not pass its check | The check returns "not valid" with a reason and does not stop. |

   In R, "refused" and "not valid" are two different conditions. A low-level check of one value, such as a text, a kind or a random value, signals `tidystudy_not_valid` (`not_valid()` in `R/bytes.R`). The function that called it decides what that means: `record_fetch()` turns it into a refusal of the whole fetch with the class `tidystudy_refused` (`refuse()` in `R/record.R`), and `part_check()` turns it into the result "not valid" with a reason. At these points they catch `tidystudy_not_valid` alone, never every error, so that a mistake in the code never looks like input that is not valid. `part_check()` reports any other error with the reason "the check failed".
8. A check cannot be switched off. In Python, do not use `assert` for a check: `python -O` removes every `assert`, and the verifier could then say "valid" without checking. Use `if` and `raise`.
9. Limit what comes from outside. A size that comes from a file or from the network has a stated maximum and a test for it. Version 0 of the specification has no maximum yet for the tree size or for the number of earlier states in a part. See [Open points](../adr/open-points.md).

## Structure

10. Use one function for each outside source. Every hash goes through `sha256_raw()`, and every random byte through `random_bytes()`, so the source can change in one place ([ADR-0054](../adr/0054-hashing-and-random-bytes-in-r.md)).
11. Keep dependencies few, each with a reason. A new dependency needs a decision record first.
12. Do not rely on a default that depends on the machine. Sort with `method = "radix"` where the specification asks for byte order. Convert every text to UTF-8 before it is compared or hashed.
13. Say what a number counts. An index counts from 0, as in the specification; a position in R counts from 1. A name or a comment says which one a number is, and gives the unit of a size.
14. Comments say why. They use the terms of the [glossary](../glossary.md).

## What Tidystudy does not follow

Rules 5 to 9 and 11 come from [TigerStyle](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/TIGER_STYLE.md), the coding style of the TigerBeetle database. Tidystudy does not adopt the style as a whole. TigerStyle ranks its design goals as safety, then performance, then developer experience. Tidystudy leaves out these of its rules:

| Rule of TigerStyle | Why not here |
|---|---|
| No recursion | `root_of()` copies the recursive definition of RFC 9162, section 2.1.1, line for line, so a reviewer can check the code against that text. The depth is about 19 for 500,000 leaves. |
| At most 70 lines per function, and on average at least two assertions per function | Useful questions in a review, but not hard limits. |
| All memory allocated at startup, integer types of a fixed size, large arguments passed by pointer instead of copied | R gives no control over these. They matter again if a compiled core is built, which is an open question ([ADR-0058](../adr/0058-shared-compiled-core-for-a-later-python-package.md)). |
| Think about performance from the start, in the design phase | The specification is a draft, so the code is not tuned for speed. Speed is measured instead, and the numbers are in [ADR-0054](../adr/0054-hashing-and-random-bytes-in-r.md). |
