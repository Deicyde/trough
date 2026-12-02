---
declaration: theorem
origin: cited
lean: Verifier.rbrKnowledgeSoundness_implies_rbrSoundness
statement: formalized
---

# RBR Knowledge Soundness Implies RBR Soundness

Round-by-round knowledge soundness for relations $\mathcal{R}_{\mathrm{in}}, \mathcal{R}_{\mathrm{out}}$ with error function $\epsilon$ implies round-by-round soundness for the induced languages (the statements that have some valid witness) with the same error function $\epsilon$.

## Depends on

- [Round-by-Round Knowledge Soundness](../part-02/def-round-by-round-knowledge-soundness.md)
- [Round-by-Round Soundness](../part-02/def-round-by-round-soundness.md)

## Lean

Stated as [`Verifier.rbrKnowledgeSoundness_implies_rbrSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.rbrKnowledgeSoundness_implies_rbrSoundness); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: oracle_reductions/defs.tex, line 906](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/defs.tex#L906)
