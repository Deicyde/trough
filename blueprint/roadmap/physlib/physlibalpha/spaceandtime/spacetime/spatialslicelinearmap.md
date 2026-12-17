---
declaration: module
origin: cited
lean: SpaceTime.spatialSliceLinearMap, SpaceTime.spatialSliceLinearMap_basis
statement: formalized
proof: formalized
---

# The linear part of a constant-time slice

The module `PhyslibAlpha.SpaceAndTime.SpaceTime.SpatialSliceLinearMap`, [PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSliceLinearMap.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSliceLinearMap.lean): 2 declarations, 2 with a docstring.

> The displacement of a point of space inside its constant-time slice of spacetime.

## i. Overview

> The event at time `t` and place `s` is the origin `(t, 0)` of its slice plus a displacement that
> depends on `s` alone, `spatialSliceLinearMap c s`. That displacement is the linear part of the
> slice: a continuous linear map, whose value on the basis of space is the matching spatial basis of
> spacetime. This is what makes differentiating along a slice a chart derivative in a spatial
> direction, in `spaceDeriv_comp_spatialSliceEmbedding`.

## ii. Key results

> - `spatialSliceLinearMap` : the linear part of the constant-time slice.
> - `spatialSliceLinearMap_basis` : on the spatial basis it is the spatial basis of spacetime.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18.
>   [ref: mtw\_1973\_gravitation]

## A. The linear part of the slice

> Fixing the time leaves a copy of space inside spacetime, and moving within that copy is an affine
> map from space to spacetime. Its linear part is continuous and linear, and that linear part is the
> object of this module.

**`SpaceTime.spatialSliceLinearMap`**, a def, [line 59](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSliceLinearMap.lean#L59).

> The linear part of the slice map: the displacement of the event from the origin `(t, 0)` of the
> slice.

```lean
noncomputable def spatialSliceLinearMap (c : SpeedOfLight) : Space 3 →L[ℝ] SpaceTime 3
```

**`SpaceTime.spatialSliceLinearMap_basis`**, a lemma, [line 64](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSliceLinearMap.lean#L64).

> On the spatial basis, the linear part of the slice is the spatial basis of spacetime.

```lean
lemma spatialSliceLinearMap_basis (c : SpeedOfLight) (k : Fin 3) :
    spatialSliceLinearMap c (Space.basis k) = Lorentz.Vector.basis (Sum.inr k)
```

## Depends on

- [Spacetime](../../../physlib/spaceandtime/spacetime/basic.md)

## Sources

- [PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSliceLinearMap.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/SpaceAndTime/SpaceTime/SpatialSliceLinearMap.lean)
