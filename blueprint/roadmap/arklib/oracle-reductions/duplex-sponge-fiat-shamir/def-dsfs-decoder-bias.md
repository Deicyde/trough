---
declaration: definition
origin: cited
lean: ProtocolSpec.Codec.DecoderBias, ProtocolSpec.Codec.DecoderBias.ofCloseToUniform
statement: formalized
---

# Decoder bias (Chiesa and Orrù 2025, Definition 4.1)

A ***decoder bias*** for a codec $\mathsf{cdc}$ assigns to each $i\in I_V$ a bound $\varepsilon_{\mathrm{cdc},i}\ge 0$ such that

$$
\Delta\left(\mathsf{U}(\mathcal M_{\mathbf{V},i}),\psi_i(\mathsf{U}(\Sigma^{\ell_{\mathbf{V}}(i)}))\right)
\le\varepsilon_{\mathrm{cdc},i},
$$

where $\Delta\left(\cdot,\cdot\right)$ is the total-variation distance. A decoder whose pushforward of the uniform distribution is within $\epsilon$ of uniform in the sum of absolute point-mass differences has bias $\epsilon/2$.

## Depends on

- [Codec (Chiesa and Orrù 2025, adapted from Definition 4.1)](def-dsfs-codec.md)

## Lean

Formalized as [`ProtocolSpec.Codec.DecoderBias`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.Codec.DecoderBias), [`ProtocolSpec.Codec.DecoderBias.ofCloseToUniform`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.Codec.DecoderBias.ofCloseToUniform).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/transformation.tex, line 31](https://github.com/Verified-zkEVM/ArkLib/blob/deda46959a269473aa40b40a587028b86041a274/blueprint/src/oracle_reductions/dsfs/transformation.tex#L31)
