---
declaration: definition
origin: cited
lean: NARG.Verifier.adaptiveNARGKnowledgeSoundnessQueryBoundedWithExtractor, Verifier.adaptiveNARGKnowledgeSoundnessQueryBoundedWithExtractor_iff_adaptive, NARG.Verifier.adaptiveNARGKnowledgeSoundnessQueryBounded, NARG.Extractor, NARG.Verifier.adaptiveNARGKnowledgeSoundness_iff_adaptiveNARGSoundness, NARG.Verifier.adaptiveNARGKnowledgeSoundnessQueryBounded_iff_adaptiveNARGSoundnessQueryBounded, adaptiveNARGKnowledgeSoundnessExp, nargKSFailEvent
statement: formalized
---

# Adaptive NARG knowledge soundness (Chiesa and Yogev 2024, Definition 7.1.5), adapted from (Chiesa and Orrù 2025, Definition 3.6)

Let $\mathcal{V}$ be a NARG verifier for relation $\mathcal{R}$, with oracle distribution $\mathcal{D}(\lambda,n)$ and the public parameter convention above.

A probabilistic straightline knowledge extractor $\mathcal E$ receives a statement $\mathbb{x}$, a NARG string $\pi$, and the prover and verifier public query–answer logs $\mathsf{tr}_{\tilde{\mathcal{P}}},\mathsf{tr}_{\mathcal{V}}$, and returns a candidate witness $\mathbb{w}$ for $\mathbb{x}$ or $\bot$. The extractor runs after the verifier, in the public-oracle state the verifier leaves. Besides these inputs, it may query the public oracles and use its own private randomness; it cannot invoke or rewind the malicious prover.

The verifier has *adaptive knowledge-soundness error* $\kappa_{\mathrm{NARG}}:\mathbb N^3\to[0,\infty]$ if there exists such an extractor $\mathcal E$ such that, for every security parameter $\lambda\in\mathbb N$, instance-size bound $n\in\mathbb N$, query budget $t\in\mathbb N$, and $t$-query malicious argument prover $\tilde{\mathcal{P}}$ ([Counted prover queries](def-counted-queries.md)),

$$
\Pr\left[\begin{array}{l|rl}
|\mathbb{x}|\le n
& 1. & \boldsymbol{f}\leftarrow\mathcal{D}(\lambda,n);\\
{}\land b=1
& 2. & (\mathbb{x},\pi)\xleftarrow{\mathsf{tr}_{\tilde{\mathcal{P}}}}\tilde{\mathcal{P}}^{\boldsymbol{f}};\\
{}\land (\mathbb{x},\mathbb{w})\notin\mathcal{R}
& 3. & b\xleftarrow{\mathsf{tr}_{\mathcal{V}}}\mathcal{V}^{\boldsymbol{f}}(\mathbb{x},\pi);\\
& 4. & \mathbb{w}\leftarrow\mathcal E^{\boldsymbol{f}}
(\mathbb{x},\pi,\mathsf{tr}_{\tilde{\mathcal{P}}},\mathsf{tr}_{\mathcal{V}})
\end{array}\right]\le\kappa_{\mathrm{NARG}}(\lambda,n,t).
$$

The annotated arrows record public query–answer logs. No running-time requirement is imposed, so this is a distributional notion: a theorem that claims the full notion of ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536)) or ([Chiesa and Yogev 2024](https://snargsbook.org/)) also needs a running-time bound for the same named extractor. The extractor interface follows ([Chiesa and Yogev 2024](https://snargsbook.org/), Definition 7.1.5), with one addition. ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Definition 3.6) gives the extractor only $(\mathbb{x},\pi,\mathsf{tr}_{\tilde{\mathcal{P}}})$, without the verifier log, so an extractor for that definition is also one for this definition, but not conversely. Neither source lets the extractor query the public oracles. ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Definition 3.6) says “deterministic”; we allow private randomness, which the paper's own extractor needs (its LookAhead step samples). In Lean, this definition is stated on the experiment above for a verifier given as a plain function. For a one-message interactive verifier, a theorem proves the definition equal to adaptive knowledge soundness of the one-message protocol.

## Depends on

- [Oracle computation with trace](../part-01/def-oracle-run.md)
- [Counted prover queries](def-counted-queries.md)

## Lean

Formalized as [`NARG.Verifier.adaptiveNARGKnowledgeSoundnessQueryBoundedWithExtractor`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/NARG.Verifier.adaptiveNARGKnowledgeSoundnessQueryBoundedWithExtractor), [`Verifier.adaptiveNARGKnowledgeSoundnessQueryBoundedWithExtractor_iff_adaptive`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Verifier.adaptiveNARGKnowledgeSoundnessQueryBoundedWithExtractor_iff_adaptive), [`NARG.Verifier.adaptiveNARGKnowledgeSoundnessQueryBounded`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/NARG.Verifier.adaptiveNARGKnowledgeSoundnessQueryBounded), [`NARG.Extractor`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/NARG.Extractor), [`NARG.Verifier.adaptiveNARGKnowledgeSoundness_iff_adaptiveNARGSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/NARG.Verifier.adaptiveNARGKnowledgeSoundness_iff_adaptiveNARGSoundness), [`NARG.Verifier.adaptiveNARGKnowledgeSoundnessQueryBounded_iff_adaptiveNARGSoundnessQueryBounded`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/NARG.Verifier.adaptiveNARGKnowledgeSoundnessQueryBounded_iff_adaptiveNARGSoundnessQueryBounded), [`adaptiveNARGKnowledgeSoundnessExp`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/adaptiveNARGKnowledgeSoundnessExp), [`nargKSFailEvent`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/nargKSFailEvent).

## Sources

- [ArkLib blueprint: oracle_reductions/security/adaptive-narg.tex, line 29](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/security/adaptive-narg.tex#L29)
