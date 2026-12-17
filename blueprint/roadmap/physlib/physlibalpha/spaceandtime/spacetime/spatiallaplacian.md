---
declaration: module
origin: cited
lean: SpaceTime.spatialLaplacian, SpaceTime.spatialLaplacian_const, SpaceTime.spatialLaplacian_add, SpaceTime.spatialLaplacian_const_mul, SpaceTime.spatialLaplacian_neg, SpaceTime.spatialLaplacian_eq_space_laplacian
statement: formalized
proof: formalized
---

# The spatial Laplacian on spacetime

The module `PhyslibAlpha.SpaceAndTime.SpaceTime.SpatialLaplacian`, [PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialLaplacian.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialLaplacian.lean): 6 declarations, 6 with a docstring.

> The Laplacian `∇²Φ = ∂₁²Φ + ∂₂²Φ + ∂₃²Φ` of a scalar field on spacetime, and its agreement with
> Physlib's Laplacian on space.

## i. Overview

> For a field on spacetime the sum of the second spatial chart derivatives, `∂₁² + ∂₂² + ∂₃²`, is the
> flat-space Laplacian applied on each constant-time slice. This is the operator that appears in the
> Newtonian limit of the linearized field equations and in the spatial part of the wave operator. The
> module proves `spatialLaplacian_eq_space_laplacian`: on the slice at the time of `x`, the chart sum
> of second spatial derivatives is Physlib's `Space.laplacian`, so the operator on spacetime and the
> operator on space agree.

## ii. Key results

> - `spatialLaplacian` : the spatial Laplacian `∂₁²Φ + ∂₂²Φ + ∂₃²Φ` of a scalar field on spacetime.
> - `spatialLaplacian_const`, `spatialLaplacian_add`, `spatialLaplacian_const_mul`,
>   `spatialLaplacian_neg` : vanishing on constants and linearity.
> - `spatialLaplacian_eq_space_laplacian` : agreement with `Space.laplacian` on a constant-time slice.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 6
>   (https://arxiv.org/pdf/gr-qc/9712019#page=144). [ref: Carroll1997]

## A. The spatial Laplacian and its agreement with `Space.laplacian`

> The chart expression `∂₁²Φ + ∂₂²Φ + ∂₃²Φ` and the Laplacian of the restriction of `Φ` to a
> constant-time slice compute the same number, so results about one apply to the other.

**`SpaceTime.spatialLaplacian`**, a def, [line 63](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialLaplacian.lean#L63).

> The spatial Laplacian `∇²Φ = ∂₁²Φ + ∂₂²Φ + ∂₃²Φ` of a scalar field on spacetime.

```lean
noncomputable def spatialLaplacian (Φ : SpaceTime 3 → ℝ) (x : SpaceTime 3) : ℝ
```

**`SpaceTime.spatialLaplacian_const`**, a lemma, [line 67](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialLaplacian.lean#L67).

> The spatial Laplacian of a constant field vanishes.

```lean
lemma spatialLaplacian_const (c : ℝ) (x : SpaceTime 3) :
    spatialLaplacian (fun _ : SpaceTime 3 => c) x = 0
```

**`SpaceTime.spatialLaplacian_add`**, a lemma, [line 77](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialLaplacian.lean#L77).

> Additivity of the spatial Laplacian on `C²` scalar fields.

```lean
lemma spatialLaplacian_add {Φ Ψ : SpaceTime 3 → ℝ} {x : SpaceTime 3}
    (hΦ : ContDiffAt ℝ 2 Φ x) (hΨ : ContDiffAt ℝ 2 Ψ x) :
    spatialLaplacian (fun y => Φ y + Ψ y) x = spatialLaplacian Φ x + spatialLaplacian Ψ x
```

**`SpaceTime.spatialLaplacian_const_mul`**, a lemma, [line 84](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialLaplacian.lean#L84).

> Scaling linearity of the spatial Laplacian: `∇²(cΦ) = c∇²Φ`.

```lean
lemma spatialLaplacian_const_mul (c : ℝ) {Φ : SpaceTime 3 → ℝ} {x : SpaceTime 3}
    (hΦ : ContDiffAt ℝ 2 Φ x) :
    spatialLaplacian (fun y => c * Φ y) x = c * spatialLaplacian Φ x
```

**`SpaceTime.spatialLaplacian_neg`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialLaplacian.lean#L97).

> Sign linearity of the spatial Laplacian: `∇²(-Φ) = -∇²Φ`.

```lean
lemma spatialLaplacian_neg (Φ : SpaceTime 3 → ℝ) (x : SpaceTime 3) :
    spatialLaplacian (fun y => -Φ y) x = -spatialLaplacian Φ x
```

**`SpaceTime.spatialLaplacian_eq_space_laplacian`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialLaplacian.lean#L107).

> On the constant-time slice through `x`, the spatial Laplacian of a `C²` field on spacetime is
> Physlib's Laplacian of its restriction to the slice.

```lean
lemma spatialLaplacian_eq_space_laplacian (c : SpeedOfLight) (Φ : SpaceTime 3 → ℝ)
    (x : SpaceTime 3) (hΦ : ContDiffAt ℝ 2 Φ x) :
    spatialLaplacian Φ x =
      Space.laplacian
        (fun s : Space 3 => Φ (spatialSliceEmbedding c (SpaceTime.time c x) s))
        (SpaceTime.space x)
```

## Depends on

- [The Laplacian operator on `Space d`](../../../physlib/spaceandtime/space/part-01/derivatives-laplacian.md)
- [Constant-time slices of spacetime](spatialslice.md)

## Proof depends on

- [Local spacetime partial derivatives](derivatives.md)

## Sources

- [PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialLaplacian.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialLaplacian.lean)
