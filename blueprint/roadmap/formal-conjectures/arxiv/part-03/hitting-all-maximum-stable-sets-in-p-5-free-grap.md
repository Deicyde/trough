---
declaration: theorem
origin: cited
lean: Arxiv.«2302.04986».eta_bounded_of_isAcyclic
statement: formalized
---

# Hitting all maximum stable sets in $P_5$-free graphs

> *Reference:* [arXiv:2302.04986](https://arxiv.org/abs/2302.04986)
>
> **Hitting all maximum stable sets in $P_5$-free graphs**
> by *Sepehr Hajebi, Yanjia Li, Sophie Spirkl*
>
> For a finite graph $G$, let $\eta(G)$ be the smallest size of a set of vertices meeting every
> maximum stable set of $G$. A class of graphs is $\eta$-bounded if $\eta(G) \le f(\omega(G))$ for
> some function $f$ and every graph $G$ in the class. The authors conjecture an analogue of the
> Gyárfás–Sumner conjecture: for every forest $H$, the class of $H$-free graphs is $\eta$-bounded.

*Quoted from [FormalConjectures/Arxiv/2302.04986/HittingMaximumStableSets.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2302.04986/HittingMaximumStableSets.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2302.04986».eta_bounded_of_isAcyclic`

Open: stated without proof.

> **Conjecture 1.8** (Hajebi, Li, Spirkl), the Gyárfás–Sumner conjecture for $\eta$-boundedness:
> for every forest $H$ there is a function $f : \mathbb{N} \to \mathbb{N}$ such that every $H$-free
> graph $G$ satisfies $\eta(G) \le f(\omega(G))$.

```lean
theorem eta_bounded_of_isAcyclic :
    ∀ {W : Type} [Fintype W] [DecidableEq W] (H : SimpleGraph W),
      H.IsAcyclic → ∃ f : ℕ → ℕ, IsEtaBoundedBy H f
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2302.04986/HittingMaximumStableSets.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2302.04986/HittingMaximumStableSets.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2302.04986/HittingMaximumStableSets.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2302.04986/HittingMaximumStableSets.lean)
- [arXiv:2302.04986](https://arxiv.org/abs/2302.04986)
