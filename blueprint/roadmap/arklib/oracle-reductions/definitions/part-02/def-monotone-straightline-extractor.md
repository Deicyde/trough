---
declaration: definition
origin: cited
lean: Verifier.Extractor.Straightline.IsMonotone
statement: formalized
---

# Monotone Straightline Extractor

A straightline extractor is **monotone** if, whenever the prover's and verifier's query logs are extended (as sublists), the probability that it returns a valid input witness does not decrease.

## Depends on

- [Straightline Extractor](def-straightline-extractor.md)

## Lean

Formalized as [`Verifier.Extractor.Straightline.IsMonotone`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.Extractor.Straightline.IsMonotone).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 608](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/defs.tex#L608)
