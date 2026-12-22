---
declaration: lemma
origin: cited
lean: Interactive.DuplexSponge.prEvent_nativeWordGameThen_word_le_challenge, Interactive.DuplexSponge.isChargeBound_nativeDirectLoggedPrefix, Interactive.DuplexSponge.nativeWordGameThen_challenge_eq_fiatShamirExtraction, Interactive.DuplexSponge.d2sProver_isQueryBound
statement: formalized
---

# Decoder-bias hop and translated prover for extraction

In the game of [Extraction hybrids](lem-dsfs-interaction-direct-extraction.md), replacing decoded uniform words by uniform verifier messages with uniform decoder preimages costs at most $t\cdot\max_i\varepsilon_{\mathrm{cdc},i}+\sum_i\varepsilon_{\mathrm{cdc},i}$. The resulting game has the output law of the salted Fiat–Shamir extraction experiment against the concrete D2S prover, which also forwards the original adversary's output and makes at most $t$ keyed queries.

## Depends on

- [Extraction hybrids](lem-dsfs-interaction-direct-extraction.md)
- [Decoder-bias hop](../part-01/lem-dsfs-interaction-bias-hop.md)
- [Translated prover](../part-01/lem-dsfs-interaction-translated-prover.md)

## Lean

Stated as [`Interactive.DuplexSponge.prEvent_nativeWordGameThen_word_le_challenge`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.prEvent_nativeWordGameThen_word_le_challenge), [`Interactive.DuplexSponge.isChargeBound_nativeDirectLoggedPrefix`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.isChargeBound_nativeDirectLoggedPrefix), [`Interactive.DuplexSponge.nativeWordGameThen_challenge_eq_fiatShamirExtraction`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.nativeWordGameThen_challenge_eq_fiatShamirExtraction), [`Interactive.DuplexSponge.d2sProver_isQueryBound`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.d2sProver_isQueryBound); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 259](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/dsfs/soundness.tex#L259)
