---
declaration: module
origin: cited
lean: SpaceTime.spatialSliceEmbedding, SpaceTime.spatialSliceEmbedding_eq_add, SpaceTime.spatialSliceEmbedding_time_space, SpaceTime.spaceDeriv_comp_spatialSliceEmbedding
statement: formalized
proof: formalized
---

# Constant-time slices of spacetime

The module `PhyslibAlpha.SpaceAndTime.SpaceTime.SpatialSlice`, [PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSlice.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSlice.lean): 4 declarations, 4 with a docstring.

> The event at a given time and place, and the chain rule relating the spatial derivative of a field
> on `Space 3` to its chart derivative `∂_` on spacetime.

## i. Overview

> A static field on spacetime is a function of space alone, and its spatial derivatives are the
> spatial coordinates on a constant-time slice. This module records the map taking a point of space to
> the event at a fixed time and place, `spatialSliceEmbedding c t`, shows that it is its origin plus
> the linear part of the slice from `SpatialSliceLinearMap`, and proves that differentiating a field
> on spacetime along that slice is its chart derivative `∂_ (Sum.inr k)`, the chain rule
> `spaceDeriv_comp_spatialSliceEmbedding`. The slice map is used to compare the chart Laplacian with
> Physlib's `Space.laplacian`, and to state the weak-field limit in terms of fields on spacetime.

## ii. Key results

> - `spatialSliceEmbedding` : the event at time `t` at a point of space.
> - `spatialSliceEmbedding_eq_add` : the slice map is its origin plus the linear part of the slice.
> - `spatialSliceEmbedding_time_space` : the slice through the coordinates of an event is that
>   event.
> - `spaceDeriv_comp_spatialSliceEmbedding` : the chain rule along a constant-time slice.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18.
>   [ref: mtw\_1973\_gravitation]

## A. The constant-time slice

> The time-and-space coordinates of an event split spacetime into a time and a point of space; fixing
> the time leaves a copy of space inside spacetime, and derivatives along it are the spatial
> derivatives of a static field.

**`SpaceTime.spatialSliceEmbedding`**, a def, [line 65](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSlice.lean#L65).

> The event at time `t` at the point `s` of space.

```lean
noncomputable def spatialSliceEmbedding (c : SpeedOfLight) (t : Time) :
    Space 3 → SpaceTime 3
```

**`SpaceTime.spatialSliceEmbedding_eq_add`**, a lemma, [line 70](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSlice.lean#L70).

> The slice map is its origin plus its linear part.

```lean
lemma spatialSliceEmbedding_eq_add (c : SpeedOfLight) (t : Time) (s : Space 3) :
    spatialSliceEmbedding c t s =
      (SpaceTime.toTimeAndSpace c).symm (t, 0) + spatialSliceLinearMap c s
```

**`SpaceTime.spatialSliceEmbedding_time_space`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSlice.lean#L80).

> The slice through the time and space coordinates of an event passes through that event.

```lean
lemma spatialSliceEmbedding_time_space (c : SpeedOfLight) (x : SpaceTime 3) :
    spatialSliceEmbedding c (SpaceTime.time c x) (SpaceTime.space x) = x
```

**`SpaceTime.spaceDeriv_comp_spatialSliceEmbedding`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSlice.lean#L89).

> Differentiating a field on spacetime along a constant-time slice is its chart derivative in
> the corresponding spatial direction.

```lean
lemma spaceDeriv_comp_spatialSliceEmbedding (c : SpeedOfLight) (Φ : SpaceTime 3 → ℝ)
    (t : Time) (s : Space 3) (k : Fin 3)
    (hΦ : DifferentiableAt ℝ Φ (spatialSliceEmbedding c t s)) :
    Space.deriv k (fun u => Φ (spatialSliceEmbedding c t u)) s =
      ∂_ (Sum.inr k) Φ (spatialSliceEmbedding c t s)
```

## Depends on

- [Derivatives on SpaceTime](../../../physlib/spaceandtime/spacetime/derivatives.md)
- [The linear part of a constant-time slice](spatialslicelinearmap.md)

## Sources

- [PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSlice.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSlice.lean)
