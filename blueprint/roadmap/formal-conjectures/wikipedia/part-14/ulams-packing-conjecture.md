---
declaration: theorem
origin: cited
lean: UlamsPackingConjecture.ulam_packing_conjecture
statement: formalized
---

# Ulam's packing conjecture

> Ulam's packing conjecture, communicated by Stanisław Ulam to Martin Gardner in 1972, says that
> among all convex bodies in three-dimensional space, the ball is the hardest to pack: the optimal
> packing density of congruent copies of any convex body $K \subset \mathbb{R}^3$ is at least the
> optimal packing density of the ball, which by the Kepler conjecture (Hales, 1998) equals
> $\pi / \sqrt{18} \approx 0.7405$.
>
> Points of space are `EuclideanSpace ℝ (Fin 3)` and volumes are Lebesgue measure. The packing
> definitions are shared with `Wikipedia/ReinhardtConjecture` via
> `FormalConjecturesForMathlib.Geometry.Packing`, using large Euclidean balls as the exhausting
> regions.
>
> Note that optimal packing density is **not** affine invariant when congruent copies may be rotated:
> while an affine image of a sphere lattice packing gives an ellipsoid packing of the same density,
> Donev et al. [Do04] constructed periodic packings of congruent ellipsoids with density
> $\approx 0.7707$, strictly exceeding the sphere optimum. The conjecture is stated with a
> non-strict inequality because $K$ ranges over all convex bodies, including balls themselves.
>
> *References:*
> - [Wikipedia: Ulam's packing conjecture](https://en.wikipedia.org/wiki/Ulam%27s_packing_conjecture)
> - [Wikipedia: List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics)
> - [Ga95] M. Gardner, *New Mathematical Diversions* (revised edition), MAA, 1995, p. 251.
> - [Do04] A. Donev, F. H. Stillinger, P. M. Chaikin, and S. Torquato, *Unusually dense crystal
>   packings of ellipsoids*, Phys. Rev. Lett. 92 (2004), 255506.
>   [DOI](https://doi.org/10.1103/PhysRevLett.92.255506)
> - [Ka14] Y. Kallus, *The 3-ball is a local pessimum for packing*, Adv. Math. 264 (2014),
>   355–370. [arXiv:1212.2551](https://arxiv.org/abs/1212.2551)

*Quoted from [FormalConjectures/Wikipedia/UlamsPackingConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/UlamsPackingConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `UlamsPackingConjecture.ulam_packing_conjecture`

Open: stated without proof.

> **Ulam's packing conjecture.** Every convex body $K$ in three-dimensional space has optimal
> packing density at least that of the ball: the ball is the convex body that is hardest to pack.

```lean
theorem ulam_packing_conjecture (K : Set Space) (hK : IsConvexBody K) :
    optimalPackingDensity unitBall ≤ optimalPackingDensity K
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/UlamsPackingConjecture.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/UlamsPackingConjecture.lean#L78).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/UlamsPackingConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/UlamsPackingConjecture.lean)
- [Wikipedia: Ulam's packing conjecture](https://en.wikipedia.org/wiki/Ulam%27s_packing_conjecture)
