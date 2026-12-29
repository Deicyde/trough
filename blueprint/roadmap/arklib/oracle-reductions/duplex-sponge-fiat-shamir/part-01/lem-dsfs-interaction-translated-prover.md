---
declaration: lemma
origin: cited
lean: Interactive.DuplexSponge.d2sProver, Interactive.DuplexSponge.d2sProver_isQueryBound, Interactive.DuplexSponge.playNativeWordGame_challenge_eq_fiatShamir
statement: formalized
---

# Translated prover

With uniform verifier messages and uniform decoder preimages, the native word game with the direct verifier has the output law of the salted Fiat–Shamir soundness game against the D2S prover. This prover runs the adversary against a sponge simulator. BackTrack and cursor replay recover the key of an honest squeeze, whose blocks are read from the word for that key. The translated prover makes at most $t$ keyed queries.

## Depends on

- [Salted verifier](def-dsfs-interaction-salted-verifier.md)

## Lean

Stated as [`Interactive.DuplexSponge.d2sProver`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.d2sProver), [`Interactive.DuplexSponge.d2sProver_isQueryBound`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.d2sProver_isQueryBound), [`Interactive.DuplexSponge.playNativeWordGame_challenge_eq_fiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.playNativeWordGame_challenge_eq_fiatShamir); the blueprint marks no proof of it as formalized.

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 96](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/soundness.tex#L96)
