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

- [ArkLib blueprint: oracle_reductions/defs.tex, line 568](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/defs.tex#L568)
