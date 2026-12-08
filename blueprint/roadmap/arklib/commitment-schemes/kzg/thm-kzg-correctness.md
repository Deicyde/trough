---
declaration: theorem
origin: cited
lean: KZG.verifyOpening_generateOpening
statement: formalized
---

# KZG correctness

For every trapdoor $\tau$, coefficient vector and point $q$, the verifier accepts the honest commitment, the value $f(q)$ and the honest opening proof.

## Depends on

- [KZG commitment scheme](def-kzg.md)

## Lean

Stated as [`KZG.verifyOpening_generateOpening`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/KZG.verifyOpening_generateOpening); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: commitments/kzg.tex, line 44](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/commitments/kzg.tex#L44)
