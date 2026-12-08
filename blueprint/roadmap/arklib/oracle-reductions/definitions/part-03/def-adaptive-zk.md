---
declaration: definition
origin: cited
lean: Reduction.adaptiveNARGZeroKnowledgeWithSimulator, Reduction.adaptiveNARGZeroKnowledge, Reduction.NARGZKAdversary.HasAggregateQueryBound, Reduction.adaptiveNARGZKRealExp, Reduction.adaptiveNARGZKSimExp
statement: formalized
---

# Adaptive NARG zero knowledge (Chiesa and Orrù 2025, Definition 7.4) (Chiesa and Yogev 2024, Definition 7.1.8)

Let $\mathcal{R}\subseteq\mathcal X\times\mathcal W$ be a relation with instance-size function $|\cdot|:\mathcal X\to\mathbb N$. Let $\mathcal{D}(\lambda,n)$ be the oracle distribution for security parameter $\lambda$ and instance-size bound $n$, as in ([Chiesa and Yogev 2024](https://snargsbook.org/), Section 7.1, Definition 7.1.1) (version 1.2). Let $\mathcal{P}^{\boldsymbol{f}}(\mathbb{x},\mathbb{w})$ be the honest argument prover.

A NARG has *adaptive statistical zero-knowledge error* $z_{\mathrm{NARG}}:\mathbb N^3\to[0,\infty]$ if there exists a probabilistic simulator $\mathcal S$ such that, for every security parameter $\lambda\in\mathbb N$, instance-size bound $n\in\mathbb N$, query budget $t\in\mathbb N$, and probabilistic $t$-query adversary $\mathcal{A}$ whose output $(\mathbb{x},\mathbb{w},\mathsf{aux})$ always satisfies $(\mathbb{x},\mathbb{w})\in\mathcal{R}$ and $|\mathbb{x}|\le n$, the following two distributions are $z_{\mathrm{NARG}}(\lambda,n,t)$-close in statistical distance:

$$
\begin{aligned}
\mathcal{D}_{\mathrm{real}}(\mathcal{A})&:=
\left\{\mathsf{out}\;\middle|\;\begin{array}{l}
\boldsymbol{f}\leftarrow\mathcal{D}(\lambda,n);\\
(\mathbb{x},\mathbb{w},\mathsf{aux})\leftarrow\mathcal{A}^{\boldsymbol{f}};\\
\pi\leftarrow\mathcal{P}^{\boldsymbol{f}}(\mathbb{x},\mathbb{w});\\
\mathsf{out}\leftarrow\mathcal{A}^{\boldsymbol{f}}(\mathsf{aux},\pi)
\end{array}\right\},\\[6pt]
\mathcal{D}_{\mathrm{sim}}(\mathcal S,\mathcal{A})&:=
\left\{\mathsf{out}\;\middle|\;\begin{array}{l}
\boldsymbol{f}\leftarrow\mathcal{D}(\lambda,n);\\
(\mathbb{x},\mathbb{w},\mathsf{aux})\leftarrow\mathcal{A}^{\boldsymbol{f}};\\
(\pi,\mu)\leftarrow\mathcal S^{\boldsymbol{f}}(\mathbb{x});\\
\mathsf{out}\leftarrow\mathcal{A}^{\boldsymbol{f}[\mu]}(\mathsf{aux},\pi)
\end{array}\right\}.
\end{aligned}
$$

Besides the public parameters $(\lambda,n)$, the simulator receives only $\mathbb{x}$ and query access to the original $\boldsymbol{f}$. It returns a NARG string $\pi$ and programming data $\mu$. The notation $\boldsymbol{f}[\mu]$ denotes the public oracles obtained by applying the model's specified programming operation. The query budget counts the adversary's public queries across both stages, for every supplied NARG string and every sequence of oracle replies and private choices, including a separate bound on the first stage ([Counted prover queries](def-counted-queries.md)). One simulator family, depending on $(\lambda,n)$, works for all budgets and adversaries. No running-time requirement is imposed.

## Depends on

- [Oracle computation with trace](../part-01/def-oracle-run.md)
- [Counted prover queries](def-counted-queries.md)

## Lean

Formalized as [`Reduction.adaptiveNARGZeroKnowledgeWithSimulator`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.adaptiveNARGZeroKnowledgeWithSimulator), [`Reduction.adaptiveNARGZeroKnowledge`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.adaptiveNARGZeroKnowledge), [`Reduction.NARGZKAdversary.HasAggregateQueryBound`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.NARGZKAdversary.HasAggregateQueryBound), [`Reduction.adaptiveNARGZKRealExp`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.adaptiveNARGZKRealExp), [`Reduction.adaptiveNARGZKSimExp`](https://verified-zkevm.github.io/ArkLib/docs/find/#doc/Reduction.adaptiveNARGZKSimExp).

## Sources

- [ArkLib blueprint: oracle_reductions/security/zero-knowledge.tex, line 44](https://github.com/Verified-zkEVM/ArkLib/blob/30b8a9bbe53b192bede1b8e1a2940512073ffa4b/blueprint/src/oracle_reductions/security/zero-knowledge.tex#L44)
