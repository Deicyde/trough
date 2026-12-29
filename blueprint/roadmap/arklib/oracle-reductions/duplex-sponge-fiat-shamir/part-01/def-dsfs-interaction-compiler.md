---
declaration: definition
origin: cited
lean: Interactive.DuplexSponge.Codec, Interactive.DuplexSponge.completeFromStart, Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamirForward, Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamir, Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir
statement: formalized
---

# Interaction-layer DSFS compiler (Chiesa and Orrù 2025, adapted from Construction 4.3)

The compiler takes an interaction-layer reduction over a protocol tree. A prover message can select which moves follow it. The codec assigns an encoding or a decoding to each occurrence of a message in the tree. A prover-message parser accepts exactly the encodings of that occurrence and recovers the original message. The prover initializes the sponge from the statement hash, samples and absorbs a salt, then follows the selected branch. It absorbs each encoded prover message and squeezes and decodes each verifier message. The prover runs the terminal computation and returns its output statement and witness locally. It sends the proof $\pi=(\tau,\mathsf{path})$, where $\mathsf{path}$ records the prover messages.

The prover in ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Construction 4.3) omits the final absorb and squeeze. This compiler absorbs the final prover message and derives every trailing verifier message. It executes the corresponding handlers and terminal computation before the verifier runs, so the verifier can observe their ambient oracle effects.

The compiled verifier reconstructs the transcript from the salt and the path using the hash and forward permutation oracles. It passes that transcript to the source verifier. The full public oracle also exposes the inverse permutation.

## Depends on

- [Codec (Chiesa and Orrù 2025, adapted from Definition 4.1)](def-dsfs-codec.md)
- [Ideal permutation oracle distribution (Chiesa and Orrù 2025, Definition 4.2)](def-dsfs-oracle-distribution.md)
- [Duplex-Sponge Fiat–Shamir (Chiesa and Orrù 2025, adapted from Construction 4.3)](constr-dsfs-transformation.md)

## Lean

Formalized as [`Interactive.DuplexSponge.Codec`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Codec), [`Interactive.DuplexSponge.completeFromStart`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.completeFromStart), [`Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamirForward`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamirForward), [`Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Verifier.duplexSpongeFiatShamir), [`Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/transformation.tex, line 270](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/transformation.tex#L270)
