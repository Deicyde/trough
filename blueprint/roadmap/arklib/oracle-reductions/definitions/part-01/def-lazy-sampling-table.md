---
declaration: definition
origin: cited
lean: OracleSpec.QueryCache, OracleSpec.randomOracle
statement: formalized
---

# Lazy sampling table

For an oracle specification with sampleable answer types $A(q)$, a lazy sampling table $C$ is a partial map $C(q)\in\operatorname{Option}(A(q))$. Its domain

$$
\operatorname{dom}(C)=\{q\in Q\mid C(q)\text{ is defined}\}
$$

is the set of queries with stored answers. On query $q$, the uniform random-oracle handler returns the stored answer if $q\in\operatorname{dom}(C)$; otherwise it samples $a$ uniformly from $A(q)$, stores $C(q)=a$, and returns $a$. Lean's `QueryCache` imposes no finite-domain requirement, and `randomOracle` implements this cache-hit and cache-miss behavior.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`OracleSpec.QueryCache`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.QueryCache), [`OracleSpec.randomOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.randomOracle).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 30](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/defs.tex#L30)
