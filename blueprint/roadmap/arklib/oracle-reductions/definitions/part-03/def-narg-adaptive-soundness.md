---
declaration: definition
origin: cited
lean: NARG.Verifier.adaptiveNARGSoundnessQueryBounded, Verifier.adaptiveNARGSoundnessQueryBounded_iff_adaptiveSoundnessQueryBounded, NARG.Prover, NARG.Verifier, Verifier.toNARG, adaptiveNARGSoundnessExp, nargSoundFailEvent
statement: formalized
---

# Adaptive NARG soundness (Chiesa and Orrù 2025, Definition 3.5) (Chiesa and Yogev 2024, Definition 7.1.4)

Let $\mathcal{V}$ be a NARG verifier for relation $\mathcal{R}$, with oracle distribution $\mathcal{D}$. The NARG has *adaptive soundness error* $\varepsilon_{\mathrm{NARG}}:\mathbb N^3\to[0,\infty]$ if, for every security parameter $\lambda\in\mathbb N$, instance-size bound $n\in\mathbb N$, query budget $t\in\mathbb N$, and $t$-query malicious argument prover $\tilde{\mathcal{P}}$ ([Counted prover queries](def-counted-queries.md)),

$$
\Pr\left[\begin{array}{l|rl}
|\mathbb{x}|\le n
& 1. & \boldsymbol{f}\leftarrow\mathcal{D}(\lambda,n);\\
{}\land\mathbb{x}\notin L(\mathcal{R})
& 2. & (\mathbb{x},\pi)\leftarrow\tilde{\mathcal{P}}^{\boldsymbol{f}};\\
{}\land b=1
& 3. & b\leftarrow\mathcal{V}^{\boldsymbol{f}}(\mathbb{x},\pi)
\end{array}\right]\le\varepsilon_{\mathrm{NARG}}(\lambda,n,t).
$$

In Lean, this definition is stated on the experiment above for a verifier given as a plain function, which depends on no protocol layer. For a one-message interactive verifier, a theorem proves the definition equal to adaptive soundness of the one-message protocol.

## Depends on

- [Oracle computation with trace](../part-01/def-oracle-run.md)
- [Counted prover queries](def-counted-queries.md)

## Lean

Formalized as [`NARG.Verifier.adaptiveNARGSoundnessQueryBounded`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/NARG.Verifier.adaptiveNARGSoundnessQueryBounded), [`Verifier.adaptiveNARGSoundnessQueryBounded_iff_adaptiveSoundnessQueryBounded`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.adaptiveNARGSoundnessQueryBounded_iff_adaptiveSoundnessQueryBounded), [`NARG.Prover`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/NARG.Prover), [`NARG.Verifier`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/NARG.Verifier), [`Verifier.toNARG`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.toNARG), [`adaptiveNARGSoundnessExp`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/adaptiveNARGSoundnessExp), [`nargSoundFailEvent`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/nargSoundFailEvent).

## Sources

- [ArkLib blueprint: oracle_reductions/security/adaptive-narg.tex, line 7](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/security/adaptive-narg.tex#L7)
