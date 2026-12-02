---
declaration: lemma
origin: cited
lean: KZG.verifyOpening_eq
statement: formalized
---

# Opening equation

Assume $e(g_1,g_2)\neq 0$ and that $g_1$ generates $G_1$. If the verifier accepts $(C,q,r,\pi)$ under the verifier key for $\tau$, then $C-r\cdot g_1=(\tau-q)\cdot\pi$.

## Depends on

- [KZG commitment scheme](def-kzg.md)

## Lean

Stated as [`KZG.verifyOpening_eq`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.verifyOpening_eq); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: commitments/kzg.tex, line 52](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/commitments/kzg.tex#L52)
