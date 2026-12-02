---
declaration: theorem
origin: cited
lean: KZG.evalBindingReduction, KZG.evalBindingReduction_wins, TSDH.experiment
statement: formalized
---

# KZG evaluation binding, pointwise

A $t$-SDH adversary receives the keys and outputs $(c,h)\in\mathbb{F}\times G_1$; it wins when $\tau+c\neq 0$ and $h=(\tau+c)^{-1}\cdot g_1$. Assume $e(g_1,g_2)\neq 0$ and that $g_1$ generates $G_1$. If two openings $(r_1,\pi_1)$ and $(r_2,\pi_2)$ of one commitment at one point $q$ are both accepted and $r_1\neq r_2$, then $(-q,(r_2-r_1)^{-1}\cdot(\pi_1-\pi_2))$ wins.

## Depends on

- [KZG commitment scheme](def-kzg.md)
- [Opening equation](lem-kzg-opening-eq.md)

## Lean

Stated as [`KZG.evalBindingReduction`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.evalBindingReduction), [`KZG.evalBindingReduction_wins`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.evalBindingReduction_wins), [`TSDH.experiment`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/TSDH.experiment); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: commitments/kzg.tex, line 60](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/commitments/kzg.tex#L60)
