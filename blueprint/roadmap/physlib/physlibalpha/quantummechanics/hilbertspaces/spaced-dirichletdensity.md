---
declaration: module
origin: cited
lean: QuantumMechanics.SpaceDHilbertSpaceOn.subspaceProjection_schwartzIncl_coe_ae, QuantumMechanics.SpaceDHilbertSpaceOn.DirichletSubmoduleOn.dense, QuantumMechanics.SpaceDHilbertSpaceOn.DirichletSubmoduleOn.dense_of_isOpen, QuantumMechanics.SpaceDHilbertSpaceOn.DirichletSubmoduleOn.indicatorConstLp_mem_orthogonal, QuantumMechanics.SpaceDHilbertSpaceOn.DirichletSubmoduleOn.dense_iff
statement: formalized
proof: formalized
---

# Density of the Dirichlet submodule

The module `PhyslibAlpha.QuantumMechanics.HilbertSpaces.SpaceD.DirichletDensity`, [PhyslibAlpha/QuantumMechanics/HilbertSpaces/SpaceD/DirichletDensity.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QuantumMechanics/HilbertSpaces/SpaceD/DirichletDensity.lean): 5 declarations, 5 with a docstring.

## i. Overview

> Homogeneous Dirichlet boundary conditions say that the wavefunction vanishes on the boundary of
> a region `Ω`, as for a particle confined to `Ω` by infinitely high walls (the particle in a box).
> The Dirichlet submodule `DirichletSubmoduleOn Ω μ` of `SpaceDHilbertSpaceOn Ω μ`, defined in
> `Physlib/QuantumMechanics/HilbertSpaces/SpaceD/DirichletSubmodule.lean`, consists of the classes
> of Schwartz maps which vanish on `frontier Ω`. It serves as a domain for operators acting on such
> wavefunctions, and a domain must be dense for the adjoint of an operator to be well defined.
>
> In this module we show that, for a measure `μ` finite on compact sets, the Dirichlet submodule is
> dense exactly when the frontier of `Ω` is null for `μ.restrict Ω`, for instance when `Ω` is open.
> …

## ii. Key results

> - `SpaceDHilbertSpaceOn.subspaceProjection_schwartzIncl_coe_ae`: The class in
>   `SpaceDHilbertSpaceOn Ω μ` of a Schwartz map agrees with it `μ.restrict Ω`-almost everywhere.
> - `DirichletSubmoduleOn.dense`: For a measure finite on compact sets, the Dirichlet submodule is
>   dense in `SpaceDHilbertSpaceOn Ω μ` when the frontier of `Ω` is null for `μ.restrict Ω`.
> - `DirichletSubmoduleOn.dense_of_isOpen`: In particular it is dense when `Ω` is open.
> - `DirichletSubmoduleOn.indicatorConstLp_mem_orthogonal`: The indicator function of a part of the
>   frontier is orthogonal to the Dirichlet submodule.
> - `DirichletSubmoduleOn.dense_iff`: For such a measure the condition on the frontier is also
>   necessary.

## iv. References

> * None.

## A. Classes of Schwartz maps

**`QuantumMechanics.SpaceDHilbertSpaceOn.subspaceProjection_schwartzIncl_coe_ae`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QuantumMechanics/HilbertSpaces/SpaceD/DirichletDensity.lean#L66).

> The class in `SpaceDHilbertSpaceOn Ω μ` of a Schwartz map `f`, obtained by including `f` in
> `SpaceDHilbertSpace d μ` and projecting onto `Ω`, agrees with `f` `μ.restrict Ω`-almost
> everywhere. The projection only forgets the values of `f` outside `Ω`.

```lean
lemma subspaceProjection_schwartzIncl_coe_ae (f : 𝓢(Space d, ℂ)) :
    subspaceProjection Ω μ (schwartzIncl μ f) =ᵐ[μ.restrict Ω] f
```

## B. Density when the frontier is null

**`QuantumMechanics.SpaceDHilbertSpaceOn.DirichletSubmoduleOn.dense`**, a lemma, [line 86](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QuantumMechanics/HilbertSpaces/SpaceD/DirichletDensity.lean#L86).

> For a measure `μ` finite on compact sets, the Dirichlet submodule is dense in
> `SpaceDHilbertSpaceOn Ω μ` when the frontier of `Ω` is null for `μ.restrict Ω`, that is when
> `μ (frontier Ω ∩ Ω) = 0`, for instance when `μ (frontier Ω) = 0`. No measurability of `Ω` is
> assumed.
>
> An element orthogonal to the Dirichlet submodule integrates to zero against every smooth
> function with compact support in `interior Ω`, since such a function vanishes on the frontier.
> So it vanishes almost everywhere on `interior Ω`, which has full measure because the frontier
> is null. The measure being finite on compact sets makes square-integrable functions locally
> integrable, which this argument needs.

```lean
lemma dense [IsFiniteMeasureOnCompacts μ] (h : μ.restrict Ω (frontier Ω) = 0) :
    Dense (DirichletSubmoduleOn Ω μ : Set (SpaceDHilbertSpaceOn Ω μ))
```

**`QuantumMechanics.SpaceDHilbertSpaceOn.DirichletSubmoduleOn.dense_of_isOpen`**, a lemma, [line 123](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QuantumMechanics/HilbertSpaces/SpaceD/DirichletDensity.lean#L123).

> For an open set `Ω` and a measure `μ` finite on compact sets, the Dirichlet submodule is
> dense in `SpaceDHilbertSpaceOn Ω μ`, whatever the measure does on the frontier, since an
> open set does not meet its frontier.

```lean
lemma dense_of_isOpen [IsFiniteMeasureOnCompacts μ] (hΩ : IsOpen Ω) :
    Dense (DirichletSubmoduleOn Ω μ : Set (SpaceDHilbertSpaceOn Ω μ))
```

## C. Necessity of a null frontier

**`QuantumMechanics.SpaceDHilbertSpaceOn.DirichletSubmoduleOn.indicatorConstLp_mem_orthogonal`**, a lemma, [line 138](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QuantumMechanics/HilbertSpaces/SpaceD/DirichletDensity.lean#L138).

> The indicator function of a measurable subset `S` of `frontier Ω`, of finite measure for
> `μ.restrict Ω`, is orthogonal to the Dirichlet submodule, since Dirichlet Schwartz maps vanish
> on the frontier. So a state concentrated on the boundary of `Ω` is orthogonal to every state
> satisfying Dirichlet boundary conditions. For `c ≠ 0` this state is nonzero exactly when
> `S ∩ Ω` has positive measure, and then it cannot be approximated by Dirichlet states.

```lean
lemma indicatorConstLp_mem_orthogonal {S : Set (Space d)} (hS : MeasurableSet S)
    (hSfin : μ.restrict Ω S ≠ ⊤) (hSF : S ⊆ frontier Ω) (c : ℂ) :
    indicatorConstLp 2 hS hSfin c ∈ (DirichletSubmoduleOn Ω μ)ᗮ
```

**`QuantumMechanics.SpaceDHilbertSpaceOn.DirichletSubmoduleOn.dense_iff`**, a lemma, [line 162](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QuantumMechanics/HilbertSpaces/SpaceD/DirichletDensity.lean#L162).

> For a measure `μ` finite on compact sets, the Dirichlet submodule is dense in
> `SpaceDHilbertSpaceOn Ω μ` if and only if the frontier of `Ω` is null for `μ.restrict Ω`.
>
> If a compact piece of the frontier had positive measure, its indicator function would be a
> nonzero element orthogonal to the Dirichlet submodule. For instance, for `Ω = {0}` in `Space 1`
> and the Dirac measure at `0`, the frontier of `Ω` is `Ω` itself. Every Dirichlet Schwartz map
> vanishes on `Ω`, so the Dirichlet submodule is zero while the Hilbert space is not.

```lean
lemma dense_iff [IsFiniteMeasureOnCompacts μ] :
    Dense (DirichletSubmoduleOn Ω μ : Set (SpaceDHilbertSpaceOn Ω μ)) ↔
      μ.restrict Ω (frontier Ω) = 0
```

## Depends on

- [Dirichlet submodule](../../../physlib/quantummechanics/hilbertspaces/spaced/dirichletsubmodule.md)

## Sources

- [PhyslibAlpha/QuantumMechanics/HilbertSpaces/SpaceD/DirichletDensity.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/QuantumMechanics/HilbertSpaces/SpaceD/DirichletDensity.lean)
