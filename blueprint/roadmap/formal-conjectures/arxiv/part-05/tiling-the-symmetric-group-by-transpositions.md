---
declaration: theorem
origin: cited
lean: Arxiv.«2506.00360».not_exists_tiling_T, Arxiv.«2506.00360».not_exists_tiling_Tstar
statement: formalized
---

# Tiling the symmetric group by transpositions

> For nonempty subsets $X$ and $Y$ of a group $G$, the pair $(X, Y)$ is a tiling of $G$ if every
> element of $G$ can be written uniquely as $x \cdot y$ with $x \in X$ and $y \in Y$. In 1966, Rothaus
> and Thompson asked whether $S_n$ admits a tiling $(T_n, Y)$, where $T_n$ consists of the identity
> and all transpositions. The paper proves a new necessary condition on $Y$, studies tilings by the
> set $T_n^*$ of all transpositions, and conjectures that for $n \ge 4$ neither $T_n$ nor $T_n^*$
> tiles $S_n$. The restriction $n \ge 4$ is needed: $T_3^*$ does tile $S_3$.
>
> *Reference:* [arxiv/2506.00360](https://arxiv.org/abs/2506.00360)
> **Tiling the symmetric group by transpositions**
> by *Teng Fang and Binzhou Xia*

*Quoted from [FormalConjectures/Arxiv/2506.00360/TilingTranspositions.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2506.00360/TilingTranspositions.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2506.00360».not_exists_tiling_T`

Open: stated without proof.

> **Conjecture**: for $n \ge 4$ there is no subset $Y$ of $S_n$ such that $(T_n, Y)$ is a tiling,
> where $T_n$ is the identity together with all transpositions.

```lean
theorem not_exists_tiling_T (n : ℕ) (hn : 4 ≤ n) :
    ¬ ∃ Y : Set (Equiv.Perm (Fin n)), IsTiling (T n) Y
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Arxiv/2506.00360/TilingTranspositions.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2506.00360/TilingTranspositions.lean#L56).

## `Arxiv.«2506.00360».not_exists_tiling_Tstar`

Open: stated without proof.

> **Conjecture**: for $n \ge 4$ there is no subset $Y$ of $S_n$ such that $(T_n^*, Y)$ is a
> tiling, where $T_n^*$ is the set of all transpositions.

```lean
theorem not_exists_tiling_Tstar (n : ℕ) (hn : 4 ≤ n) :
    ¬ ∃ Y : Set (Equiv.Perm (Fin n)), IsTiling (Tstar n) Y
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Arxiv/2506.00360/TilingTranspositions.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2506.00360/TilingTranspositions.lean#L63).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2506.00360/TilingTranspositions.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2506.00360/TilingTranspositions.lean)
- [arxiv/2506.00360](https://arxiv.org/abs/2506.00360)
