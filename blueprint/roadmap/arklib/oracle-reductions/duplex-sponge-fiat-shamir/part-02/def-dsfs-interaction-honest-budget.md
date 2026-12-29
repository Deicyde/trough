---
declaration: definition
origin: cited
lean: Interactive.DuplexSponge.Codec.HasHonestBudget, Interactive.DuplexSponge.rateBlocks, Interactive.DuplexSponge.HonestBudget.runProverFromStartTagged_bound
statement: formalized
---

# Honest permutation budget

An encoded move of length $\ell$ contributes at most $\lceil\ell/r\rceil$ permutation calls. Suppose $H_0$ bounds the sum of these costs along every branch of the source protocol, including all verifier messages. Then the compiled prover makes at most $H=\lceil\delta/r\rceil+H_0$ permutation calls. The codec specifies each encoded length at its node, so the costs and their sum can vary with the branch.

## Depends on

- [Interaction-layer DSFS compiler (Chiesa and Orrù 2025, adapted from Construction 4.3)](../part-01/def-dsfs-interaction-compiler.md)

## Lean

Formalized as [`Interactive.DuplexSponge.Codec.HasHonestBudget`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Codec.HasHonestBudget), [`Interactive.DuplexSponge.rateBlocks`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.rateBlocks), [`Interactive.DuplexSponge.HonestBudget.runProverFromStartTagged_bound`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.HonestBudget.runProverFromStartTagged_bound).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/zero-knowledge.tex, line 65](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/zero-knowledge.tex#L65)
