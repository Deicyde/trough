---
declaration: definition
origin: cited
lean: IP.SRExtractor, IP.srKnowledgeSoundnessFailureProb, IP.srKnowledgeSoundness, IP.srKnowledgeSoundnessWithExtractor, IP.srKnowledgeSoundness_iff_srSoundness
statement: formalized
---

# State-restoration knowledge soundness (Chiesa and Yogev 2024, Definition 13.2.3), adapted from (Chiesa and Orrù 2025, Definition 3.14)

Fix a family of salt spaces $\mathsf{Salt}(s,n)$, public-coin IP verifiers $\mathbf{V}$, and verifier message function distributions $\mathcal{D}_{\mathrm{sr}}(s,n)$, with a common relation $\mathcal{R}\subseteq\mathcal X\times\mathcal W$ and size function $|\cdot|$. These public parameters may determine the protocol and message spaces and are supplied to all algorithms; we suppress them in algorithm calls. The verifier has *state-restoration knowledge-soundness error* $\kappa_{\mathrm{IP}}^{\mathrm{sr}}:\mathbb N^3\to[0,\infty]$ if there exists a probabilistic straightline knowledge extractor $\mathbf E^{\mathrm{sr}}$ such that, for every salt-size parameter $s\in\mathbb N$, instance-size bound $n\in\mathbb N$, move budget $t\in\mathbb N$ and every $t$-move malicious SR prover $\widetilde{\mathbf P}^{\mathrm{sr}}$,

$$
\Pr\left[\begin{array}{l|rl}
|\mathbb{x}|\le n\ \land\ b=1
& 1. & \boldsymbol{f}\leftarrow\mathcal{D}_{\mathrm{sr}}(s,n);\\
{}\land (\mathbb{x},\mathbb{w})\notin\mathcal{R}
& 2. & (\mathbb{x},\tau,\boldsymbol{\alpha},\boldsymbol{\rho})\xleftarrow{\mathsf{tr}^{\mathrm{sr}}}
\mathsf{Game}^{\mathrm{sr}}_{\mathrm{IP}}(s,\boldsymbol{f},\widetilde{\mathbf P}^{\mathrm{sr}});\\
& 3. & b\leftarrow\mathbf{V}(\mathbb{x},\boldsymbol{\alpha},\boldsymbol{\rho});\\
& 4. & \mathbb{w}\leftarrow\mathbf E^{\mathrm{sr}}
(\mathbb{x},\tau,\boldsymbol{\alpha},\boldsymbol{\rho},\mathsf{tr}^{\mathrm{sr}})
\end{array}\right]\le\kappa_{\mathrm{IP}}^{\mathrm{sr}}(s,n,t).
$$

The extractor receives the original statement $\mathbb{x}$, the chosen salt $\tau$ separately, all prover messages $\boldsymbol{\alpha}$, all verifier messages $\boldsymbol{\rho}$, and the prover's move–response trace $\mathsf{tr}^{\mathrm{sr}}$ from [IP state-restoration game (Chiesa and Orrù 2025, Definition 3.12) (Chiesa and Yogev 2024, Definition 13.2.1)](def-ip-state-restoration-game.md). It returns a witness for $\mathbb{x}$ or $\bot$, and may use fresh private randomness; by convention, $(\mathbb{x},\bot)\notin\mathcal{R}$.

One extractor family is chosen before all $s,n,t$ and adversaries. It may use the public salt-size and instance-size parameters, but not the move budget. The size restriction applies to the entire failure event, including missing witnesses. This is the information-theoretic straightline definition with the book's full-transcript extractor interface; no polynomial-time requirement is imposed, so a theorem that claims the full paper notion also needs a running-time bound for the same named extractor. ([Chiesa and Orrù 2025](https://eprint.iacr.org/2025/536), Definition 3.14) withholds the verifier messages $\boldsymbol{\rho}$ from the straightline extractor, so an extractor for that definition, which ignores them, is also one for this definition, but not conversely. The single-salt game specializes the paper's vector of per-round salts to a salt supplied from the first round, with no fresh later salts.

## Depends on

- [IP state-restoration game (Chiesa and Orrù 2025, Definition 3.12) (Chiesa and Yogev 2024, Definition 13.2.1)](def-ip-state-restoration-game.md)
- [Counted prover queries](../part-03/def-counted-queries.md)
- [Oracle computation with trace](../part-01/def-oracle-run.md)

## Lean

Formalized as [`IP.SRExtractor`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/IP.SRExtractor), [`IP.srKnowledgeSoundnessFailureProb`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/IP.srKnowledgeSoundnessFailureProb), [`IP.srKnowledgeSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/IP.srKnowledgeSoundness), [`IP.srKnowledgeSoundnessWithExtractor`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/IP.srKnowledgeSoundnessWithExtractor), [`IP.srKnowledgeSoundness_iff_srSoundness`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/IP.srKnowledgeSoundness_iff_srSoundness).

## Sources

- [ArkLib blueprint: oracle_reductions/security/state-restoration.tex, line 65](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/security/state-restoration.tex#L65)
