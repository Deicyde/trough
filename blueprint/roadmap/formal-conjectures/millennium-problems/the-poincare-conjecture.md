---
declaration: theorem
origin: cited
lean: PoincareConjecture.poincare_conjecture, PoincareConjecture.poincare_conjecture.variants.dimension_two, PoincareConjecture.poincare_conjecture.variants.dimension_ge_five, PoincareConjecture.poincare_conjecture.variants.dimension_four, PoincareConjecture.poincare_conjecture.variants.smooth_for_three, PoincareConjecture.poincare_conjecture.variants.smooth_implication, PoincareConjecture.poincare_conjecture.variants.smooth_known_cases, PoincareConjecture.poincare_conjecture.variants.smooth_dimension_four, PoincareConjecture.poincare_conjecture.variants.smooth_other_cases
statement: formalized
---

# The Poincaré Conjecture

> References:
> - [Miln2022](https://www.claymath.org/wp-content/uploads/2022/06/poincare.pdf)
> - [Wang2017](https://annals.math.princeton.edu/2017/186-2/p03).
> - [mo296171](https://mathoverflow.net/questions/296171/unique-smooth-structure-on-3-manifolds)
> - [mathlib4](https://github.com/leanprover-community/mathlib4)
> - [OAI26a] OpenAI, *The exact Yamabe invariant of an exotic four-sphere*, OpenAI Math Release
>   preprint (December 4, 2026).
>   [PDF](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/paper.pdf)
> - [OAI26b] OpenAI, *Exotic four-spheres detected by Khovanov homology*, OpenAI Math Release
>   preprint (December 4, 2026).
>   [PDF](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf)
>
> The formalisations in this file are based on the ones written by Junyan Xu in Mathlib4.

*Quoted from [FormalConjectures/Millennium/Poincare.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Millennium/Poincare.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 9 research or textbook statements: 1 open, 3 solved and 5 textbook results.

## `PoincareConjecture.poincare_conjecture`

Solved: stated here without proof.

> The Millennium Problem, solved by Grigori Perelman in 2003: the Poincaré Conjecture holds.

```lean
theorem poincare_conjecture : ConjectureFor 3
```

Category `research solved`; AMS [54 General topology](../by-subject/part-02/54-general-topology/README.md), [57 Manifolds and cell complexes](../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/Millennium/Poincare.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Millennium/Poincare.lean#L58).

## `PoincareConjecture.poincare_conjecture.variants.dimension_two`

Textbook result, stated without proof.

> The Generalized Poincaré Conjecture holds for surfaces.

```lean
theorem poincare_conjecture.variants.dimension_two : ConjectureFor 2
```

Category `textbook`; AMS [54 General topology](../by-subject/part-02/54-general-topology/README.md), [57 Manifolds and cell complexes](../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/Millennium/Poincare.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Millennium/Poincare.lean#L65).

## `PoincareConjecture.poincare_conjecture.variants.dimension_ge_five`

Textbook result, stated without proof.

> The Generalized Poincaré Conjecture holds for dimensions at least 5.

```lean
theorem poincare_conjecture.variants.dimension_ge_five (n : ℕ) (hn : 5 ≤ n) : ConjectureFor n
```

Category `textbook`; AMS [54 General topology](../by-subject/part-02/54-general-topology/README.md), [57 Manifolds and cell complexes](../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/Millennium/Poincare.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Millennium/Poincare.lean#L72).

## `PoincareConjecture.poincare_conjecture.variants.dimension_four`

Textbook result, stated without proof.

> The Generalized Poincaré Conjecture holds in dimension 4.

```lean
theorem poincare_conjecture.variants.dimension_four : ConjectureFor 4
```

Category `textbook`; AMS [54 General topology](../by-subject/part-02/54-general-topology/README.md), [57 Manifolds and cell complexes](../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/Millennium/Poincare.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Millennium/Poincare.lean#L79).

## `PoincareConjecture.poincare_conjecture.variants.smooth_for_three`

Textbook result, stated without proof.

> A reformulation of the Millennium Problem in terms of smooth 3-folds.

```lean
theorem poincare_conjecture.variants.smooth_for_three : SmoothConjectureFor 3
```

Category `textbook`; AMS [54 General topology](../by-subject/part-02/54-general-topology/README.md), [57 Manifolds and cell complexes](../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/Millennium/Poincare.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Millennium/Poincare.lean#L93).

## `PoincareConjecture.poincare_conjecture.variants.smooth_implication`

Textbook result, stated without proof.

> The smooth formulation of the Millennium Problem implies the general case. This follows from
> the fact that every topological 3-fold admits a smooth structure [mo296171].

```lean
theorem poincare_conjecture.variants.smooth_implication (H : SmoothConjectureFor 3) :
    ConjectureFor 3
```

Category `textbook`; AMS [54 General topology](../by-subject/part-02/54-general-topology/README.md), [57 Manifolds and cell complexes](../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/Millennium/Poincare.lean, line 99](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Millennium/Poincare.lean#L99).

## `PoincareConjecture.poincare_conjecture.variants.smooth_known_cases`

Solved: stated here without proof.

> The smooth version of the Poincaré conjecture is known to hold in dimensions
> $1, 2, 3, 5, 6, 12, 56, 61$. See [Wang2017].

```lean
theorem poincare_conjecture.variants.smooth_known_cases (n : ℕ) (hn : n ∈ SmoothTrueValues) :
    SmoothConjectureFor n
```

Category `research solved`; AMS [54 General topology](../by-subject/part-02/54-general-topology/README.md), [57 Manifolds and cell complexes](../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/Millennium/Poincare.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Millennium/Poincare.lean#L109).

## `PoincareConjecture.poincare_conjecture.variants.smooth_dimension_four`

Solved: stated here; a Lean proof is at [https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Geometry/SmoothPoincare.lean#L71](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Geometry/SmoothPoincare.lean#L71).

> The smooth version of the conjecture fails in dimension $4$. [OAI26a, Theorem 1.1] constructs
> a smooth homotopy $4$-sphere $X$ with smooth Yamabe invariant $Y(X) = -8\sqrt{2}\pi$. The round
> $S^4$ has $Y(S^4) = 8\sqrt{6}\pi > 0$, so $X$ is not diffeomorphic to $S^4$. [OAI26b, Theorem 1.1]
> gives an independent counterexample using Khovanov homology. The linked Lean proof is from the
> same OpenAI release.

```lean
theorem poincare_conjecture.variants.smooth_dimension_four : ¬ SmoothConjectureFor 4
```

Category `research solved`; AMS [54 General topology](../by-subject/part-02/54-general-topology/README.md), [57 Manifolds and cell complexes](../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/Millennium/Poincare.lean, line 121](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Millennium/Poincare.lean#L121).

## `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases`

Open: stated without proof.

> It is conjectured that the only values of $n > 4$ for which the smooth version of the
> conjecture holds are $n = 5, 6, 12, 56, 61$. See Conjecture 1.17 in [Wang2017].

```lean
theorem poincare_conjecture.variants.smooth_other_cases (n : ℕ) (hn : n > 4)
    (hn' : n ∉ SmoothTrueValues) : ¬ SmoothConjectureFor n
```

Category `research open`; AMS [54 General topology](../by-subject/part-02/54-general-topology/README.md), [57 Manifolds and cell complexes](../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/Millennium/Poincare.lean, line 127](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Millennium/Poincare.lean#L127).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Millennium/Poincare.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Millennium/Poincare.lean)
- [Miln2022](https://www.claymath.org/wp-content/uploads/2022/06/poincare.pdf)
