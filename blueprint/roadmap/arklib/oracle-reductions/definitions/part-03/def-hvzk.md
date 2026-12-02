---
declaration: definition
origin: cited
lean: Reduction.HonestVerifierSimulator, Reduction.honestVerifierZeroKnowledgeWithSimulator, Reduction.honestVerifierZeroKnowledge, Reduction.honestVerifierErrorEnvelope
statement: formalized
---

# Honest-verifier zero knowledge (public-coin case) (Chiesa and Orrù 2025, Definition 7.3) (Chiesa and Yogev 2024, Definition 13.1.7)

Let $\mathbf{P}$ be the prover of an ordinary public-coin IP for relation $\mathcal{R}$, with honest-verifier view $\mathsf{View}_{\mathrm{IP}}(\mathbf{P},\mathbb{x},\mathbb{w})$ as in [Honest-verifier view (public-coin case) (Chiesa and Orrù 2025, Definition 7.2) (Chiesa and Yogev 2024, Definition 13.1.6)](def-ip-verifier-view.md). Write $\mathsf{Tr}$ for the space of complete protocol transcripts. The protocol has *statistical honest-verifier zero-knowledge error* $z_{\mathrm{IP}}:\mathcal X\to[0,\infty]$ if there exists a probabilistic simulator $\mathbf S$, taking only $\mathbb{x}\in\mathcal X$ as input and returning a view in $\mathcal X\times\mathsf{Tr}$, such that

$$
\forall(\mathbb{x},\mathbb{w})\in\mathcal{R},\qquad
\Delta\bigl(
\mathsf{View}_{\mathrm{IP}}(\mathbf{P},\mathbb{x},\mathbb{w}),\mathbf S(\mathbb{x})
\bigr)\leq z_{\mathrm{IP}}(\mathbb{x}).
$$

Fix a size function $|\cdot|:\mathcal X\to\mathbb N$. For an instance-size bound $n$, write

$$
z_{\mathrm{IP}}(n)
:=\sup\Bigl(\{0\}\cup\{z_{\mathrm{IP}}(\mathbb{x}):
\exists\mathbb{w},\ (\mathbb{x},\mathbb{w})\in\mathcal{R},
\ |\mathbb{x}|\le n\}\Bigr),
$$

with value $\infty$ when the set is unbounded. This is the maximum used in the cited definitions when it is attained, with value zero when there are no valid instances. Any upper bound for these errors also suffices in the theorems below. The same simulator then has error at most $z_{\mathrm{IP}}(n)$ on every valid pair of size at most $n$. Ordinary IP honest-verifier zero knowledge has no oracle-query parameter. No running-time requirement is imposed on the simulator.

## Depends on

- [Honest-verifier view (public-coin case) (Chiesa and Orrù 2025, Definition 7.2) (Chiesa and Yogev 2024, Definition 13.1.6)](def-ip-verifier-view.md)

## Lean

Formalized as [`Reduction.HonestVerifierSimulator`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.HonestVerifierSimulator), [`Reduction.honestVerifierZeroKnowledgeWithSimulator`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.honestVerifierZeroKnowledgeWithSimulator), [`Reduction.honestVerifierZeroKnowledge`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.honestVerifierZeroKnowledge), [`Reduction.honestVerifierErrorEnvelope`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.honestVerifierErrorEnvelope).

## Sources

- [ArkLib blueprint: oracle_reductions/security/zero-knowledge.tex, line 20](https://github.com/Verified-zkEVM/ArkLib/blob/71a6f3959b24b21f0693ed364663d3f947eb5b53/blueprint/src/oracle_reductions/security/zero-knowledge.tex#L20)
