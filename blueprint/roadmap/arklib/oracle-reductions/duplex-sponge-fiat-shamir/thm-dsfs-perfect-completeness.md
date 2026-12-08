---
declaration: theorem
origin: cited
lean: DuplexSpongeFS.duplex_sponge_fiat_shamir_perfect_completeness, DuplexSpongeFS.duplex_sponge_fiat_shamir_bytes_perfect_completeness, InteractiveProtocol.PreservesTerminalState, OracleSpec.DuplexSpongeOracleFamily.sampleWithState, OracleSpec.DuplexSpongeOracleFamily.withStatefulOracle
statement: formalized
proof: formalized
---

# Perfect completeness of salted DSFS

Let $\mathrm{IP}$ be a public-coin IP with perfect completeness for $\mathcal{R}$, let $\mathsf{cdc}$ be a codec for $\mathrm{IP}$, and let $\delta$ be a nonnegative integer. The interactive and compiled experiments use the same stateful ambient oracle handler and initial ambient-state distribution. The compiled prover draws the salt uniformly from the leading private-coin slot, followed by the ambient and duplex-sponge oracles. Assume that the interactive prover's challenge handlers for any trailing verifier rounds omitted by the compiled prover preserve the ambient state. Then the argument $\mathsf{NARG}=\mathsf{DSFS}[\mathrm{IP},\mathsf{cdc},\delta]$ of [Duplex-Sponge Fiat–Shamir (Chiesa and Orrù 2025, Construction 4.3)](constr-dsfs-transformation.md) and its byte-facing version with a canonical serializer have perfect completeness for $\mathcal{R}$. In the $\mathcal{D}_{\mathfrak S}$-oracle model, for every $(\mathbb{x},\mathbb{w})\in\mathcal{R}$,

$$
\Pr\left[
\mathcal{V}^{h,p}(\mathbb{x},\pi)=1
\;\middle|\;
\begin{array}{l}
(h,p,p^{-1})\leftarrow\mathcal{D}_{\mathfrak S}\\
\pi\leftarrow\mathcal{P}^{h,p}(\mathbb{x},\mathbb{w})
\end{array}
\right]=1.
$$

## Depends on

- [Duplex-Sponge Fiat–Shamir (Chiesa and Orrù 2025, Construction 4.3)](constr-dsfs-transformation.md)
- [Completeness](../definitions/part-02/def-completeness.md)
- [NARG byte serialization](../the-fiat-shamir-transformation/def-narg-serializer.md)

## Proof

Fix $(\mathbb{x},\mathbb{w})\in\mathcal{R}$, a hash function $h$, a permutation $p$, and a salt $\tau$. The argument verifier reconstructs the verifier messages used by the honest argument prover and then computes any remaining verifier messages. The omitted challenge handlers preserve the ambient state at the start of verification. Each verifier message has positive probability under uniform sampling from its finite message space. Hence the joint support of the reconstructed transcript and the ambient state at verification is contained in the corresponding support of the honest IP execution. Perfect completeness of $\mathrm{IP}$ implies acceptance with probability one. Averaging over $h$, $p$, and $\tau$ proves the claim for the payload. Serialization preserves the same acceptance probability.

## Lean

Formalized as [`DuplexSpongeFS.duplex_sponge_fiat_shamir_perfect_completeness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DuplexSpongeFS.duplex_sponge_fiat_shamir_perfect_completeness), [`DuplexSpongeFS.duplex_sponge_fiat_shamir_bytes_perfect_completeness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/DuplexSpongeFS.duplex_sponge_fiat_shamir_bytes_perfect_completeness), [`InteractiveProtocol.PreservesTerminalState`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.PreservesTerminalState), [`OracleSpec.DuplexSpongeOracleFamily.sampleWithState`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.DuplexSpongeOracleFamily.sampleWithState), [`OracleSpec.DuplexSpongeOracleFamily.withStatefulOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/OracleSpec.DuplexSpongeOracleFamily.withStatefulOracle).

## Sources

- [ArkLib blueprint: oracle_reductions/dsfs/transformation.tex, line 110](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/dsfs/transformation.tex#L110)
