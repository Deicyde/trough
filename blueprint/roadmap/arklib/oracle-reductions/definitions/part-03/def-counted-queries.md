---
declaration: definition
origin: cited
lean: OracleComp.publicQuerySelector, Verifier.StateRestoration.isSrChallengeMove
statement: formalized
---

# Counted prover queries

An argument prover is *$t$-query* if it makes at most $t$ calls to the oracles designated by the experiment in every execution, for every sequence of oracle replies and private choices; repeated queries count again. Private coins do not contribute to the count.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`OracleComp.publicQuerySelector`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleComp.publicQuerySelector), [`Verifier.StateRestoration.isSrChallengeMove`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.StateRestoration.isSrChallengeMove).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 1130](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/defs.tex#L1130)
