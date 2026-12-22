---
declaration: definition
origin: cited
lean: Interactive.DuplexSponge.publicQueryCounts, Interactive.DuplexSponge.StaticCodec.permutationQueryCount, Interactive.DuplexSponge.StaticCodec.verifierQueryCount, Interactive.DuplexSponge.Codec.PositionBias.max, Interactive.DuplexSponge.Codec.PositionBias.total
statement: formalized
---

# Soundness budgets

One budget $t$ counts the adversary's hash, forward permutation and inverse permutation queries. Ambient queries and private coins are outside the budget. The DSFS verifier makes at most $L=1+\lceil\delta/r\rceil+\sum_j\lceil\ell_j/r \rceil$ sponge queries, where $\ell_j$ ranges over the encoded lengths of all moves. The decoder bias is charged $t\cdot\max_i\varepsilon_{\mathrm{cdc},i}+\sum_i\varepsilon_{\mathrm{cdc},i}$. The static codec uses one positional allowance for every possible prefix to that position.

## Depends on

- [Static codec and rate alignment](def-dsfs-interaction-static-codec.md)
- [Decoder bias along a path](../part-02/def-dsfs-interaction-decoder-bias.md)

## Lean

Formalized as [`Interactive.DuplexSponge.publicQueryCounts`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.publicQueryCounts), [`Interactive.DuplexSponge.StaticCodec.permutationQueryCount`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.StaticCodec.permutationQueryCount), [`Interactive.DuplexSponge.StaticCodec.verifierQueryCount`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.StaticCodec.verifierQueryCount), [`Interactive.DuplexSponge.Codec.PositionBias.max`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Codec.PositionBias.max), [`Interactive.DuplexSponge.Codec.PositionBias.total`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Codec.PositionBias.total).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/soundness.tex, line 33](https://github.com/Verified-zkEVM/ArkLib/blob/0dff5590c8f90e4849782d922f5b28b5704fdad9/blueprint/src/oracle_reductions/dsfs/soundness.tex#L33)
