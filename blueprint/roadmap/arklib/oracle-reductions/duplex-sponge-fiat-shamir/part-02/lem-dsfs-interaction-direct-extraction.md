---
declaration: lemma
origin: cited
lean: Interactive.DuplexSponge.prEvent_idealExtraction_le_native, Interactive.DuplexSponge.prEvent_trackedExtraction_le_nativeWordGame
statement: formalized
---

# Extraction hybrids

For a rate-aligned static codec with positive encoded lengths for verifier messages, the ideal extraction event is bounded by $(t+L)^2/|\Sigma|^{c}$ plus the event in the native word game. On collision-free histories the completed words give D2STrace the same rate units as the actual sponge log. This lets the reduction use the concrete D2S prover and direct verifier, then give $E$ their actual translated logs and the final keyed cache in the same ambient world.

## Depends on

- [DSFS extractor](def-dsfs-interaction-extractor.md)
- [Ideal sponge to sampled histories](../part-01/lem-dsfs-interaction-word-game.md)
- [Capacity collisions](../part-01/lem-dsfs-interaction-collision.md)
- [Direct verifier](../part-01/lem-dsfs-interaction-direct-verifier.md)

## Lean

Stated as [`Interactive.DuplexSponge.prEvent_idealExtraction_le_native`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.prEvent_idealExtraction_le_native), [`Interactive.DuplexSponge.prEvent_trackedExtraction_le_nativeWordGame`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.prEvent_trackedExtraction_le_nativeWordGame); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 244](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/dsfs/soundness.tex#L244)
