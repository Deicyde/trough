---
declaration: theorem
origin: cited
lean: InteractiveProtocol.compileFiatShamirBytes_perfectCompleteness, InteractiveProtocol.compileFiatShamirBytes_completeness, InteractiveProtocol.compileFiatShamir_completeness, InteractiveProtocol.compileFiatShamir_perfectCompleteness, fiatShamirSalted_completeness, canonicalFiatShamir_completeness_randomOracle, fiatShamir_completeness_randomOracle
statement: formalized
proof: formalized
---

# Completeness of basic Fiat–Shamir

If $\mathrm{IP}$ has completeness error at most $\epsilon\ge0$ for relation $\mathcal{R}$, then $\mathsf{FS}[\mathrm{IP},\delta]$ has completeness error at most $\epsilon$ in the oracle distribution of [Basic Fiat–Shamir oracle distribution (Chiesa and Orrù 2025, Eq. (4))](def-basic-fs-oracle-distribution.md). The prover and verifier use the same lazy Fiat–Shamir random oracle, with an initially empty query cache. The interactive and compiled experiments use the same ambient oracle handler and initial ambient-state distribution. The compiled prover draws the salt uniformly from the leading private-coin slot, followed by the ambient and Fiat–Shamir challenge oracles. Perfect completeness holds for every fixed verifier-message function shared by the prover and verifier.

## Depends on

- [Basic Fiat–Shamir (Chiesa and Orrù 2025, Construction 3.17) (Chiesa and Yogev 2024, Construction 14.1.1)](constr-basic-fiat-shamir.md)
- [Completeness](../definitions/part-02/def-completeness.md)

## Proof

For the quantitative bound, fix $(\mathbb{x},\mathbb{w})\in\mathcal{R}$ and condition on the sampled salt. During the argument prover's execution, the $i$-th verifier message is obtained from a round function that has not previously been queried. Its answer is therefore uniform in $\mathcal M_{\mathbf{V},i}$, independently of the preceding transcript. Induction over the message schedule shows that the transcript and ambient state at the end of the prover's execution have the same joint distribution as in the honest IP interaction. The argument verifier evaluates the same round functions at the same inputs, reconstructs this transcript, and runs the interactive verifier from that ambient state. The acceptance probability is at least $1-\epsilon$.

For perfect completeness, fix the salt and the verifier-message functions. Each answer given by a fixed function occurs with positive probability when the interactive verifier samples the corresponding message uniformly. Every resulting transcript and verifier starting state are therefore in the support of the interactive execution. Perfect interactive completeness gives acceptance with probability one, which is preserved by averaging over the salt and functions.

## Lean

Formalized as [`InteractiveProtocol.compileFiatShamirBytes_perfectCompleteness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.compileFiatShamirBytes_perfectCompleteness), [`InteractiveProtocol.compileFiatShamirBytes_completeness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.compileFiatShamirBytes_completeness), [`InteractiveProtocol.compileFiatShamir_completeness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.compileFiatShamir_completeness), [`InteractiveProtocol.compileFiatShamir_perfectCompleteness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/InteractiveProtocol.compileFiatShamir_perfectCompleteness), [`fiatShamirSalted_completeness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/fiatShamirSalted_completeness), [`canonicalFiatShamir_completeness_randomOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/canonicalFiatShamir_completeness_randomOracle), [`fiatShamir_completeness_randomOracle`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/fiatShamir_completeness_randomOracle).

## Sources

- [ArkLib blueprint: oracle_reductions/fiat_shamir_basic.tex, line 68](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/fiat_shamir_basic.tex#L68)
