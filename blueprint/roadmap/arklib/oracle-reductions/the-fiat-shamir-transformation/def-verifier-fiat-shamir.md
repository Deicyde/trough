---
declaration: definition
origin: cited
lean: Verifier.fiatShamir
statement: formalized
---

# Fiat-Shamir Verifier Transformation

Given an interactive verifier $V$ for $\mathsf{pSpec}$, the transformation produces a non-interactive verifier

$$
V.\mathsf{fiatShamir} : \mathsf{NonInteractiveVerifier}\ (\forall i, \mathsf{pSpec}.\mathsf{Message}\ i)\ (\mathsf{oSpec} \mathrel{+} \mathsf{srVerifierMessageOracle}\ \mathsf{StmtIn}\ \mathsf{pSpec})\ \mathsf{StmtIn}\ \mathsf{StmtOut} .
$$

On a statement and a proof consisting of all prover messages, it derives the full transcript with $\mathsf{deriveTranscriptFS}$ and runs $V$'s verification on it.

## Depends on

- [Fiat-Shamir Transcript Derivation](def-derive-transcript-fs.md)

## Lean

Formalized as [`Verifier.fiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.fiatShamir).

## Sources

- [ArkLib blueprint: oracle_reductions/fiat_shamir.tex, line 111](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/fiat_shamir.tex#L111)
