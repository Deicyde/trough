---
declaration: definition
origin: cited
lean: Interactive.DuplexSponge.Codec.PathBias, Interactive.DuplexSponge.Codec.PathBias.total, Interactive.DuplexSponge.Codec.PathBias.ofCloseToUniform
statement: formalized
---

# Decoder bias along a path

One list of allowances $\varepsilon_{\mathrm{cdc},i}$ bounds the decoder bias along every protocol branch. At verifier-message position $i$, the allowance bounds the statistical distance between a uniform verifier message and the decoding of a uniform encoding at that node. A branch can end before all allowances have been used. The total bound is $\sum_i\varepsilon_{\mathrm{cdc},i}$.

## Depends on

- [Codec (Chiesa and Orrù 2025, adapted from Definition 4.1)](../part-01/def-dsfs-codec.md)
- [Decoder bias (Chiesa and Orrù 2025, Definition 4.1)](../part-01/def-dsfs-decoder-bias.md)
- [Interaction-layer DSFS compiler (Chiesa and Orrù 2025, adapted from Construction 4.3)](../part-01/def-dsfs-interaction-compiler.md)

## Lean

Formalized as [`Interactive.DuplexSponge.Codec.PathBias`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Codec.PathBias), [`Interactive.DuplexSponge.Codec.PathBias.total`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Codec.PathBias.total), [`Interactive.DuplexSponge.Codec.PathBias.ofCloseToUniform`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Interactive.DuplexSponge.Codec.PathBias.ofCloseToUniform).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/zero-knowledge.tex, line 17](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/zero-knowledge.tex#L17)
