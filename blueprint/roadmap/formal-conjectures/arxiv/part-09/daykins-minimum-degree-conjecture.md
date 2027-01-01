---
declaration: theorem
origin: cited
lean: Arxiv.«2612.09658».daykin_minimum_degree, Arxiv.«2612.09658».daykin_minimum_degree.variants.three
statement: formalized
---

# Daykin's minimum degree conjecture

> A family $\mathcal{F}$ of subsets of an $n$-element set $X$ is *$r$-wise union* if no $r$ members of
> $\mathcal{F}$ (repetitions allowed) have union $X$. It is *covering* if its members have union $X$.
> The minimum degree of $\mathcal{F}$ is the least number of members of $\mathcal{F}$ that contain a
> given point of $X$.
>
> For $|Z| = r + 1$, the family of all sets meeting $Z$ in at most one point is covering and
> $r$-wise union, with minimum degree $2^{n - r - 1}$. Daykin conjectured in 1978 that this is
> optimal. Daykin and Frankl proved the conjecture for $r \ge 25$, and Frankl extended this to
> $r \ge 5$. Frankl and Wang prove the case $r = 4$. The case $r = 3$ remains open.
>
> *Reference:* [arxiv/2612.09658](https://arxiv.org/abs/2612.09658)
> **The Minimum Degree of Four-wise Union Families**
> by *Peter Frankl and Jian Wang*

*Quoted from [FormalConjectures/Arxiv/2612.09658/DaykinMinimumDegree.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.09658/DaykinMinimumDegree.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2612.09658».daykin_minimum_degree`

Open: stated without proof.

> Daykin's conjecture: if $r \ge 3$, $n \ge r + 1$, and $\mathcal{F}$ is a covering $r$-wise union
> family of subsets of an $n$-element set, then some point lies in at most $2^{n - r - 1}$ members of
> $\mathcal{F}$.

```lean
theorem daykin_minimum_degree (r n : ℕ) (hr : 3 ≤ r) (hn : r + 1 ≤ n)
    (ℱ : Finset (Finset (Fin n))) (hcov : IsCovering ℱ) (hunion : IsWiseUnion r ℱ) :
    ∃ x, ℱ.hypergraphDegree x ≤ 2 ^ (n - r - 1)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2612.09658/DaykinMinimumDegree.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.09658/DaykinMinimumDegree.lean#L58).

## `Arxiv.«2612.09658».daykin_minimum_degree.variants.three`

Open: stated without proof.

> The case $r = 3$ of Daykin's conjecture, the only case that remains open.

```lean
theorem daykin_minimum_degree.variants.three (n : ℕ) (hn : 4 ≤ n)
    (ℱ : Finset (Finset (Fin n))) (hcov : IsCovering ℱ) (hunion : IsWiseUnion 3 ℱ) :
    ∃ x, ℱ.hypergraphDegree x ≤ 2 ^ (n - 4)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2612.09658/DaykinMinimumDegree.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.09658/DaykinMinimumDegree.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.09658/DaykinMinimumDegree.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.09658/DaykinMinimumDegree.lean)
- [arxiv/2612.09658](https://arxiv.org/abs/2612.09658)
