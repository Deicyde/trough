---
declaration: module
origin: cited
lean: StandardModel.GaugeGroupI.modelWithCorners, StandardModel.gaugeGroupI_lie, StandardModel.GaugeGroupI.contMDiffOn_iff_components, StandardModel.GaugeGroupI.contMDiff_iff_components
statement: formalized
proof: formalized
---

# Lie group structure of the Standard Model gauge group

The module `Physlib.Particles.StandardModel.GaugeGroup.Lie`, [Physlib/Particles/StandardModel/GaugeGroup/Lie.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Particles/StandardModel/GaugeGroup/Lie.lean): 4 declarations, 4 with a docstring.

> The real analytic Lie group structure on the unquotiented gauge group.

## i. Overview

> The color, weak isospin and hypercharge transformations form the existing product `GaugeGroupI`.
> Its analytic Lie group structure lets one study spacetime-dependent gauge transformations through
> the color and weak matrix entries and the complex hypercharge phase.

## ii. Key results

> * `StandardModel.gaugeGroupI_lie`: the unquotiented gauge group is a real
>   analytic Lie group.
> * `StandardModel.GaugeGroupI.contMDiffOn_iff_components`: regularity is
>   equivalent to regularity of the three factors in their usual coordinates.

## iv. References

> * None.

## A. The Lie group structure

> The special unitary factors use traceless skew-Hermitian generators as local coordinates.
> The hypercharge factor inherits the unit-circle atlas while retaining its existing complex value.
> Their product gives the geometry of the original, unquotiented gauge group.

**`StandardModel.GaugeGroupI.modelWithCorners`**, an abbrev, [line 57](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Particles/StandardModel/GaugeGroup/Lie.lean#L57).

> The product model for the color, weak isospin and hypercharge factors.

```lean
abbrev GaugeGroupI.modelWithCorners
```

**`StandardModel.gaugeGroupI_lie`**, a lemma, [line 62](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Particles/StandardModel/GaugeGroup/Lie.lean#L62).

> The unquotiented Standard Model gauge group is a real analytic Lie group.

```lean
lemma gaugeGroupI_lie : LieGroup GaugeGroupI.modelWithCorners ω GaugeGroupI
```

## B. Regularity in matrix and complex coordinates

> In a local trivialization, a gauge transformation is represented by a group-valued field.
> These criteria test its regularity through the matrix entries and complex phase, on the same
> region and at the same order.

**`StandardModel.GaugeGroupI.contMDiffOn_iff_components`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Particles/StandardModel/GaugeGroup/Lie.lean#L78).

> A map into the gauge group is `C^r` on a set exactly when the matrix entries
> of both special unitary factors and the hypercharge phase are `C^r` there.

```lean
lemma GaugeGroupI.contMDiffOn_iff_components {f : M → GaugeGroupI} {s : Set M} :
    ContMDiffOn I GaugeGroupI.modelWithCorners r f s ↔
      (∀ i j, ContMDiffOn I 𝓘(ℝ, ℂ) r (fun x => (toSU3 (f x)).val i j) s) ∧
      (∀ i j, ContMDiffOn I 𝓘(ℝ, ℂ) r (fun x => (toSU2 (f x)).val i j) s) ∧
      ContMDiffOn I 𝓘(ℝ, ℂ) r (fun x => (toU1 (f x) : ℂ)) s
```

**`StandardModel.GaugeGroupI.contMDiff_iff_components`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Particles/StandardModel/GaugeGroup/Lie.lean#L90).

> A map into the gauge group is `C^r` exactly when its matrix entries and its
> hypercharge phase are `C^r`.

```lean
lemma GaugeGroupI.contMDiff_iff_components {f : M → GaugeGroupI} :
    ContMDiff I GaugeGroupI.modelWithCorners r f ↔
      (∀ i j, ContMDiff I 𝓘(ℝ, ℂ) r (fun x => (toSU3 (f x)).val i j)) ∧
      (∀ i j, ContMDiff I 𝓘(ℝ, ℂ) r (fun x => (toSU2 (f x)).val i j)) ∧
      ContMDiff I 𝓘(ℝ, ℂ) r (fun x => (toU1 (f x) : ℂ))
```

## Depends on

- [The special unitary group as a real analytic Lie group](../../../mathematics/groups/specialunitary-manifold.md)
- [Geometry of the complex unitary group](../../../mathematics/groups/unitary-manifold.md)
- [The Standard Model gauge group](basic.md)

## Sources

- [Physlib/Particles/StandardModel/GaugeGroup/Lie.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Particles/StandardModel/GaugeGroup/Lie.lean)
