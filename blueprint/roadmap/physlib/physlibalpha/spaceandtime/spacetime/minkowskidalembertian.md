---
declaration: module
origin: cited
lean: SpaceTime.minkowskiDalembertian, SpaceTime.minkowskiDalembertian_zero, SpaceTime.minkowskiDalembertian_const_mul, SpaceTime.minkowskiDalembertian_neg, SpaceTime.minkowskiDalembertian_add, SpaceTime.minkowskiDalembertian_eq_spatialLaplacian_of_static
statement: formalized
proof: formalized
---

# The Minkowski d'Alembertian

The module `PhyslibAlpha.SpaceAndTime.SpaceTime.MinkowskiDalembertian`, [PhyslibAlpha/SpaceAndTime/SpaceTime/MinkowskiDalembertian.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/MinkowskiDalembertian.lean): 6 declarations, 6 with a docstring.

> The flat-space wave operator `□Φ = -∂ₜ²Φ + ∇²Φ` on scalar fields of Minkowski spacetime.

## i. Overview

> In `(-, +, +, +)` signature the flat-space wave operator is minus the second time derivative plus
> the spatial Laplacian, `□Φ = -∂ₜ²Φ + ∇²Φ`. It is the operator of the scalar wave equation, and of
> the linearized Einstein equations in Lorenz gauge, where each component of the trace-reversed
> perturbation satisfies `□h̄_{ij} ∝ T_{ij}`. It is linear, and on a static field (`∂ₜΦ = 0`) it
> reduces to the spatial Laplacian, which is the operator of the Newtonian limit.

## ii. Key results

> - `minkowskiDalembertian` : the wave operator `□Φ = -∂ₜ²Φ + ∇²Φ`.
> - `minkowskiDalembertian_zero`, `minkowskiDalembertian_const_mul`, `minkowskiDalembertian_neg`,
>   `minkowskiDalembertian_add` : vanishing on zero and linearity.
> - `minkowskiDalembertian_eq_spatialLaplacian_of_static` : the static reduction `□Φ = ∇²Φ`.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18 & Ch. 35.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 6
>   (https://arxiv.org/pdf/gr-qc/9712019#page=150). [ref: Carroll1997]

## A. The Minkowski d'Alembertian

> The hyperbolic operator `-∂ₜ² + ∇²` of a scalar field on flat spacetime, obtained by contracting the
> second chart derivatives with the Minkowski metric.

**`SpaceTime.minkowskiDalembertian`**, a def, [line 60](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/MinkowskiDalembertian.lean#L60).

> The Minkowski d'Alembertian (wave operator) `□Φ = -∂ₜ²Φ + ∇²Φ`.

```lean
noncomputable def minkowskiDalembertian (Φ : SpaceTime 3 → ℝ) (x : SpaceTime 3) : ℝ
```

**`SpaceTime.minkowskiDalembertian_zero`**, a lemma, [line 64](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/MinkowskiDalembertian.lean#L64).

> The wave operator applied to the identically zero field vanishes.

```lean
lemma minkowskiDalembertian_zero (x : SpaceTime 3) :
    minkowskiDalembertian (fun _ : SpaceTime 3 => (0 : ℝ)) x = 0
```

**`SpaceTime.minkowskiDalembertian_const_mul`**, a lemma, [line 71](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/MinkowskiDalembertian.lean#L71).

> Scaling linearity of the wave operator: `□(cΦ) = c□Φ`.

```lean
lemma minkowskiDalembertian_const_mul (c : ℝ) {Φ : SpaceTime 3 → ℝ} {x : SpaceTime 3}
    (hΦ : ContDiffAt ℝ 2 Φ x) :
    minkowskiDalembertian (fun y => c * Φ y) x = c * minkowskiDalembertian Φ x
```

**`SpaceTime.minkowskiDalembertian_neg`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/MinkowskiDalembertian.lean#L85).

> Sign linearity of the wave operator: `□(-Φ) = -□Φ`.

```lean
lemma minkowskiDalembertian_neg (Φ : SpaceTime 3 → ℝ) (x : SpaceTime 3) :
    minkowskiDalembertian (fun y => -Φ y) x = -minkowskiDalembertian Φ x
```

**`SpaceTime.minkowskiDalembertian_add`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/MinkowskiDalembertian.lean#L94).

> Additivity of the wave operator on `C²` scalar fields.

```lean
lemma minkowskiDalembertian_add {Φ Ψ : SpaceTime 3 → ℝ} {x : SpaceTime 3}
    (hΦ : ContDiffAt ℝ 2 Φ x) (hΨ : ContDiffAt ℝ 2 Ψ x) :
    minkowskiDalembertian (fun y => Φ y + Ψ y) x =
      minkowskiDalembertian Φ x + minkowskiDalembertian Ψ x
```

**`SpaceTime.minkowskiDalembertian_eq_spatialLaplacian_of_static`**, a lemma, [line 103](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/MinkowskiDalembertian.lean#L103).

> On a static field (`∂ₜΦ = 0`), the wave operator reduces to the spatial Laplacian.

```lean
lemma minkowskiDalembertian_eq_spatialLaplacian_of_static (Φ : SpaceTime 3 → ℝ)
    (x : SpaceTime 3) (hstat : ∀ y, ∂_ (Sum.inl 0) Φ y = 0) :
    minkowskiDalembertian Φ x = spatialLaplacian Φ x
```

## Depends on

- [The spatial Laplacian on spacetime](spatiallaplacian.md)

## Sources

- [PhyslibAlpha/SpaceAndTime/SpaceTime/MinkowskiDalembertian.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/MinkowskiDalembertian.lean)
