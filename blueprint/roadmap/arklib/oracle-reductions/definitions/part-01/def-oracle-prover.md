---
declaration: definition
origin: cited
lean: OracleProver
statement: formalized
---

# Type Signature of an Oracle Prover

An oracle prover is a prover whose input statement includes the underlying data for oracle statements, and whose output includes oracle statements. Formally, it is a prover with input statement type $\mathsf{StmtIn} \times (\forall i : \iota_{\mathsf{si}}, \mathsf{OStmtIn}(i))$ and output statement type $\mathsf{StmtOut} \times (\forall i : \iota_{\mathsf{so}}, \mathsf{OStmtOut}(i))$, where:

- $\mathsf{OStmtIn} : \iota_{\mathsf{si}} \to \mathsf{Type}$ are the input oracle statement types
- $\mathsf{OStmtOut} : \iota_{\mathsf{so}} \to \mathsf{Type}$ are the output oracle statement types

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`OracleProver`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleProver).

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 253](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/defs.tex#L253)
