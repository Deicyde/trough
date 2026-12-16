---
declaration: definition
origin: cited
lean: Reduction.perfectCompleteness
statement: formalized
---

# Perfect Completeness

A reduction satisfies **perfect completeness** if it satisfies completeness with error $0$. This means that the probability of the reduction outputting a valid statement-witness pair is *exactly* 1 (instead of at least $1 - 0$).

## Depends on

- [Completeness](def-completeness.md)

## Lean

Formalized as [`Reduction.perfectCompleteness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.perfectCompleteness).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 568](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/oracle_reductions/defs.tex#L568)
