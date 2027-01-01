---
declaration: theorem
origin: cited
lean: Arxiv.«2304.14167».sum_intersecting_card_le
statement: formalized
---

# Sum-intersecting families of positive integers

> A family $\mathcal{F}$ of subsets of $\{1, \dots, n\}$ is *sum-intersecting* if for every
> $A, B \in \mathcal{F}$ the intersection $A \cap B$ contains $x, y, z$ (not necessarily distinct)
> with $x + y = z$. Berger and Mani conjecture that every sum-intersecting family has at most
> $2^{n - 2}$ members. This would be tight, as the family of all sets containing $1$ and $2$ shows.
> They prove the weaker bound $0.32 \cdot 2^n$.
>
> *Reference:* [On sum-intersecting families of positive integers](https://arxiv.org/abs/2304.14167)
>
> **On sum-intersecting families of positive integers**
> by *Aaron Berger and Nitya Mani*

*Quoted from [FormalConjectures/Arxiv/2304.14167/SumIntersectingFamilies.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2304.14167/SumIntersectingFamilies.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2304.14167».sum_intersecting_card_le`

Open: stated without proof.

> **Berger and Mani's conjecture.** A sum-intersecting family of subsets of $\{1, \dots, n\}$ has
> at most $2^n / 4$ members.

```lean
theorem sum_intersecting_card_le (n : ℕ) (ℱ : Finset (Finset ℕ))
    (hsub : ℱ ⊆ (Finset.Icc 1 n).powerset) (h : IsSumIntersecting ℱ) :
    4 * ℱ.card ≤ 2 ^ n
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2304.14167/SumIntersectingFamilies.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2304.14167/SumIntersectingFamilies.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2304.14167/SumIntersectingFamilies.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2304.14167/SumIntersectingFamilies.lean)
- [On sum-intersecting families of positive integers](https://arxiv.org/abs/2304.14167)
