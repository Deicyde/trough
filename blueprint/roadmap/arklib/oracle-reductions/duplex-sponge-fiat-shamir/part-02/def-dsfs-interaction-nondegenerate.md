---
declaration: definition
origin: cited
lean: Interactive.DuplexSponge.NondegenerateRounds
statement: formalized
---

# Nondegenerate rounds

Along every protocol branch, adjacent moves must belong to different parties and every encoded prover message must have positive length. Either party may send the first or last move. These conditions give a full rate cursor at each positive-length verifier squeeze.

## Depends on

- [Interaction-layer DSFS compiler (Chiesa and Orrù 2025, adapted from Construction 4.3)](../part-01/def-dsfs-interaction-compiler.md)

## Lean

Formalized as [`Interactive.DuplexSponge.NondegenerateRounds`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.NondegenerateRounds).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/zero-knowledge.tex, line 6](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/dsfs/zero-knowledge.tex#L6)
