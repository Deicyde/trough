---
declaration: lemma
origin: cited
lean: Interactive.DuplexSponge.prEvent_idealProgram_le_historyGame
statement: formalized
---

# Ideal sponge to sampled histories

For a program with at most $q$ sponge queries, the probability of an ideal-world event is at most its probability on collision-free sampled histories plus $q^2/|\Sigma|^{c}$. The history game samples fresh sponge responses and records which blocks of a verifier message word each squeeze returns. The proof replaces the eager ideal world by the lazy sponge and compares its fresh draws until the first capacity collision.

## Depends on

- [Interaction-layer DSFS compiler (Chiesa and Orrù 2025, adapted from Construction 4.3)](def-dsfs-interaction-compiler.md)
- [Capacity collisions](lem-dsfs-interaction-collision.md)

## Lean

Stated as [`Interactive.DuplexSponge.prEvent_idealProgram_le_historyGame`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.prEvent_idealProgram_le_historyGame); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 51](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/dsfs/soundness.tex#L51)
