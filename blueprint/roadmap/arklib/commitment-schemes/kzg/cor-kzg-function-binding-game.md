---
declaration: corollary
origin: cited
lean: KZG.functionBindingExperiment, KZG.functionBindingAdversary, KZG.functionBinding_le_arsdh, KZG.functionBinding_le_of_arsdh
statement: formalized
---

# KZG function binding from ARSDH

In the function-binding game the trapdoor is sampled as above, and the adversary $\mathcal{A}$ wins when it outputs a commitment and a list of accepted openings that no polynomial of degree at most $n$ fits. Under the assumptions of Theorem [KZG function binding, pointwise](thm-kzg-function-binding.md), the probability that $\mathcal{A}$ wins is at most the probability that the ARSDH adversary $\mathcal{B}$ wins, where $\mathcal{B}$ runs $\mathcal{A}$ once on its keys and applies the reduction of Theorem [KZG function binding, pointwise](thm-kzg-function-binding.md). If every adversary in a class containing $\mathcal{B}$ wins the ARSDH game with probability at most $\varepsilon$, then $\mathcal{A}$ wins with probability at most $\varepsilon$.

## Depends on

- [KZG function binding, pointwise](thm-kzg-function-binding.md)

## Lean

Stated as [`KZG.functionBindingExperiment`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.functionBindingExperiment), [`KZG.functionBindingAdversary`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.functionBindingAdversary), [`KZG.functionBinding_le_arsdh`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.functionBinding_le_arsdh), [`KZG.functionBinding_le_of_arsdh`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.functionBinding_le_of_arsdh); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: commitments/kzg.tex, line 99](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/commitments/kzg.tex#L99)
