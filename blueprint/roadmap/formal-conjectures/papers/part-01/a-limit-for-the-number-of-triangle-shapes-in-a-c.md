---
declaration: theorem
origin: cited
lean: CubicalGridTriangles.normalized_count_has_limit
statement: formalized
---

# A limit for the number of triangle shapes in a cubical grid

> Let $a(n)$ count congruence classes of nondegenerate triangles with vertices in
> $\{0,\ldots,n\}^3$. Congruence is ordinary Euclidean congruence. Huber proves that
> $a(n)=\Theta(n^6/\sqrt{\log n})$ and asks whether the normalized count has a limit.
>
> The finite encoding below is the paper's exact formula: each coordinate contributes a
> triple of squared lengths, and three such contributions are added. Sorting identifies
> triangles with the same side lengths, and a strict Heron-polynomial inequality removes
> degenerate triangles.
>
> *References:*
> * F. Huber,
>   [Congruence Classes of Triangles in a Cubical Grid](https://zenodo.org/records/23158188),
>   version 2.0, October 5, 2026, exact encoding theorem and Perspective section.
> * [OEIS A400001](https://oeis.org/A400001), formerly A400663.

*Quoted from [FormalConjectures/Paper/CubicalGridTriangles.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/CubicalGridTriangles.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements, counted here but not shown.

## `CubicalGridTriangles.normalized_count_has_limit`

Open: stated without proof.

> Huber asks: "It is natural to ask whether" $a(n)\sqrt{\log n}/n^6$ "has a limit."
> Does this normalized number of congruence classes converge to a finite real number?

```lean
theorem normalized_count_has_limit :
    ∃ L : ℝ, Tendsto (fun n : ℕ =>
      (a n : ℝ) * Real.sqrt (Real.log (n : ℝ)) / (n : ℝ) ^ 6) atTop (𝓝 L)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [51 Geometry](../../by-subject/part-02/51-geometry/README.md). Declared in [FormalConjectures/Paper/CubicalGridTriangles.lean, line 166](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/CubicalGridTriangles.lean#L166).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/CubicalGridTriangles.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/CubicalGridTriangles.lean)
- [Congruence Classes of Triangles in a Cubical Grid](https://zenodo.org/records/23158188)
