---
declaration: theorem
origin: cited
lean: Kourovka.«21.27».kourovka_21_27
statement: formalized
---

# Conjecture 21.27

> by T. C. Burness
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 21.27.
>
> - [LST20] M. Larsen, A. Shalev and P. H. Tiep, *Products of normal subsets and derangements*,
>   [arXiv:2003.12882](https://arxiv.org/abs/2003.12882) (2020).
> - [BF24] T. C. Burness and M. Fusari, *On derangements in simple permutation groups*,
>   [arXiv:2409.01043](https://arxiv.org/abs/2409.01043) (2024).

*Quoted from [FormalConjectures/Kourovka/21_27.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/21_27.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«21.27».kourovka_21_27`

Open: stated without proof.

> (M. Larsen, A. Shalev, P. H. Tiep). A permutation on a set $\Omega$ is called a derangement if it
> has no fixed points in $\Omega$. Let $G$ be a finite simple transitive permutation group. Is it
> true that every element in $G$ is the product of two derangements?
>
> A permutation group on $\Omega$ is a group acting faithfully on $\Omega$. Here "simple" means
> non-abelian simple, as in [LST20]: the hypothesis `∃ x y : G, x * y ≠ y * x` excludes the
> cyclic groups of prime order. (The cyclic group of order $2$ acting regularly on two points is a
> trivial exception: its only derangement squares to the identity.)
>
> The answer is "yes" for all sufficiently large finite simple transitive groups, as explained in
> [BF24] using results of [LST20], and for all finite simple primitive groups with soluble point
> stabilisers [BF24].

```lean
theorem kourovka_21_27 :
    ∀ (G : Type) (_ : Group G) (Ω : Type) (_ : MulAction G Ω), Finite G → IsSimpleGroup G →
      (∃ x y : G, x * y ≠ y * x) → FaithfulSMul G Ω → MulAction.IsPretransitive G Ω →
        ∀ g : G, ∃ a b : G, (∀ ω : Ω, a • ω ≠ ω) ∧ (∀ ω : Ω, b • ω ≠ ω) ∧ g = a * b
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_27.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/21_27.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_27.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/21_27.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
