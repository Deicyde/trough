---
declaration: module
origin: cited
lean: Optics.StokesVector, Optics.StokesVector.dot_le_mul_s0, Optics.StokesVector.zero_s0, Optics.StokesVector.zero_s1, Optics.StokesVector.zero_s2, Optics.StokesVector.zero_s3, Optics.StokesVector.s0_eq_zero_iff, Optics.StokesVector.add_s0
statement: formalized
proof: formalized
---

# Polarization

The module `Physlib.Optics.Polarization.Basic`, [Physlib/Optics/Polarization/Basic.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean): 42 declarations (3 instances with no name), 25 with a docstring.

> Bundled Stokes vectors, physical cone instances, degree of polarization, and canonical
> classical polarization states.

## i. Overview

> In this module we formalize classical Stokes vectors (`StokesVector`) with the physical
> admissibility constraints (`0 ≤ s0` and `s1 ^ 2 + s2 ^ 2 + s3 ^ 2 ≤ s0 ^ 2`) bundled
> directly into the type. Keeping these constraints in the structure prevents unphysical states
> from being constructed or propagated through algebraic operations.
>
> Because physically admissible Stokes vectors form a closed convex cone rather than a vector
> space, `StokesVector` carries `Zero`, `Add`, `AddCommMonoid`, `SMul ℝ≥0`, and
> `Module ℝ≥0` instances corresponding to incoherent beam superposition and nonnegative
> intensity scaling.

## ii. Key results

> - `Optics.StokesVector` : Bundled Stokes vector with `s0_nonneg` and `stokes_ineq`.
> - `Optics.StokesVector.dot_le_mul_s0` : Cauchy–Schwarz bound on Stokes spatial components.
> - `Optics.StokesVector.instAddCommMonoid` : Incoherent superposition of Stokes vectors.
> - `Optics.StokesVector.instModuleNNReal` : Nonnegative intensity scaling cone structure.
> - `Optics.StokesVector.IsFullyPolarized` : Pure polarization boundary predicate.
> - `Optics.StokesVector.IsUnpolarized` : Zero-polarization axis predicate.
> - `Optics.StokesVector.degreeOfPolarization` : Degree of polarization with `0 ≤ DoP ≤ 1`.

## iv. References

> - M. Born and E. Wolf, *Principles of Optics*, 7th expanded ed., §10.9. [ref: born\_wolf\_optics]
> - D. H. Goldstein, *Polarized Light*, 3rd ed., Chapter 5. [ref: goldstein\_polarized\_light]

## A. Bundled Stokes vectors

**`Optics.StokesVector`**, a structure, [line 69](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L69).

> A physically admissible four-component Stokes vector `(s0, s1, s2, s3)`.
>
> The total intensity `s0` is nonnegative and dominates the Euclidean norm of `(s1, s2, s3)`.

```lean
structure StokesVector where
  /-- Total intensity `S₀`. -/
  s0 : ℝ
  /-- Horizontal/vertical linear polarization difference `S₁`. -/
  s1 : ℝ
  /-- `+45° / -45°` diagonal linear polarization difference `S₂`. -/
  s2 : ℝ
  /-- Circular polarization component `S₃`. -/
  s3 : ℝ
  /-- Physical nonnegativity of total intensity `0 ≤ S₀`. -/
  s0_nonneg : 0 ≤ s0
  /-- Physical Poincaré-sphere bound `S₁² + S₂² + S₃² ≤ S₀²`. -/
  stokes_ineq : s1 ^ 2 + s2 ^ 2 + s3 ^ 2 ≤ s0 ^ 2
```

**`Optics.StokesVector.dot_le_mul_s0`**, a lemma, [line 86](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L86).

> Cauchy–Schwarz bound for the spatial Stokes parts of two admissible Stokes vectors.

```lean
lemma dot_le_mul_s0 (u v : StokesVector) :
    u.s1 * v.s1 + u.s2 * v.s2 + u.s3 * v.s3 ≤ u.s0 * v.s0
```

## B. Incoherent superposition and scaling instances

**An instance with no name**, [line 100](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L100).

```lean
instance : Zero StokesVector
```

**`Optics.StokesVector.zero_s0`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L104).

```lean
lemma zero_s0 : (0 : StokesVector).s0 = 0
```

**`Optics.StokesVector.zero_s1`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L107).

```lean
lemma zero_s1 : (0 : StokesVector).s1 = 0
```

**`Optics.StokesVector.zero_s2`**, a lemma, [line 110](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L110).

```lean
lemma zero_s2 : (0 : StokesVector).s2 = 0
```

**`Optics.StokesVector.zero_s3`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L113).

```lean
lemma zero_s3 : (0 : StokesVector).s3 = 0
```

**`Optics.StokesVector.s0_eq_zero_iff`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L116).

> A Stokes vector with zero total intensity is the dark state `0`.

```lean
lemma s0_eq_zero_iff (s : StokesVector) : s.s0 = 0 ↔ s = 0
```

**An instance with no name**, [line 128](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L128).

```lean
instance : Add StokesVector
```

**`Optics.StokesVector.add_s0`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L139).

```lean
lemma add_s0 (u v : StokesVector) : (u + v).s0 = u.s0 + v.s0
```

**`Optics.StokesVector.add_s1`**, a lemma, [line 142](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L142).

```lean
lemma add_s1 (u v : StokesVector) : (u + v).s1 = u.s1 + v.s1
```

**`Optics.StokesVector.add_s2`**, a lemma, [line 145](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L145).

```lean
lemma add_s2 (u v : StokesVector) : (u + v).s2 = u.s2 + v.s2
```

**`Optics.StokesVector.add_s3`**, a lemma, [line 148](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L148).

```lean
lemma add_s3 (u v : StokesVector) : (u + v).s3 = u.s3 + v.s3
```

**`Optics.StokesVector.instAddCommMonoid`**, an instance, [line 150](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L150).

```lean
instance instAddCommMonoid : AddCommMonoid StokesVector
```

**An instance with no name**, [line 157](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L157).

```lean
instance : SMul ℝ≥0 StokesVector
```

**`Optics.StokesVector.smul_s0`**, a lemma, [line 168](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L168).

```lean
lemma smul_s0 (a : ℝ≥0) (s : StokesVector) : (a • s).s0 = a * s.s0
```

**`Optics.StokesVector.smul_s1`**, a lemma, [line 171](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L171).

```lean
lemma smul_s1 (a : ℝ≥0) (s : StokesVector) : (a • s).s1 = a * s.s1
```

**`Optics.StokesVector.smul_s2`**, a lemma, [line 174](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L174).

```lean
lemma smul_s2 (a : ℝ≥0) (s : StokesVector) : (a • s).s2 = a * s.s2
```

**`Optics.StokesVector.smul_s3`**, a lemma, [line 177](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L177).

```lean
lemma smul_s3 (a : ℝ≥0) (s : StokesVector) : (a • s).s3 = a * s.s3
```

**`Optics.StokesVector.instModuleNNReal`**, an instance, [line 179](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L179).

```lean
instance instModuleNNReal : Module ℝ≥0 StokesVector
```

## C. Polarization predicates and degree of polarization

**`Optics.StokesVector.IsFullyPolarized`**, a def, [line 194](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L194).

> A nonzero Stokes vector lying on the boundary of the Poincaré cone.

```lean
def IsFullyPolarized (s : StokesVector) : Prop
```

**`Optics.StokesVector.IsUnpolarized`**, a def, [line 198](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L198).

> A completely unpolarized Stokes vector `(s0, 0, 0, 0)`.

```lean
def IsUnpolarized (s : StokesVector) : Prop
```

**`Optics.StokesVector.degreeOfPolarization`**, a def, [line 202](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L202).

> The degree of polarization `√(s1² + s2² + s3²) / s0` (taking value `0` on the dark state).

```lean
noncomputable def degreeOfPolarization (s : StokesVector) : ℝ
```

**`Optics.StokesVector.degreeOfPolarization_nonneg`**, a lemma, [line 206](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L206).

> The degree of polarization is always nonnegative.

```lean
lemma degreeOfPolarization_nonneg (s : StokesVector) : 0 ≤ s.degreeOfPolarization
```

**`Optics.StokesVector.degreeOfPolarization_le_one`**, a lemma, [line 210](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L210).

> The degree of polarization never exceeds `1`.

```lean
lemma degreeOfPolarization_le_one (s : StokesVector) : s.degreeOfPolarization ≤ 1
```

**`Optics.StokesVector.IsFullyPolarized.degreeOfPolarization_eq_one`**, a lemma, [line 217](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L217).

> Every fully polarized Stokes vector has degree of polarization `1`.

```lean
lemma IsFullyPolarized.degreeOfPolarization_eq_one {s : StokesVector} (h : IsFullyPolarized s) :
    s.degreeOfPolarization = 1
```

**`Optics.StokesVector.IsUnpolarized.degreeOfPolarization_eq_zero`**, a lemma, [line 222](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L222).

> Every unpolarized Stokes vector has degree of polarization `0`.

```lean
lemma IsUnpolarized.degreeOfPolarization_eq_zero {s : StokesVector} (h : IsUnpolarized s) :
    s.degreeOfPolarization = 0
```

**`Optics.StokesVector.degreeOfPolarization_smul`**, a lemma, [line 227](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L227).

> Rescaling a Stokes vector by a positive intensity preserves its degree of polarization.

```lean
lemma degreeOfPolarization_smul {a : ℝ≥0} (ha : 0 < a) (s : StokesVector) :
    (a • s).degreeOfPolarization = s.degreeOfPolarization
```

## D. Canonical Stokes states

**`Optics.StokesVector.horizontal`**, a def, [line 238](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L238).

> Unit-intensity horizontal linear polarization `(1, 1, 0, 0)`.

```lean
def horizontal : StokesVector
```

**`Optics.StokesVector.vertical`**, a def, [line 241](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L241).

> Unit-intensity vertical linear polarization `(1, -1, 0, 0)`.

```lean
def vertical : StokesVector
```

**`Optics.StokesVector.diagonal`**, a def, [line 244](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L244).

> Unit-intensity `+45°` diagonal linear polarization `(1, 0, 1, 0)`.

```lean
def diagonal : StokesVector
```

**`Optics.StokesVector.antiDiagonal`**, a def, [line 247](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L247).

> Unit-intensity `-45°` anti-diagonal linear polarization `(1, 0, -1, 0)`.

```lean
def antiDiagonal : StokesVector
```

**`Optics.StokesVector.rightCircular`**, a def, [line 250](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L250).

> Unit-intensity circular state with `s3 = +1`.

```lean
def rightCircular : StokesVector
```

**`Optics.StokesVector.leftCircular`**, a def, [line 253](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L253).

> Unit-intensity circular state with `s3 = -1`.

```lean
def leftCircular : StokesVector
```

**`Optics.StokesVector.unpolarized`**, a def, [line 256](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L256).

> Unit-intensity completely unpolarized state `(1, 0, 0, 0)`.

```lean
def unpolarized : StokesVector
```

**`Optics.StokesVector.isFullyPolarized_horizontal`**, a lemma, [line 259](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L259).

> `horizontal` is fully polarized.

```lean
lemma isFullyPolarized_horizontal : IsFullyPolarized horizontal
```

**`Optics.StokesVector.isFullyPolarized_vertical`**, a lemma, [line 264](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L264).

> `vertical` is fully polarized.

```lean
lemma isFullyPolarized_vertical : IsFullyPolarized vertical
```

**`Optics.StokesVector.isFullyPolarized_diagonal`**, a lemma, [line 269](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L269).

> `diagonal` is fully polarized.

```lean
lemma isFullyPolarized_diagonal : IsFullyPolarized diagonal
```

**`Optics.StokesVector.isFullyPolarized_antiDiagonal`**, a lemma, [line 274](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L274).

> `antiDiagonal` is fully polarized.

```lean
lemma isFullyPolarized_antiDiagonal : IsFullyPolarized antiDiagonal
```

**`Optics.StokesVector.isFullyPolarized_rightCircular`**, a lemma, [line 279](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L279).

> `rightCircular` is fully polarized.

```lean
lemma isFullyPolarized_rightCircular : IsFullyPolarized rightCircular
```

**`Optics.StokesVector.isFullyPolarized_leftCircular`**, a lemma, [line 284](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L284).

> `leftCircular` is fully polarized.

```lean
lemma isFullyPolarized_leftCircular : IsFullyPolarized leftCircular
```

**`Optics.StokesVector.isUnpolarized_unpolarized`**, a lemma, [line 289](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean#L289).

> `unpolarized` satisfies the `IsUnpolarized` predicate.

```lean
lemma isUnpolarized_unpolarized : IsUnpolarized unpolarized
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Optics/Polarization/Basic.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Optics/Polarization/Basic.lean)
