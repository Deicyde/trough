---
declaration: definition
origin: cited
lean: ProtocolSpec.Codec, ProtocolSpec.HasProverMessageSize, ProtocolSpec.HasVerifierMessageSize, ProtocolSpec.Codec.mk'
statement: formalized
---

# Codec (Chiesa and Orrù 2025, adapted from Definition 4.1)

Let $\mathrm{IP}=(\mathbf{P},\mathbf{V})$ be a public-coin IP with prover-message positions $I_P$ and verifier-message positions $I_V$, and let $\Sigma$ be a finite alphabet. For each security parameter $\lambda$ and instance-size bound $n$, the ***codec*** $\mathsf{cdc}(\lambda,n)=(\ell_{\mathbf{P}},\ell_{\mathbf{V}},\vec{\varphi},\vec{\psi})$ specifies encoded lengths $\ell_{\mathbf{P}}(i),\ell_{\mathbf{V}}(i)$, injective encoders and surjective decoders

$$
\varphi_i:\mathcal M_{\mathbf{P},i}\hookrightarrow\Sigma^{\ell_{\mathbf{P}}(i)}
\quad(i\in I_P),\qquad
\psi_i:\Sigma^{\ell_{\mathbf{V}}(i)}\twoheadrightarrow\mathcal M_{\mathbf{V},i}
\quad(i\in I_V).
$$

## Depends on

- [Public-coin IP structure (Chiesa and Yogev 2024, Definition 13.1.3)](../../definitions/part-01/def-public-coin-ip-structure.md)

## Lean

Formalized as [`ProtocolSpec.Codec`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.Codec), [`ProtocolSpec.HasProverMessageSize`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.HasProverMessageSize), [`ProtocolSpec.HasVerifierMessageSize`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.HasVerifierMessageSize), [`ProtocolSpec.Codec.mk'`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/ProtocolSpec.Codec.mk').

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/transformation.tex, line 7](https://github.com/Verified-zkEVM/ArkLib/blob/8da4ebc873ed4851c620833ebf1aec727ceead78/blueprint/src/oracle_reductions/dsfs/transformation.tex#L7)
