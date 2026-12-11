---
declaration: theorem
origin: cited
lean: ReinhardtConjecture.octagon_density, ReinhardtConjecture.reinhardt, ReinhardtConjecture.reinhardt_equality
statement: formalized
---

# The Reinhardt conjecture

> Reinhardt conjectured in 1934 that the *smoothed octagon* has the least greatest packing density
> among all centrally symmetric convex disks in the plane. The smoothed octagon is a regular octagon
> whose corners are cut off by arcs of hyperbolas. Its greatest packing density is
>
> $$\delta_{oct} = \frac{8 - 4\sqrt{2} - \log 2}{2\sqrt{2} - 1} = 0.902414\ldots,$$
>
> and the conjecture includes that it is the only worst disk up to affine maps.
> Mahler reached the same octagon independently in 1947.
>
> The definitions follow [HaVa24, Definition 2.1.1]. Points of the plane are `Fin 2 → ℝ`, and areas
> are Lebesgue measure. Since `Fin 2 → ℝ` carries the sup norm, the Euclidean disk is written out.
>
> *References:*
> - [Wikipedia, Smoothed octagon](https://en.wikipedia.org/wiki/Smoothed_octagon)
> - [Wikipedia, List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics)
> - [Re34] Reinhardt, K. _Über die dichteste gitterförmige Lagerung kongruenter Bereiche in der
>   Ebene und eine besondere Art konvexer Kurven_. Abh. Math. Sem. Univ. Hamburg 10 (1934), 216–230.
>   [doi:10.1007/BF02940676](https://doi.org/10.1007/BF02940676)
> - [Ma47] Mahler, K. _On the minimum determinant and the circumscribed hexagons of a convex
>   domain_. Proc. Kon. Ned. Akad. Wetensch. 50 (1947), 692–703.
> - [Ha11] Hales, T. C. _On the Reinhardt conjecture_. Vietnam J. Math. 39 (2011), 287–307.
>   [arXiv:1103.4518](https://arxiv.org/abs/1103.4518)
> - [HaVa24] Hales, T. C. and Vajjha, K. _Packings of smoothed polygons_ (2024).
>   [arXiv:2405.04331](https://arxiv.org/abs/2405.04331)
> - [The-Anh Vu-Le, Lean 4 proof of the Reinhardt conjecture](https://github.com/vltanh/lean4-smoothed-octagon/tree/9ba6bf8630c70d6a0f11ecfef15021cb83df8c40),
>   registered on Palomar as
>   [PALOMAR-2026-11-09-000008](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-09-000008)

*Quoted from [FormalConjectures/Wikipedia/ReinhardtConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ReinhardtConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 solved. It also has 1 test statement, counted here but not shown.

## `ReinhardtConjecture.octagon_density`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-09-000008](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-09-000008).

> The smoothed octagon is a centrally symmetric convex disk of greatest packing density
> $\delta_{oct} = (8 - 4\sqrt{2} - \log 2)/(2\sqrt{2} - 1)$ [Re34], [Ma47].

```lean
theorem octagon_density :
    IsConvexDisk smoothedOctagon ∧ (∀ x ∈ smoothedOctagon, -x ∈ smoothedOctagon) ∧
      greatestPackingDensity smoothedOctagon = (8 - 4 * √2 - Real.log 2) / (2 * √2 - 1)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/ReinhardtConjecture.lean, line 130](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ReinhardtConjecture.lean#L130).

## `ReinhardtConjecture.reinhardt`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-09-000008](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-09-000008).

> **The Reinhardt conjecture.** Every centrally symmetric convex disk in the plane has greatest
> packing density at least $\delta_{oct}$, the density of the smoothed octagon [Re34].

```lean
theorem reinhardt (K : Set (Fin 2 → ℝ)) (hK : IsConvexDisk K)
    (hsymm : ∃ c : Fin 2 → ℝ, ∀ x ∈ K, (2 : ℝ) • c - x ∈ K) :
    (8 - 4 * √2 - Real.log 2) / (2 * √2 - 1) ≤ greatestPackingDensity K
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/ReinhardtConjecture.lean, line 140](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ReinhardtConjecture.lean#L140).

## `ReinhardtConjecture.reinhardt_equality`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-09-000008](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-09-000008).

> **The equality case.** A centrally symmetric convex disk has greatest packing density
> $\delta_{oct}$ if and only if it is the image of the smoothed octagon under an invertible affine
> map of the plane [Re34].

```lean
theorem reinhardt_equality (K : Set (Fin 2 → ℝ)) (hK : IsConvexDisk K)
    (hsymm : ∃ c : Fin 2 → ℝ, ∀ x ∈ K, (2 : ℝ) • c - x ∈ K) :
    greatestPackingDensity K = (8 - 4 * √2 - Real.log 2) / (2 * √2 - 1) ↔
      ∃ A : (Fin 2 → ℝ) ≃ᵃ[ℝ] (Fin 2 → ℝ), K = A '' smoothedOctagon
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/ReinhardtConjecture.lean, line 151](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ReinhardtConjecture.lean#L151).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/ReinhardtConjecture.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/ReinhardtConjecture.lean)
- [Wikipedia, Smoothed octagon](https://en.wikipedia.org/wiki/Smoothed_octagon)
