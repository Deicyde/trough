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

- [ArkLib blueprint: oracle_reductions/defs.tex, line 608](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/oracle_reductions/defs.tex#L608)
