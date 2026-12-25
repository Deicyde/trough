---
declaration: theorem
origin: cited
lean: KoldobskyDiscreteSlicing.koldobsky_discrete_slicing_linear, KoldobskyDiscreteSlicing.koldobsky_discrete_slicing_general_lattice, KoldobskyDiscreteSlicing.koldobsky_discrete_slicing_lower_bound, KoldobskyDiscreteSlicing.koldobsky_discrete_slicing_freyer_henk
statement: formalized
---

# Koldobsky's Linear Discrete Slicing Conjecture

> Motivated by continuous slicing inequalities for general measures on convex bodies, Alexander
> Koldobsky posed the following discrete slicing problem at the 2013 AIM Workshop on Sections of
> Convex Bodies: determine the smallest constant $d_n$ such that every origin-symmetric convex body
> $K \subset \mathbb{R}^n$ ($n \ge 2$) whose integer lattice points $K \cap \mathbb{Z}^n$ span
> $\mathbb{R}^n$ admits a central hyperplane $H = y^\perp$ ($y \neq 0$) satisfying
>
> $$|K \cap \mathbb{Z}^n| \le d_n \operatorname{vol}_n(K)^{1/n} |K \cap H \cap \mathbb{Z}^n|,$$
>
> and in particular decide whether $d_n = O(n)$.
>
> Unlike Bourgain's continuous slicing problem (whose constant is dimension-free), the unit
> cross-polytope $B_1^n = \operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$ shows that
> $d_n \ge \frac{2n+1}{2n-1} \frac{(n!)^{1/n}}{2} > \frac{n}{2e}$, so $d_n = \Omega(n)$.
>
> *References:*
> - A. Koldobsky, posed at the 2013 AIM Workshop on Sections of Convex Bodies; see also
>   A. Koldobsky, *A $\sqrt{n}$ estimate for measures of hyperplane sections of convex bodies*,
>   Adv. Math. **254** (2014), 33–40,
>   [doi:10.1016/j.aim.2013.12.029](https://doi.org/10.1016/j.aim.2013.12.029),
>   [arXiv:1309.5271](https://arxiv.org/abs/1309.5271), and
>   *Slicing inequalities for measures of convex bodies*,
>   Adv. Math. **283** (2015), 473–488,
>   [doi:10.1016/j.aim.2015.07.019](https://doi.org/10.1016/j.aim.2015.07.019).
> - M. Alexander, M. Henk, and A. Zvavitch,
>   *A discrete version of Koldobsky's slicing inequality*,
>   Israel J. Math. **222** (2017), no. 1, 261–278,
>   [doi:10.1007/s11856-017-1589-5](https://doi.org/10.1007/s11856-017-1589-5),
>   [arXiv:1511.02702](https://arxiv.org/abs/1511.02702).
> - O. Regev,
>   *A note on Koldobsky's lattice slicing inequality*,
>   [arXiv:1608.04945](https://arxiv.org/abs/1608.04945) (2016).
> - A. Freyer and M. Henk,
>   *Polynomial bounds in Koldobsky's discrete slicing problem*,
>   Proc. Amer. Math. Soc. **152** (2024), no. 7, 3063–3074,
>   [doi:10.1090/proc/16753](https://doi.org/10.1090/proc/16753),
>   [arXiv:2303.15976](https://arxiv.org/abs/2303.15976).

*Quoted from [FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 2 open and 2 solved.

## `KoldobskyDiscreteSlicing.koldobsky_discrete_slicing_linear`

Open: stated without proof.

> **Koldobsky's Linear Discrete Slicing Conjecture (2013).**
> There exists an absolute constant $C > 0$ such that for every dimension $n \ge 2$ and every
> compact, convex, origin-symmetric set $K \subset \mathbb{R}^n$ whose integer lattice points
> $K \cap \mathbb{Z}^n$ span $\mathbb{R}^n$, there exists a nonzero vector $y \in \mathbb{R}^n$
> such that
>
> $$|K \cap \mathbb{Z}^n| \le C n \operatorname{vol}_n(K)^{1/n} |K \cap y^\perp \cap \mathbb{Z}^n|.$$
>
> The spanning hypothesis ensures that $K$ has nonempty interior and positive volume and excludes
> arbitrarily thin slabs containing only lower-dimensional lattice configurations.

```lean
theorem koldobsky_discrete_slicing_linear :
    ∃ C : ℝ, 0 < C ∧
      ∀ (n : ℕ), 2 ≤ n →
      ∀ (K : Set (EuclideanSpace ℝ (Fin n))),
        Convex ℝ K → IsCompact K → (∀ x ∈ K, -x ∈ K) →
        Submodule.span ℝ (K ∩ intLattice n) = ⊤ →
        ∃ y : EuclideanSpace ℝ (Fin n), y ≠ 0 ∧
          ((K ∩ intLattice n).ncard : ℝ) ≤
            C * (n : ℝ) * (volume.real K) ^ ((1 : ℝ) / n) *
              ((K ∩ centralHyperplane y ∩ intLattice n).ncard : ℝ)
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean#L84).

## `KoldobskyDiscreteSlicing.koldobsky_discrete_slicing_general_lattice`

Open: stated without proof.

> **General-lattice variant of Koldobsky's Linear Discrete Slicing Conjecture.**
> There exists an absolute constant $C > 0$ such that for every dimension $n \ge 2$, every
> invertible linear transformation $T \in \mathrm{GL}_n(\mathbb{R})$ defining a full-rank lattice
> $\Lambda = T(\mathbb{Z}^n)$ of covolume $\det(\Lambda) = |\det(T)|$, and every compact, convex,
> origin-symmetric set $K \subset \mathbb{R}^n$ whose lattice points $K \cap \Lambda$ span
> $\mathbb{R}^n$, there exists a nonzero vector $y \in \mathbb{R}^n$ such that
>
> $$|K \cap \Lambda| \le C n \left(\frac{\operatorname{vol}_n(K)}{\det(\Lambda)}\right)^{1/n}
>   |K \cap y^\perp \cap \Lambda|.$$

```lean
theorem koldobsky_discrete_slicing_general_lattice :
    ∃ C : ℝ, 0 < C ∧
      ∀ (n : ℕ), 2 ≤ n →
      ∀ (T : EuclideanSpace ℝ (Fin n) ≃ₗ[ℝ] EuclideanSpace ℝ (Fin n)),
      ∀ (K : Set (EuclideanSpace ℝ (Fin n))),
        Convex ℝ K → IsCompact K → (∀ x ∈ K, -x ∈ K) →
        Submodule.span ℝ (K ∩ (T '' intLattice n)) = ⊤ →
        ∃ y : EuclideanSpace ℝ (Fin n), y ≠ 0 ∧
          ((K ∩ (T '' intLattice n)).ncard : ℝ) ≤
            C * (n : ℝ) *
              (volume.real K / |LinearMap.det T.toLinearMap|) ^ ((1 : ℝ) / n) *
              ((K ∩ centralHyperplane y ∩ (T '' intLattice n)).ncard : ℝ)
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean#L105).

## `KoldobskyDiscreteSlicing.koldobsky_discrete_slicing_lower_bound`

Solved: stated here without proof.

> **Linear lower bound (Alexander–Henk–Zvavitch, 2017).**
> The linear order $O(n)$ in Koldobsky's discrete slicing inequality is optimal up to a constant
> factor: there exists an absolute constant $c > 0$ (witnessed by the unit cross-polytope $B_1^n$
> with $c = \frac{1}{2e}$) such that for every $n \ge 2$, there exists a compact, convex,
> origin-symmetric set $K \subset \mathbb{R}^n$ whose integer lattice points span $\mathbb{R}^n$
> satisfying
>
> $$c n \operatorname{vol}_n(K)^{1/n} |K \cap y^\perp \cap \mathbb{Z}^n| \le |K \cap \mathbb{Z}^n|$$
>
> for every nonzero vector $y \in \mathbb{R}^n$.

```lean
theorem koldobsky_discrete_slicing_lower_bound :
    ∃ c : ℝ, 0 < c ∧
      ∀ (n : ℕ), 2 ≤ n →
      ∃ (K : Set (EuclideanSpace ℝ (Fin n))),
        Convex ℝ K ∧ IsCompact K ∧ (∀ x ∈ K, -x ∈ K) ∧
        Submodule.span ℝ (K ∩ intLattice n) = ⊤ ∧
        ∀ y : EuclideanSpace ℝ (Fin n), y ≠ 0 →
          c * (n : ℝ) * (volume.real K) ^ ((1 : ℝ) / n) *
            ((K ∩ centralHyperplane y ∩ intLattice n).ncard : ℝ) ≤
            ((K ∩ intLattice n).ncard : ℝ)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean, line 128](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean#L128).

## `KoldobskyDiscreteSlicing.koldobsky_discrete_slicing_freyer_henk`

Solved: stated here without proof.

> **Unconditional polynomial upper bound (Freyer–Henk, 2024).**
> There exists an absolute constant $C > 0$ such that for every dimension $n \ge 2$ and every
> compact, convex, origin-symmetric set $K \subset \mathbb{R}^n$ whose integer lattice points
> $K \cap \mathbb{Z}^n$ span $\mathbb{R}^n$, there exists a nonzero vector $y \in \mathbb{R}^n$
> such that
>
> $$|K \cap \mathbb{Z}^n| \le C n^3 (\log n)^2 \operatorname{vol}_n(K)^{1/n}
>   |K \cap y^\perp \cap \mathbb{Z}^n|.$$

```lean
theorem koldobsky_discrete_slicing_freyer_henk :
    ∃ C : ℝ, 0 < C ∧
      ∀ (n : ℕ), 2 ≤ n →
      ∀ (K : Set (EuclideanSpace ℝ (Fin n))),
        Convex ℝ K → IsCompact K → (∀ x ∈ K, -x ∈ K) →
        Submodule.span ℝ (K ∩ intLattice n) = ⊤ →
        ∃ y : EuclideanSpace ℝ (Fin n), y ≠ 0 ∧
          ((K ∩ intLattice n).ncard : ℝ) ≤
            C * (n : ℝ) ^ 3 * (Real.log n) ^ 2 * (volume.real K) ^ ((1 : ℝ) / n) *
              ((K ∩ centralHyperplane y ∩ intLattice n).ncard : ℝ)
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean, line 148](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean#L148).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/KoldobskyDiscreteSlicing.lean)
- [doi:10.1016/j.aim.2013.12.029](https://doi.org/10.1016/j.aim.2013.12.029)
