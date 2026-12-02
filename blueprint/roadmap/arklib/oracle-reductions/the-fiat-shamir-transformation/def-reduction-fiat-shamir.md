---
declaration: definition
origin: cited
lean: Reduction.fiatShamir
statement: formalized
---

# Fiat-Shamir Reduction Transformation

Given an interactive reduction $R$ for $\mathsf{pSpec}$, its transform

$$
R.\mathsf{fiatShamir} : \mathsf{NonInteractiveReduction}\ (\forall i, \mathsf{pSpec}.\mathsf{Message}\ i)\ (\mathsf{oSpec} \mathrel{+} \mathsf{srVerifierMessageOracle}\ \mathsf{StmtIn}\ \mathsf{pSpec})\ \mathsf{StmtIn}\ \mathsf{WitIn}\ \mathsf{StmtOut}\ \mathsf{WitOut}
$$

applies the transformation to the prover and to the verifier of $R$.

## Depends on

- [Fiat-Shamir Prover Transformation](def-prover-fiat-shamir.md)
- [Fiat-Shamir Verifier Transformation](def-verifier-fiat-shamir.md)

## Lean

Formalized as [`Reduction.fiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.fiatShamir).

## Sources

- [ArkLib blueprint: oracle_reductions/fiat_shamir.tex, line 125](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/fiat_shamir.tex#L125)
