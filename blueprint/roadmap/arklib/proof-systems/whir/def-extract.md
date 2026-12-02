---
declaration: definition
origin: cited
lean: Domain.CosetFftDomain.twoNthRoot
statement: formalized
---

# extract

Let $\mathsf{extract}:\mathcal{L}^{2^{k+1}}\rightarrow \mathcal{L}^{2^k}$ be a function. There exists $x \in \mathcal{L}$, such that $y = x^{2^{k+1}}\in\mathcal{L}^{2^{k+1}}$. Then $\mathsf{extract}$ returns $z = \sqrt{y} = x^{2^k}\in\mathcal{L}^{2^k}$ such that $y = z^2$.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`Domain.CosetFftDomain.twoNthRoot`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Domain.CosetFftDomain.twoNthRoot).

## Sources

- [ArkLib blueprint: proof_systems/whir.tex, line 212](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/proof_systems/whir.tex#L212)
