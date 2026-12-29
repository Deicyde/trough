---
declaration: theorem
origin: cited
lean: Interactive.DuplexSponge.randomSpongeOracle, Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_perfectCompleteness
statement: formalized
proof: formalized
---

# Interaction-layer DSFS perfect completeness with a random sponge

The random sponge draws $(h,p,p^{-1})$ once from $\mathcal{D}_{\mathfrak S}$ and answers every hash, forward and inverse query from that draw. The compiled prover draws the salt with a private-coin sampler that makes no ambient queries. If the source reduction has perfect completeness under fresh uniform verifier messages, the compiled reduction has perfect completeness against the random sponge.

## Depends on

- [Interaction-layer DSFS completeness at fixed salt and sponge oracles](thm-dsfs-interaction-completeness-fixed.md)
- [Ideal permutation oracle distribution (Chiesa and Orrù 2025, Definition 4.2)](def-dsfs-oracle-distribution.md)

## Proof

The random sponge never changes its draw. Hence every outcome against it is an outcome against the fixed realization drawn at the start, which lies in the support of $\mathcal{D}_{\mathfrak S}$. Every outcome with a sampled salt is an outcome at a salt in the support of the sampler. [Interaction-layer DSFS completeness at fixed salt and sponge oracles](thm-dsfs-interaction-completeness-fixed.md) gives perfect completeness at each such realization and salt.

## Lean

Formalized as [`Interactive.DuplexSponge.randomSpongeOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.randomSpongeOracle), [`Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_perfectCompleteness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Reduction.duplexSpongeFiatShamir_perfectCompleteness).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/transformation.tex, line 326](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/transformation.tex#L326)
