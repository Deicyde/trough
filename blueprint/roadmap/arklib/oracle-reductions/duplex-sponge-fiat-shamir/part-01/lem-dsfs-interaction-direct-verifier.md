---
declaration: lemma
origin: cited
lean: Interactive.DuplexSponge.prEvent_historySoundness_le_nativeWordDirect
statement: formalized
---

# Direct verifier

For a rate-aligned static codec, the collision-free history game is dominated by the game that runs the concrete D2S adversary and the direct verifier. On a collision-free path, replaying the sampled table recovers the verifier's view. Completing the recorded squeeze histories into whole words preserves the returned rate units, so the word cache recovers the same view. Both verifiers decide from the same ambient state. In the D2S game the sponge reconstruction can then be removed by presampling the verifier's word queries.

## Depends on

- [Ideal sponge to sampled histories](lem-dsfs-interaction-word-game.md)
- [Static codec and rate alignment](def-dsfs-interaction-static-codec.md)
- [Salted verifier](def-dsfs-interaction-salted-verifier.md)

## Lean

Stated as [`Interactive.DuplexSponge.prEvent_historySoundness_le_nativeWordDirect`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.prEvent_historySoundness_le_nativeWordDirect); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 72](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/soundness.tex#L72)
