---
declaration: theorem
origin: cited
lean: Arxiv.«math.0406252».triangular_packing
statement: formalized
---

# Removing one ball from a triangular rack

> Arrange balls of unit diameter in $k$ rows of lengths $1,\ldots,k$. Their centers span
> an equilateral triangle of side $k-1$. The conjecture says that after removing one ball,
> no rearrangement puts all remaining centers in a smaller equilateral triangle.
>
> Oler proved optimality for the full array and asked about removing one point.
> Graham and Lubachevsky attribute the conjecture to Newman among others.
>
> *References:*
> - R. L. Graham and B. D. Lubachevsky,
>   [Dense Packings of Equal Disks in an Equilateral Triangle](https://arxiv.org/abs/math/0406252),
>   abstract and Sections 1 and 6.
> - N. Oler, [A finite packing problem](https://doi.org/10.4153/CMB-1961-018-7), p. 155.
> - P. Amore, [Circle packing in regular polygons](https://arxiv.org/abs/2212.12287), footnote 2.

*Quoted from [FormalConjectures/Arxiv/math.0406252/TriangularPacking.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/math.0406252/TriangularPacking.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«math.0406252».triangular_packing`

Open: stated without proof.

> For $k\ge 2$, any equilateral triangle containing $k(k+1)/2-1$ points at pairwise
> distances at least one has side length at least $k-1$.

```lean
theorem triangular_packing (k : ℕ) (hk : 2 ≤ k) (P : Finset ℝ²) (s : ℝ)
    (hP : P.card = Nat.triangular k - 1) (h : IsTriangularPacking P s) :
    (k : ℝ) - 1 ≤ s
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Arxiv/math.0406252/TriangularPacking.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/math.0406252/TriangularPacking.lean#L105).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/math.0406252/TriangularPacking.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/math.0406252/TriangularPacking.lean)
- [Dense Packings of Equal Disks in an Equilateral Triangle](https://arxiv.org/abs/math/0406252)
