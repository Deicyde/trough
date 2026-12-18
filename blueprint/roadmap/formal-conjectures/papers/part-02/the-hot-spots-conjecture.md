---
declaration: theorem
origin: cited
lean: HotSpots.hot_spots_conjecture, HotSpots.hot_spots_conjecture.variants.strong, HotSpots.hot_spots_conjecture.variants.triangle, HotSpots.hot_spots_conjecture.variants.convex_high_dim
statement: formalized
---

# The hot spots conjecture

> Let $\Omega \subset \mathbb{R}^d$ be a bounded domain and let $u \not\equiv 0$ be an eigenfunction
> for the first nonzero eigenvalue $\mu_2(\Omega)$ of the Laplacian on $\Omega$ with Neumann boundary
> conditions. Bañuelos and Burdzy [BB99, §1] state the hot spots conjecture in two forms:
> * (HS1) $\inf_{\partial \Omega} u < u(y) < \sup_{\partial \Omega} u$ for every $y \in \Omega$;
> * (HS2) $\inf_{\partial \Omega} u \le u(y) \le \sup_{\partial \Omega} u$ for every $y \in \Omega$.
>
> The conjecture is due to J. Rauch, who proposed it in a 1974 lecture [BB99, §1] (see also
> [Ra75]). Bañuelos and Burdzy attribute to Rauch the strict form (HS1) for every domain, and to
> Kawohl [Ka85, p. 56] its restriction to convex domains.
> This file states the convex planar forms of (HS2) and (HS1): the maximum and minimum of $u$ over
> $\overline{\Omega}$ are attained on $\partial \Omega$, respectively only on $\partial \Omega$.
>
> Mathlib has no Sobolev spaces, so we use the variational characterisation:
>
> $$\mu_2(\Omega) = \inf \left\{ \frac{\int_\Omega |\nabla f|^2}{\int_\Omega f^2} :
>   f \in C^\infty(\mathbb{R}^d),\ \int_\Omega f = 0,\ f \not\equiv 0 \text{ on } \Omega \right\}.$$
>
> Restrictions of smooth functions on $\mathbb{R}^d$ are dense in $H^1(\Omega)$ when $\Omega$ is a
> bounded Lipschitz domain, for example a bounded convex open set. For such $\Omega$ this infimum is
> the first nonzero Neumann eigenvalue, and the weak equation in `IsSecondNeumannEigenfunction` with
> smooth test functions on $\mathbb{R}^d$ is the weak Neumann eigenvalue equation in $H^1(\Omega)$.
>
> ## Existing results
> - The conjecture fails for some planar domains with holes [BW99].
> - It fails for some bounded convex domains in high dimension [dDP24].
> - It holds for triangles [JM20, JM22], for convex planar domains with two axes of symmetry [JN00],
>   and for lip domains [AB04].
> - A recent preprint [Li26, Theorem 1.1] claims that on every bounded simply connected planar
>   Hölder domain, a class that contains the bounded convex planar domains, no eigenfunction for
>   $\mu_2(\Omega)$ has an interior critical point, even when $\mu_2(\Omega)$ is multiple. This would
>   imply both planar statements in this file.
>
> ## References
> * [Ra75] J. Rauch, *Five problems: an introduction to the qualitative theory of partial
>   differential equations*, in Partial Differential Equations and Related Topics,
>   Lecture Notes in Math. 446, Springer (1975).
> * [Ka85] B. Kawohl, *Rearrangements and Convexity of Level Sets in PDE*,
>   Lecture Notes in Math. 1150, Springer (1985).
> * [BB99] R. Bañuelos and K. Burdzy, *On the "hot spots" conjecture of J. Rauch*,
>   J. Funct. Anal. 164 (1999).
> * [BW99] K. Burdzy and W. Werner, *A counterexample to the "hot spots" conjecture*,
>   Ann. of Math. 149 (1999).
> * [JN00] D. Jerison and N. Nadirashvili, *The "hot spots" conjecture for domains with two axes of
>   symmetry*, J. Amer. Math. Soc. 13 (2000).
> * [AB04] R. Atar and K. Burdzy, *On Neumann eigenfunctions in lip domains*,
>   J. Amer. Math. Soc. 17 (2004).
> * [JM20] C. Judge and S. Mondal, *Euclidean triangles have no hot spots*,
>   Ann. of Math. 191 (2020).
> * [JM22] C. Judge and S. Mondal, *Erratum: Euclidean triangles have no hot spots*,
>   Ann. of Math. 195 (2022).
> * [dDP24] J. de Dios Pont, *Convex sets can have interior hot spots*,
>   [arXiv:2412.06344](https://arxiv.org/abs/2412.06344) (2024).
> * [Li26] Y. Li, *Strict hot spots and absence of interior critical points on simply connected
>   planar Hölder domains*, [arXiv:2611.29324](https://arxiv.org/abs/2611.29324) (2026).

*Quoted from [FormalConjectures/Paper/HotSpots.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/HotSpots.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 2 open and 2 solved. It also has 2 test statements, counted here but not shown.

## `HotSpots.hot_spots_conjecture`

Open: stated without proof.

> **The hot spots conjecture**, convex planar form of (HS2) in [BB99, §1]: let
> $\Omega \subset \mathbb{R}^2$ be a bounded convex domain and $u$ an eigenfunction for the first
> nonzero Neumann eigenvalue of $\Omega$. Then $u$ attains its maximum and minimum over
> $\overline{\Omega}$ on $\partial \Omega$.
>
> A recent preprint [Li26, Theorem 1.1] claims a proof of this statement and of its strong form.

```lean
theorem hot_spots_conjecture (Ω : Set (ℝ^2)) (hΩo : IsOpen Ω) (hΩb : Bornology.IsBounded Ω)
    (hΩc : Convex ℝ Ω) (hΩn : Ω.Nonempty) (u : ℝ^2 → ℝ)
    (hu : IsSecondNeumannEigenfunction Ω u) :
    HasBoundaryExtrema Ω u
```

Category `research open`; AMS [35 Partial differential equations](../../by-subject/part-02/35-partial-differential-equations/README.md). Declared in [FormalConjectures/Paper/HotSpots.lean, line 158](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/HotSpots.lean#L158).

## `HotSpots.hot_spots_conjecture.variants.strong`

Open: stated without proof.

> **The hot spots conjecture, strong form**, convex planar form of (HS1) in [BB99, §1], which
> Kawohl [Ka85, p. 56] conjectured for convex domains in every dimension: let
> $\Omega \subset \mathbb{R}^2$ be a bounded convex domain and $u$ an eigenfunction for the first
> nonzero Neumann eigenvalue of $\Omega$. Then $u$ attains its maximum and minimum over
> $\overline{\Omega}$ only on $\partial \Omega$.

```lean
theorem hot_spots_conjecture.variants.strong (Ω : Set (ℝ^2)) (hΩo : IsOpen Ω)
    (hΩb : Bornology.IsBounded Ω) (hΩc : Convex ℝ Ω) (hΩn : Ω.Nonempty) (u : ℝ^2 → ℝ)
    (hu : IsSecondNeumannEigenfunction Ω u) :
    HasOnlyBoundaryExtrema Ω u
```

Category `research open`; AMS [35 Partial differential equations](../../by-subject/part-02/35-partial-differential-equations/README.md). Declared in [FormalConjectures/Paper/HotSpots.lean, line 170](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/HotSpots.lean#L170).

## `HotSpots.hot_spots_conjecture.variants.triangle`

Solved: stated here without proof.

> The strong form of the hot spots conjecture holds for triangles [JM20, JM22]: an eigenfunction
> for the first nonzero Neumann eigenvalue of an open triangle attains its maximum and minimum only
> on the boundary. The proof in [JM20] has a gap for acute triangles; [JM22, Theorem A] covers
> acute triangles and [JM22, Theorem 4.1] right and obtuse ones.

```lean
theorem hot_spots_conjecture.variants.triangle (a b c : ℝ^2)
    (habc : AffineIndependent ℝ ![a, b, c]) (u : ℝ^2 → ℝ)
    (hu : IsSecondNeumannEigenfunction (interior (convexHull ℝ {a, b, c})) u) :
    HasOnlyBoundaryExtrema (interior (convexHull ℝ {a, b, c})) u
```

Category `research solved`; AMS [35 Partial differential equations](../../by-subject/part-02/35-partial-differential-equations/README.md). Declared in [FormalConjectures/Paper/HotSpots.lean, line 181](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/HotSpots.lean#L181).

## `HotSpots.hot_spots_conjecture.variants.convex_high_dim`

Solved: stated here without proof.

> The hot spots conjecture fails for convex domains in high dimension [dDP24]: for all
> sufficiently large $d$ there is a bounded convex domain in $\mathbb{R}^d$ with an eigenfunction
> for the first nonzero Neumann eigenvalue whose maximum or minimum over $\overline{\Omega}$ is not
> attained on $\partial \Omega$.

```lean
theorem hot_spots_conjecture.variants.convex_high_dim :
    ∃ N, ∀ d ≥ N, ¬ HotSpotsConjectureFor d
```

Category `research solved`; AMS [35 Partial differential equations](../../by-subject/part-02/35-partial-differential-equations/README.md). Declared in [FormalConjectures/Paper/HotSpots.lean, line 192](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/HotSpots.lean#L192).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/HotSpots.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Paper/HotSpots.lean)
- [arXiv:2412.06344](https://arxiv.org/abs/2412.06344)
