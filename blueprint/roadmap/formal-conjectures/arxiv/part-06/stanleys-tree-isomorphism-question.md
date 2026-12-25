---
declaration: theorem
origin: cited
lean: Arxiv.«2609.13464».stanley_tree_conjecture
statement: formalized
---

# Stanley's tree isomorphism question

> The chromatic symmetric function of a graph $G$ is the formal power series
> $X_G = \sum_{\kappa} \prod_{v} x_{\kappa(v)}$, summed over the proper colorings
> $\kappa : V \to \mathbb{N}$ of $G$. Richard Stanley asked whether every tree is determined up to
> isomorphism by $X_T$. The coefficient of the monomial $\prod_{c} x_c^{m_c}$ in $X_G$ is the number
> of proper colorings in which each color $c$ is used exactly $m_c$ times, and this is what is
> formalized here.
>
> The paper proves that a first-derivative invariant of $X_T$ separates a family of proper trees, and
> gives an equivalent form of Stanley's question in terms of that invariant. The general question
> stays open.
>
> *Reference:* [arxiv/2609.13464](https://arxiv.org/abs/2609.13464)
> **First-Derivative Chromatic Symmetric Reconstruction For Proper Trees**
> by *Saad A. Awan*

*Quoted from [FormalConjectures/Arxiv/2609.13464/StanleyTreeConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2609.13464/StanleyTreeConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2609.13464».stanley_tree_conjecture`

Open: stated without proof.

> **Stanley's tree isomorphism question.** If two trees have the same chromatic symmetric function,
> then they are isomorphic.

```lean
theorem stanley_tree_conjecture :
    ∀ {V W : Type} [Fintype V] [Fintype W]
      (T₁ : SimpleGraph V) (T₂ : SimpleGraph W),
      T₁.IsTree → T₂.IsTree →
      (∀ m : ℕ →₀ ℕ, chromaticSymmetricCoeff T₁ m = chromaticSymmetricCoeff T₂ m) →
      Nonempty (T₁ ≃g T₂)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2609.13464/StanleyTreeConjecture.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2609.13464/StanleyTreeConjecture.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2609.13464/StanleyTreeConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2609.13464/StanleyTreeConjecture.lean)
- [arxiv/2609.13464](https://arxiv.org/abs/2609.13464)
