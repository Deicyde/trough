---
declaration: module
origin: cited
lean: Unitary.mem_unitary_iff_mem_sphere, Unitary.complexToCircle, Unitary.coe_complexToCircle, Unitary.complexToCircle_mul, Unitary.complexToCircle_inv, Unitary.instLocallyCompactSpaceComplex, Unitary.instChartedSpaceComplex, Unitary.instIsManifoldComplex
statement: formalized
proof: formalized
---

# Geometry of the complex unitary group

The module `Physlib.Mathematics.Groups.Unitary.Manifold`, [Physlib/Mathematics/Groups/Unitary/Manifold.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean): 14 declarations, 14 with a docstring; 2 private, not shown.

> The real analytic Lie group structure on unitary complex scalars.

## i. Overview

> The unitary complex scalars describe phases in `U(1)`. They are identified
> with the unit circle without changing their complex coordinate or their group
> operations. Transporting the circle atlas lets one check the regularity of a
> phase through its usual complex value.

## ii. Key results

> * `Unitary.complexToCircle`: the canonical homeomorphism with the circle.
> * `Unitary.instLieGroupComplex`: the real analytic Lie group structure.
> * `Unitary.contMDiffOn_iff_coe_complex`: the complex coordinate detects regularity.

## iv. References

> * None.

## A. The circle atlas

**`Unitary.mem_unitary_iff_mem_sphere`**, a lemma, [line 55](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L55).

> A complex scalar is unitary exactly when it lies on the unit circle.

```lean
lemma mem_unitary_iff_mem_sphere (z : ℂ) :
    z ∈ unitary ℂ ↔ z ∈ Metric.sphere (0 : ℂ) 1
```

**`Unitary.complexToCircle`**, a def, [line 65](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L65).

> The unitary complex scalars and the unit circle have the same complex coordinates.

```lean
def complexToCircle : unitary ℂ ≃ₜ Circle
```

**`Unitary.coe_complexToCircle`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L69).

> The circle identification leaves the complex coordinate unchanged.

```lean
lemma coe_complexToCircle (u : unitary ℂ) :
    (complexToCircle u : ℂ) = (u : ℂ)
```

**`Unitary.complexToCircle_mul`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L75).

> The identification of unitary complex scalars with the circle preserves multiplication.

```lean
lemma complexToCircle_mul (u v : unitary ℂ) :
    complexToCircle (u * v) = complexToCircle u * complexToCircle v
```

**`Unitary.complexToCircle_inv`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L79).

> The identification of unitary complex scalars with the circle preserves inversion.

```lean
lemma complexToCircle_inv (u : unitary ℂ) :
    complexToCircle u⁻¹ = (complexToCircle u)⁻¹
```

**`Unitary.instLocallyCompactSpaceComplex`**, an instance, [line 85](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L85).

> Unitary complex scalars are locally compact in their usual topology.

```lean
instance instLocallyCompactSpaceComplex : LocallyCompactSpace (unitary ℂ)
```

**`Unitary.instChartedSpaceComplex`**, an instance, [line 95](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L95).

> The circle atlas on unitary complex scalars.

```lean
instance instChartedSpaceComplex : ChartedSpace R1 (unitary ℂ)
```

**`Unitary.instIsManifoldComplex`**, an instance, [line 102](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L102).

> Unitary complex scalars form a real analytic manifold.

```lean
instance instIsManifoldComplex : IsManifold (𝓡 1) ω (unitary ℂ)
```

**`Unitary.contMDiff_complexToCircle`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L113).

> The identification with the circle is real analytic.

```lean
lemma contMDiff_complexToCircle : ContMDiff (𝓡 1) (𝓡 1) ω complexToCircle
```

**`Unitary.contMDiff_complexToCircle_symm`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L124).

> The inverse identification with the circle is real analytic.

```lean
lemma contMDiff_complexToCircle_symm : ContMDiff (𝓡 1) (𝓡 1) ω complexToCircle.symm
```

## B. The Lie group and its complex coordinate

**`Unitary.instLieGroupComplex`**, an instance, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L139).

> Multiplication and inversion of unitary complex scalars are real analytic.

```lean
instance instLieGroupComplex : LieGroup (𝓡 1) ω (unitary ℂ)
```

**`Unitary.contMDiff_coe_complex`**, a lemma, [line 154](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L154).

> The inclusion of unitary complex scalars into the complex plane is `C^r`.

```lean
lemma contMDiff_coe_complex {r : ℕ∞ω} :
    ContMDiff (𝓡 1) 𝓘(ℝ, ℂ) r ((↑) : unitary ℂ → ℂ)
```

**`Unitary.contMDiffOn_iff_coe_complex`**, a lemma, [line 166](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L166).

> A unitary scalar valued map is `C^r` on a set exactly when its complex coordinate is.

```lean
lemma contMDiffOn_iff_coe_complex {f : M → unitary ℂ} {s : Set M} :
    ContMDiffOn I (𝓡 1) r f s ↔ ContMDiffOn I 𝓘(ℝ, ℂ) r (fun x => (f x : ℂ)) s
```

**`Unitary.contMDiff_iff_coe_complex`**, a lemma, [line 178](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean#L178).

> A unitary scalar valued map is `C^r` exactly when its complex coordinate is.

```lean
lemma contMDiff_iff_coe_complex {f : M → unitary ℂ} :
    ContMDiff I (𝓡 1) r f ↔ ContMDiff I 𝓘(ℝ, ℂ) r (fun x => (f x : ℂ))
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Proof depends on

- [Regularity of sphere-valued maps](../formathlib/part-02/geometry-manifold-sphere.md)

## Sources

- [Physlib/Mathematics/Groups/Unitary/Manifold.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/Unitary/Manifold.lean)
