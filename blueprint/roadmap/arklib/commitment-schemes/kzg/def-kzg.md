---
declaration: definition
origin: cited
lean: KZG.committerKey, KZG.verifierKey, KZG.keygen, KZG.commit, KZG.generateOpening, KZG.verifyOpening
statement: formalized
---

# KZG commitment scheme

- **Key generation.** Sample a uniform nonzero $\tau\in\mathbb{F}$. The committer key is $(\tau^i\cdot g_1)_{i\leq n}$ and the verifier key is $(g_2,\tau\cdot g_2)$.
- **Commitment.** $C=\sum_{i\leq n}a_i\cdot(\tau^i\cdot g_1)=f(\tau)\cdot g_1$.
- **Opening.** To open at $q$ with value $r$, the prover sends one element $\pi\in G_1$, the commitment to the quotient $(f(X)-f(q))/(X-q)$.
- **Verification.** Accept when $e(C-r\cdot g_1,g_2)=e(\pi,\tau\cdot g_2-q\cdot g_2)$.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`KZG.committerKey`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.committerKey), [`KZG.verifierKey`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.verifierKey), [`KZG.keygen`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.keygen), [`KZG.commit`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.commit), [`KZG.generateOpening`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.generateOpening), [`KZG.verifyOpening`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.verifyOpening).

## Sources

- [ArkLib blueprint: commitments/kzg.tex, line 30](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/commitments/kzg.tex#L30)
