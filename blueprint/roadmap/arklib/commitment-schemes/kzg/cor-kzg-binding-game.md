---
declaration: corollary
origin: cited
lean: KZG.evalBindingExperiment, KZG.evalBindingAdversary, KZG.evalBinding_le_tsdh, KZG.evalBinding_le_of_tsdh
statement: formalized
---

# KZG evaluation binding from $t$-SDH

In the evaluation-binding game the trapdoor $\tau$ is sampled uniformly from $\mathbb{F}^\times$, and the adversary $\mathcal{A}$ receives the keys and wins when it outputs two accepted openings of one commitment at one point with different values. Under the assumptions of Theorem [KZG evaluation binding, pointwise](thm-kzg-binding.md), the probability that $\mathcal{A}$ wins is at most the probability that the $t$-SDH adversary $\mathcal{B}$ wins, where $\mathcal{B}$ runs $\mathcal{A}$ once on its keys and applies the reduction of Theorem [KZG evaluation binding, pointwise](thm-kzg-binding.md). If every adversary in a class containing $\mathcal{B}$ wins the $t$-SDH game with probability at most $\varepsilon$, then $\mathcal{A}$ wins with probability at most $\varepsilon$.

## Depends on

- [KZG evaluation binding, pointwise](thm-kzg-binding.md)

## Lean

Stated as [`KZG.evalBindingExperiment`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.evalBindingExperiment), [`KZG.evalBindingAdversary`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.evalBindingAdversary), [`KZG.evalBinding_le_tsdh`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.evalBinding_le_tsdh), [`KZG.evalBinding_le_of_tsdh`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.evalBinding_le_of_tsdh); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: commitments/kzg.tex, line 70](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/commitments/kzg.tex#L70)
