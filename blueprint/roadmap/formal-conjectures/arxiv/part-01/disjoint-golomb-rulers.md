---
declaration: theorem
origin: cited
lean: Arxiv.«1405.4535».disjoint_golomb_rulers, Arxiv.«1405.4535».H_succ_le, Arxiv.«1405.4535».regular_of_regular, Arxiv.«1405.4535».H_eq_mul_add_two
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
>   Conjectures 1, 2, 3 and 5.
>
> The declarations for Conjectures 2, 3 and 5 below share the predicates of Conjecture 1. A family
> is *regular* when the ambient interval of the family has size $I \cdot J$, so the equality
> $H(I,J) = I \cdot J$ says that a regular family exists.

*Quoted from [FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 4 open. It also has 8 test statements and 2 API statements, counted here but not shown.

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

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean, line 137](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean#L137).

## `Arxiv.«1405.4535».H_succ_le`

Open: stated without proof.

> **Conjecture 2** of Xu, Xiu, Fan and Liang. $H(I+1,J) \le H(I,J) + J$ for $I \ge 1$ and
> $J \ge 3$.

```lean
theorem H_succ_le (I J N M : ℕ) (hI : 1 ≤ I) (hJ : 3 ≤ J)
    (hN : IsLeastDGRScope I J N) (hM : IsLeastDGRScope (I + 1) J M) :
    M ≤ N + J
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean, line 146](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean#L146).

## `Arxiv.«1405.4535».regular_of_regular`

Open: stated without proof.

> **Conjecture 3** of Xu, Xiu, Fan and Liang. If $H(I_0,J) = I_0 J$, that is, a regular family
> exists for $(I_0,J)$, then $H(I,J) = IJ$ for every $I > I_0$.

```lean
theorem regular_of_regular (I₀ J I : ℕ) (h₀ : IsLeastDGRScope I₀ J (I₀ * J)) (hI : I₀ < I) :
    IsLeastDGRScope I J (I * J)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean, line 154](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean#L154).

## `Arxiv.«1405.4535».H_eq_mul_add_two`

Open: stated without proof.

> **Conjecture 5** of Xu, Xiu, Fan and Liang. $H(I, I+2) = I(I+2)$ for every $I \ge 4$. The paper
> notes that it holds for $I \in \{4,5,6,7\}$.

```lean
theorem H_eq_mul_add_two (I : ℕ) (hI : 4 ≤ I) :
    IsLeastDGRScope I (I + 2) (I * (I + 2))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean, line 161](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean#L161).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1405.4535/DisjointGolombRulers.lean)
- [On Disjoint Golomb Rulers](https://arxiv.org/abs/1405.4535)
