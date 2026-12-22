---
declaration: theorem
origin: cited
lean: Sumcheck.Spec.reduction_perfectCompleteness, Sumcheck.Spec.oracleReduction_perfectCompleteness
statement: formalized
---

# Perfect Completeness

The sum-check protocol satisfies perfect completeness. That is, for any valid input statement and oracle statement satisfying the input relation, the protocol accepts with probability 1.

## Depends on

- [Single Round Completeness](thm-sumcheck-single-round-completeness.md)

## Lean

Stated as [`Sumcheck.Spec.reduction_perfectCompleteness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Sumcheck.Spec.reduction_perfectCompleteness), [`Sumcheck.Spec.oracleReduction_perfectCompleteness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Sumcheck.Spec.oracleReduction_perfectCompleteness); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: proof_systems/sumcheck.tex, line 58](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/proof_systems/sumcheck.tex#L58)
