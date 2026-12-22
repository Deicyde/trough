---
declaration: definition
origin: cited
lean: Interactive.DuplexSponge.ChallengeSampler, Interactive.DuplexSponge.ChallengeSampler.uniform, Interactive.DuplexSponge.programmedRealization, Interactive.DuplexSponge.idealWorldWith, Interactive.DuplexSponge.zkSimulator
statement: formalized
---

# Zero-knowledge simulator (Chiesa and Orrù 2025, adapted from Construction 7.5)

Run the honest-verifier simulator on the instance. If it returns a view, sample a salt and replay the transcript on its protocol branch. Absorb every encoded prover message. For each verifier message, including a terminal one, check that a positive-length squeeze starts at an exhausted squeeze cursor (returning `none` otherwise), draw a decoder preimage, and program the forward permutation for its squeeze. Return the salt, the prover path, and the permutation program. The simulated world installs the program before the distinguisher resumes. Installation always succeeds and swaps permutation outputs so the installed map stays a bijection. If the honest-verifier simulator fails or a positive-length squeeze is misaligned, the compiled simulator returns `none`.

## Depends on

- [Interaction-layer DSFS compiler (Chiesa and Orrù 2025, adapted from Construction 4.3)](../part-01/def-dsfs-interaction-compiler.md)
- [Ideal permutation oracle distribution (Chiesa and Orrù 2025, Definition 4.2)](../part-01/def-dsfs-oracle-distribution.md)

## Lean

Formalized as [`Interactive.DuplexSponge.ChallengeSampler`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.ChallengeSampler), [`Interactive.DuplexSponge.ChallengeSampler.uniform`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.ChallengeSampler.uniform), [`Interactive.DuplexSponge.programmedRealization`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.programmedRealization), [`Interactive.DuplexSponge.idealWorldWith`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.idealWorldWith), [`Interactive.DuplexSponge.zkSimulator`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.zkSimulator).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/zero-knowledge.tex, line 31](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/dsfs/zero-knowledge.tex#L31)
