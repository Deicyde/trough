---
declaration: module
origin: cited
lean: contMDiffWithinAt_sphere_iff_coe, contMDiffOn_sphere_iff_coe
statement: formalized
proof: formalized
---

# Regularity of sphere-valued maps

The module `Physlib.Mathematics.ForMathlib.Geometry.Manifold.Sphere`, [Physlib/Mathematics/ForMathlib/Geometry/Manifold/Sphere.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/Geometry/Manifold/Sphere.lean): 2 declarations, 2 with a docstring.

> Regularity on a region can be checked in the ambient vector space.

## i. Overview

> Unit-vector fields in a fixed Euclidean space take values in its unit sphere.
> Their regularity can be checked using ordinary vector components, including on a chosen
> region of the source.

## ii. Key results

> * `contMDiffWithinAt_sphere_iff_coe`: regularity within a set at a point.
> * `contMDiffOn_sphere_iff_coe`: regularity on a set.

## iv. References

> * None.

## A. Regularity in ambient coordinates

> At each sphere point, choose its opposite as the stereographic pole. The coordinates then
> extend to an ambient neighborhood, giving the converse criterion. A charted source suffices;
> no `IsManifold` assumption is required.

**`contMDiffWithinAt_sphere_iff_coe`**, a lemma, [line 58](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/Geometry/Manifold/Sphere.lean#L58).

> A sphere-valued map is `C^r` within a set at a point exactly when its underlying
> vector-valued map is.

```lean
lemma contMDiffWithinAt_sphere_iff_coe {f : M → Metric.sphere (0 : V) 1}
    {s : Set M} {x : M} :
    ContMDiffWithinAt I (𝓡 n) r f s x ↔
      ContMDiffWithinAt I 𝓘(ℝ, V) r (fun y => (f y : V)) s x
```

**`contMDiffOn_sphere_iff_coe`**, a lemma, [line 89](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/Geometry/Manifold/Sphere.lean#L89).

> A sphere-valued map is `C^r` on a set exactly when its underlying vector-valued map is.

```lean
lemma contMDiffOn_sphere_iff_coe {f : M → Metric.sphere (0 : V) 1} {s : Set M} :
    ContMDiffOn I (𝓡 n) r f s ↔
      ContMDiffOn I 𝓘(ℝ, V) r (fun y => (f y : V)) s
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/Geometry/Manifold/Sphere.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/Geometry/Manifold/Sphere.lean)
