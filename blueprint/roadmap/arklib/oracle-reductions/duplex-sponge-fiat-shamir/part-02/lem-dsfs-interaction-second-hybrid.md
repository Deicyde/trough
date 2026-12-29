---
declaration: lemma
origin: cited
lean: Interactive.DuplexSponge.ProgrammedHonestSponge.SamplesUniformPreimages, Interactive.DuplexSponge.ProgrammedHonestSponge.samplesUniformPreimages_uniform, Interactive.DuplexSponge.SecondHybrid.programmedHonestGame_tv_zkSimExp_le
statement: formalized
proof: formalized
---

# Programmed to simulated (Chiesa and Orrù 2025, adapted from Claims 7.9–7.11)

Suppose the reduction is honest-verifier zero knowledge with error $z_{\mathrm{IP}}$ in a stateless ambient world. Suppose also that the rounds are nondegenerate, the codec has decoder bias bounded along every branch, and the simulator samples a uniform decoder preimage for each verifier message. Then the statistical distance between the programmed honest game and the simulated experiment is at most $z_{\mathrm{IP}}+\sum_i\varepsilon_{\mathrm{cdc},i}$.

## Depends on

- [Honest-verifier zero knowledge (public-coin case) (Chiesa and Orrù 2025, Definition 7.3) (Chiesa and Yogev 2024, Definition 13.1.7)](../../definitions/part-03/def-hvzk.md)
- [Decoder bias along a path](def-dsfs-interaction-decoder-bias.md)
- [Nondegenerate rounds](def-dsfs-interaction-nondegenerate.md)
- [Zero-knowledge simulator (Chiesa and Orrù 2025, adapted from Construction 7.5)](def-dsfs-interaction-zk-simulator.md)
- [Real to programmed (Chiesa and Orrù 2025, adapted from Claims 7.6–7.8)](lem-dsfs-interaction-first-hybrid.md)

## Proof

Resampling a uniform encoding uniformly within its decoder fiber preserves its law. Replacing decoded messages by uniform verifier messages costs the corresponding allowances along the branch. Replacing the honest view by the simulated view costs the honest-verifier error. The compiled simulator reads the transcript from a successful view and propagates failure. The honest-verifier distance already charges such failures.

## Lean

Formalized as [`Interactive.DuplexSponge.ProgrammedHonestSponge.SamplesUniformPreimages`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.ProgrammedHonestSponge.SamplesUniformPreimages), [`Interactive.DuplexSponge.ProgrammedHonestSponge.samplesUniformPreimages_uniform`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.ProgrammedHonestSponge.samplesUniformPreimages_uniform), [`Interactive.DuplexSponge.SecondHybrid.programmedHonestGame_tv_zkSimExp_le`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.SecondHybrid.programmedHonestGame_tv_zkSimExp_le).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/zero-knowledge.tex, line 105](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/zero-knowledge.tex#L105)
