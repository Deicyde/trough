---
declaration: definition
origin: cited
lean: OracleComp, simulateQ, OracleComp.withQueryLog
statement: formalized
---

# Oracle computation with trace

An oracle algorithm is an `OracleComp` computation. A query handler interprets its calls, possibly maintaining a lazy table as in [Lazy sampling table](def-lazy-sampling-table.md). Logging additionally records each query and answer in order, including repetitions; Lean uses such logs for extraction and backtracking. We write

$$
y\xleftarrow{T}\mathsf{Run}_{\mathsf{OracleSpec}}(\mathcal{A})
$$

to mean: run $\mathcal{A}$ with the specified oracle handler, return $y$, and record the ordered query-answer log $T$, including repeated queries. The log is distinct from the final cache.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`OracleComp`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleComp), [`simulateQ`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/simulateQ), [`OracleComp.withQueryLog`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleComp.withQueryLog).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 46](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/defs.tex#L46)
