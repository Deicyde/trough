---
declaration: theorem
origin: cited
lean: Mathoverflow434093.mathoverflow_434093
statement: formalized
---

# Mathoverflow 434093

> Keller's conjecture concerns tilings of $\mathbb{R}^n$ by translates of the unit cube.
> This question asks for the analogous statement without requiring the cubes to be translates of
> one another. If $\mathbb{R}^n$ is covered by sets isometric to $[0,1]^n$ with pairwise disjoint
> interiors, must two of them share a complete $(n-1)$-dimensional face?
>
> Counterexamples to the original Keller conjecture give negative answers for $n\ge 8$, so the
> interesting dimensions are $1\le n\le 7$.
>
> *References:*
> - [mathoverflow/434093](https://mathoverflow.net/questions/434093), asked by user
>   [*Saúl RM*](https://mathoverflow.net/users/172802/sa%c3%bal-rm).

*Quoted from [FormalConjectures/Mathoverflow/434093.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/434093.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow434093.mathoverflow_434093`

Open: stated without proof.

> In every dimension $1\le n\le 7$, does every covering of $\mathbb{R}^n$ by sets isometric
> to the unit cube, with pairwise disjoint interiors, contain two distinct cubes sharing a
> complete facet?

```lean
theorem mathoverflow_434093 :
    ∀ n : ℕ, 1 ≤ n → n ≤ 7 → ∀ T : Set (Set (E n)),
      (∀ C ∈ T, Nonempty (unitCube n ≃ᵢ C)) →
      (⋃ C ∈ T, C) = Set.univ →
      T.Pairwise (fun C D => Disjoint (interior C) (interior D)) →
      ∃ C ∈ T, ∃ D ∈ T, C ≠ D ∧ ∃ F : Set (E n), IsFacet C F ∧ IsFacet D F
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Mathoverflow/434093.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/434093.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/434093.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/434093.lean)
- [mathoverflow/434093](https://mathoverflow.net/questions/434093)
