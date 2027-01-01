---
declaration: theorem
origin: cited
lean: Arxiv.«2612.03591».erdos_olson_threshold, Arxiv.«2612.03591».subocz_conjecture
statement: formalized
---

# Zero-sum free subset sums and Olson constants

> A finite subset $A$ of an abelian group is *zero-sum free* if no nonempty subset of $A$ sums to
> zero. The Olson constant $\mathrm{Ol}(G)$ of a finite abelian group $G$ is the least $k$ such that
> every $k$-element subset of $G$ contains a nonempty zero-sum subset.
>
> Erdős conjectured that every subset of a finite abelian group $G$ with at least $\sqrt{2|G|}$
> elements contains a nonempty zero-sum subset. Subocz conjectured in 2000 that cyclic groups
> maximize the Olson constant among finite abelian groups of the same order. Han, Liu and Zhong prove
> both statements for all sufficiently large orders, and determine $\mathrm{Ol}(C_n)$ exactly for all
> sufficiently large $n$. They also show that, for large $n$ in the exceptional set $\mathcal{E}$,
> noncyclic groups of order $n$ have strictly smaller Olson constant than the cyclic group. Both
> conjectures remain open for general orders.
>
> *Reference:* [arxiv/2612.03591](https://arxiv.org/abs/2612.03591)
> **Zero-Sum Free Subset Sums and Olson Constants**
> by *Dongchun Han, Chao Liu and Qinghai Zhong*

*Quoted from [FormalConjectures/Arxiv/2612.03591/OlsonConstants.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.03591/OlsonConstants.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 4 test statements and 5 API statements, counted here but not shown.

## `Arxiv.«2612.03591».erdos_olson_threshold`

Open: stated without proof.

> Erdős conjectured that every subset of a finite abelian group $G$ with at least $\sqrt{2|G|}$
> elements contains a nonempty zero-sum subset.

```lean
theorem erdos_olson_threshold :
    ∀ (G : Type) [AddCommGroup G] [Fintype G] (A : Finset G),
      Real.sqrt (2 * Fintype.card G) ≤ A.card → ¬ IsZeroSumFree A
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2612.03591/OlsonConstants.lean, line 157](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.03591/OlsonConstants.lean#L157).

## `Arxiv.«2612.03591».subocz_conjecture`

Open: stated without proof.

> Subocz's conjecture: among finite abelian groups of the same order, the cyclic group has the
> largest Olson constant.

```lean
theorem subocz_conjecture :
    ∀ (G : Type) [AddCommGroup G] [Fintype G],
      olsonConstant G ≤ olsonConstant (ZMod (Fintype.card G))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Arxiv/2612.03591/OlsonConstants.lean, line 167](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.03591/OlsonConstants.lean#L167).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.03591/OlsonConstants.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.03591/OlsonConstants.lean)
- [arxiv/2612.03591](https://arxiv.org/abs/2612.03591)
