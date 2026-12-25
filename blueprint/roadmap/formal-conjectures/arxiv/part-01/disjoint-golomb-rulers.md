---
declaration: theorem
origin: cited
lean: Arxiv.«1405.4535».disjoint_golomb_rulers
statement: formalized
---

# Disjoint Golomb rulers

> A family of disjoint Golomb rulers consists of pairwise disjoint sets of marks, each with
> unique positive differences. Let $H(I,J)$ be the least positive interval size that contains
> $I$ disjoint rulers with $J$ marks each. The disjoint-ruler conjecture says that every set of
> $H(I,J)$ positive integers contains such a family.
>
> *References:*
> * B. Xiu, C. Fan and M. Liang,
>   [On Disjoint Golomb Rulers](https://arxiv.org/abs/1405.4535), Conjecture 1.
> * X. Xu, B. Xiu, C. Fan and M. Liang,
>   [Some constructive results on Disjoint Golomb Rulers](https://arxiv.org/abs/2409.14409),
>   Conjecture 1.

*Quoted from [FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 8 test statements and 2 API statements, counted here but not shown.

## `Arxiv.«1405.4535».disjoint_golomb_rulers`

Open: stated without proof.

> For positive $I$ and $J$, every set of $H(I,J)$ positive integers contains $I$ disjoint
> $J$-mark Golomb rulers. Here the minimum defining $H(I,J)$ is stated explicitly.

```lean
theorem disjoint_golomb_rulers :
    ∀ I J : ℕ, 0 < I → 0 < J →
      ∃ N : ℕ, IsLeastDGRScope I J N ∧
        ∀ A : Finset ℕ, (∀ a ∈ A, 0 < a) → A.card = N → HasDGRIn I J A
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean, line 133](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean#L133).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean)
- [On Disjoint Golomb Rulers](https://arxiv.org/abs/1405.4535)
