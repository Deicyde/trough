---
declaration: lemma
origin: cited
lean: Interactive.DuplexSponge.prEvent_playWordGame_not_collisionFree_le
statement: formalized
---

# Capacity collisions

A program with at most $q$ sponge queries leaves a capacity collision in the table of the word game with probability at most $q^2/|\Sigma|^{c}$.

## Depends on

- [Ideal permutation oracle distribution (Chiesa and Orrù 2025, Definition 4.2)](def-dsfs-oracle-distribution.md)

## Lean

Stated as [`Interactive.DuplexSponge.prEvent_playWordGame_not_collisionFree_le`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.prEvent_playWordGame_not_collisionFree_le); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 63](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/soundness.tex#L63)
