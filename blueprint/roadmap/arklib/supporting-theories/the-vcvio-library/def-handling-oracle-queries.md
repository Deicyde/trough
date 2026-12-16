---
declaration: definition
origin: cited
lean: QueryImpl
statement: formalized
---

# Handling Oracle Queries

To run oracle computations, we need a way to handle (or implement) the oracle queries. A query implementation `QueryImpl spec m` maps every query $t$ to a computation in a monad $m$ returning an answer in `spec.Range t`. Depending on the monad, this allows various interpretations of the queries.

## Depends on

- [Specification of Oracles](def-oracle-spec.md)

## Lean

Formalized as [`QueryImpl`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/QueryImpl).

## Sources

- [ArkLib blueprint: vcv/defs.tex, line 60](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/vcv/defs.tex#L60)
