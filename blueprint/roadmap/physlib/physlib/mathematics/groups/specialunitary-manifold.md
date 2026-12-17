---
declaration: module
origin: cited
lean: Matrix.specialUnitaryGroup.instSecondCountableTopologyModel, Matrix.specialUnitaryGroup.instLocallyCompactSpaceModel, Matrix.specialUnitaryGroup.instSecondCountableTopology, Matrix.specialUnitaryGroup.modelWithCorners, Matrix.specialUnitaryGroup.ambientModelWithCorners, Matrix.specialUnitaryGroup.instChartedSpace, Matrix.specialUnitaryGroup.instLocallyCompactSpace, Matrix.specialUnitaryGroup.chartAt_symm_apply
statement: formalized
proof: formalized
---

# The special unitary group as a real analytic Lie group

The module `Physlib.Mathematics.Groups.SpecialUnitary.Manifold`, [Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean): 22 declarations, 22 with a docstring; 9 private, not shown.

> An analytic atlas and group operations, with regularity criteria in matrix coordinates.

## i. Overview

> Spacetime-dependent SU(n) gauge transformations can be differentiated through their matrix entries.
> The analytic Lie group structure makes this matrix calculus compatible with differentiation on
> the group: a transformation has the same regularity as its entries.

## ii. Key results

> - `Matrix.specialUnitaryGroup.instIsManifold`: the real analytic manifold structure.
> - `Matrix.specialUnitaryGroup.instLieGroup`: analytic multiplication and inversion.
> - `Matrix.specialUnitaryGroup.chartAt_symm_apply`: inverse charts are translated exponentials.
> - `Matrix.specialUnitaryGroup.contMDiffWithinAt_iff_coe`: regularity through matrix inclusion.
> - `Matrix.specialUnitaryGroup.contMDiffWithinAt_iff_entries`: regularity through matrix entries.
> - `Matrix.specialUnitaryGroup.contMDiff_exp`: the analytic group-valued exponential.
> - `Matrix.specialUnitaryGroup.contMDiffOn_expOpenPartialHomeomorph_symm`: analytic local
>   inverse coordinates on the chart target.

## iv. References

> * None.

## A. The model spaces

> Coordinates are traceless skew-Hermitian generators `X`. In the Hermitian convention, `X = i H`
> with `H` traceless and Hermitian. The ambient model contains all complex matrices, so regularity
> can also be expressed through matrix entries.

**`Matrix.specialUnitaryGroup.instSecondCountableTopologyModel`**, an instance, [line 71](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L71).

> The coordinate subspace has a countable basis of open sets.

```lean
instance instSecondCountableTopologyModel (ι : Type*) [Fintype ι] :
    SecondCountableTopology (modelSubmodule ι)
```

**`Matrix.specialUnitaryGroup.instLocallyCompactSpaceModel`**, an instance, [line 76](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L76).

> The finite-dimensional real coordinate subspace is locally compact.

```lean
instance instLocallyCompactSpaceModel (ι : Type*) [Fintype ι] :
    LocallyCompactSpace (modelSubmodule ι)
```

**`Matrix.specialUnitaryGroup.instSecondCountableTopology`**, an instance, [line 81](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L81).

> The special unitary group has a countable basis in its usual matrix topology.

```lean
instance instSecondCountableTopology (ι : Type*) [Fintype ι] [DecidableEq ι] :
    SecondCountableTopology (SU[ι])
```

**`Matrix.specialUnitaryGroup.modelWithCorners`**, an abbrev, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L88).

> The real coordinate model of traceless skew-Hermitian generators.

```lean
abbrev modelWithCorners (ι : Type*) [Fintype ι] :
    ModelWithCorners ℝ (modelSubmodule ι) (modelSubmodule ι)
```

**`Matrix.specialUnitaryGroup.ambientModelWithCorners`**, an abbrev, [line 93](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L93).

> The real ambient matrix model with its usual topology and the operator norm.

```lean
abbrev ambientModelWithCorners (ι : Type*) [Fintype ι] :
    ModelWithCorners ℝ (Mat[ι]) (Mat[ι])
```

## B. The analytic atlas

> For `U` in SU(n) near a group element `g`, the chart assigns the generator `X` in `U = g exp X`,
> with `X` in the chosen neighborhood of zero. These coordinates cover the group, and their analytic
> changes of coordinates let us differentiate across chart overlaps.

**`Matrix.specialUnitaryGroup.instChartedSpace`**, an instance, [line 133](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L133).

> The special unitary atlas obtained by translating the exponential chart.

```lean
instance instChartedSpace (ι : Type*) [Fintype ι] [DecidableEq ι] :
    ChartedSpace (modelSubmodule ι) (SU[ι])
```

**`Matrix.specialUnitaryGroup.instLocallyCompactSpace`**, an instance, [line 141](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L141).

> The special unitary group is locally compact in its usual matrix topology.

```lean
instance instLocallyCompactSpace (ι : Type*) [Fintype ι] [DecidableEq ι] :
    LocallyCompactSpace (SU[ι])
```

**`Matrix.specialUnitaryGroup.chartAt_symm_apply`**, a lemma, [line 146](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L146).

> Inverse chart coordinates are matrix exponentials followed by left translation.

```lean
lemma chartAt_symm_apply (g : SU[ι]) (A : modelSubmodule ι) :
    (chartAt (modelSubmodule ι) g).symm A = g * expOpenPartialHomeomorph ι A
```

**`Matrix.specialUnitaryGroup.chartAt_apply`**, a lemma, [line 151](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L151).

> Chart coordinates are the chosen local logarithmic coordinates after left translation.

```lean
lemma chartAt_apply (g U : SU[ι]) :
    chartAt (modelSubmodule ι) g U = matrixLogCoordinates ι (g⁻¹ * U).val
```

**`Matrix.specialUnitaryGroup.instIsManifold`**, an instance, [line 172](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L172).

> The translated exponential charts form a real analytic atlas.

```lean
instance instIsManifold (ι : Type*) [Fintype ι] [DecidableEq ι] :
    IsManifold (modelWithCorners ι) ω (SU[ι])
```

## C. Regularity in matrix coordinates

> A family `g(x)` of special unitary matrices has a given regularity exactly when each complex entry
> `g(x)_{ij}` does. The criteria apply at points and on subsets, allowing calculations restricted to
> a physical region without changing the source or the regularity order.

**`Matrix.specialUnitaryGroup.contMDiff_coe`**, a lemma, [line 223](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L223).

> The inclusion of the special unitary group into complex matrices is `C^r`.

```lean
lemma contMDiff_coe (ι : Type*) [Fintype ι] [DecidableEq ι] {r : ℕ∞ω} :
    ContMDiff (modelWithCorners ι) (ambientModelWithCorners ι) r (Subtype.val : SU[ι] → Mat[ι])
```

**`Matrix.specialUnitaryGroup.contMDiffWithinAt_iff_coe`**, a lemma, [line 229](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L229).

> Within a set at a point, a special unitary family has the same regularity as its
> matrix-valued map.

```lean
lemma contMDiffWithinAt_iff_coe {f : M → SU[ι]} {s : Set M} {x : M} :
    ContMDiffWithinAt I (modelWithCorners ι) r f s x ↔
      ContMDiffWithinAt I (ambientModelWithCorners ι) r (fun y => (f y).val) s x
```

**`Matrix.specialUnitaryGroup.contMDiffAt_iff_coe`**, a lemma, [line 236](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L236).

> Regularity at a point is equivalent to regularity of the underlying matrix-valued map.

```lean
lemma contMDiffAt_iff_coe {f : M → SU[ι]} {x : M} :
    ContMDiffAt I (modelWithCorners ι) r f x ↔
      ContMDiffAt I (ambientModelWithCorners ι) r (fun y => (f y).val) x
```

**`Matrix.specialUnitaryGroup.contMDiffOn_iff_coe`**, a lemma, [line 242](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L242).

> A map into the special unitary group is `C^r` on a set exactly when its matrix inclusion is.

```lean
lemma contMDiffOn_iff_coe {f : M → SU[ι]} {s : Set M} :
    ContMDiffOn I (modelWithCorners ι) r f s ↔
      ContMDiffOn I (ambientModelWithCorners ι) r (fun y => (f y).val) s
```

**`Matrix.specialUnitaryGroup.contMDiff_iff_coe`**, a lemma, [line 249](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L249).

> A map into the special unitary group is `C^r` exactly when its matrix inclusion is.

```lean
lemma contMDiff_iff_coe {f : M → SU[ι]} :
    ContMDiff I (modelWithCorners ι) r f ↔
      ContMDiff I (ambientModelWithCorners ι) r (fun y => (f y).val)
```

**`Matrix.specialUnitaryGroup.contMDiff_exp`**, a lemma, [line 255](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L255).

> The global matrix exponential into the special unitary group is real analytic.

```lean
lemma contMDiff_exp :
    ContMDiff (modelWithCorners ι) (modelWithCorners ι) ω (exp (ι := ι))
```

**`Matrix.specialUnitaryGroup.contMDiffOn_expOpenPartialHomeomorph_symm`**, a lemma, [line 262](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L262).

> The local generator coordinates are real analytic on the exponential chart target.

```lean
lemma contMDiffOn_expOpenPartialHomeomorph_symm :
    ContMDiffOn (modelWithCorners ι) (modelWithCorners ι) ω
      (expOpenPartialHomeomorph ι).symm (expOpenPartialHomeomorph ι).target
```

**`Matrix.specialUnitaryGroup.contMDiffWithinAt_iff_entries`**, a lemma, [line 276](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L276).

> Regularity within a set is equivalent to regularity of each complex matrix entry.

```lean
lemma contMDiffWithinAt_iff_entries {f : M → SU[ι]} {s : Set M} {x : M} :
    ContMDiffWithinAt I (modelWithCorners ι) r f s x ↔
      ∀ i j, ContMDiffWithinAt I 𝓘(ℝ, ℂ) r (fun y => (f y).val i j) s x
```

**`Matrix.specialUnitaryGroup.contMDiffAt_iff_entries`**, a lemma, [line 292](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L292).

> Regularity at a point is equivalent to regularity of each complex matrix entry.

```lean
lemma contMDiffAt_iff_entries {f : M → SU[ι]} {x : M} :
    ContMDiffAt I (modelWithCorners ι) r f x ↔
      ∀ i j, ContMDiffAt I 𝓘(ℝ, ℂ) r (fun y => (f y).val i j) x
```

**`Matrix.specialUnitaryGroup.contMDiffOn_iff_entries`**, a lemma, [line 298](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L298).

> Regularity on a set is equivalent to regularity of each complex matrix entry.

```lean
lemma contMDiffOn_iff_entries {f : M → SU[ι]} {s : Set M} :
    ContMDiffOn I (modelWithCorners ι) r f s ↔
      ∀ i j, ContMDiffOn I 𝓘(ℝ, ℂ) r (fun x => (f x).val i j) s
```

**`Matrix.specialUnitaryGroup.contMDiff_iff_entries`**, a lemma, [line 305](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L305).

> Global regularity is equivalent to regularity of each complex matrix entry.

```lean
lemma contMDiff_iff_entries {f : M → SU[ι]} :
    ContMDiff I (modelWithCorners ι) r f ↔
      ∀ i j, ContMDiff I 𝓘(ℝ, ℂ) r (fun x => (f x).val i j)
```

## D. The smooth group operations

> Products and inverses of smoothly varying gauge transformations must again vary smoothly.
> Matrix multiplication and conjugate transpose give these operations on SU(n); the matrix
> regularity criterion proves their real analyticity.

**`Matrix.specialUnitaryGroup.instLieGroup`**, an instance, [line 322](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean#L322).

> Matrix multiplication and inversion are real analytic on the special unitary group.

```lean
instance instLieGroup (ι : Type*) [Fintype ι] [DecidableEq ι] :
    LieGroup (modelWithCorners ι) ω (SU[ι])
```

## Depends on

- [Local exponential coordinates of the special unitary group](specialunitary-exponentialchart.md)

## Sources

- [Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Groups/SpecialUnitary/Manifold.lean)
