---
declaration: module
origin: cited
lean: Electromagnetism.ElectromagneticPotential.magneticField, Electromagnetism.ElectromagneticPotential.magneticField_eq, Electromagnetism.ElectromagneticPotential.magneticField_coord_eq_toFieldStrength_eval, Electromagnetism.ElectromagneticPotential.magneticField_div_eq_zero, Electromagnetism.ElectromagneticPotential.ofScalarPotential_magneticField, Electromagnetism.ElectromagneticPotential.ofStaticScalarPotential_magneticField, Electromagnetism.ElectromagneticPotential.ofVectorPotential_magneticField, Electromagnetism.ElectromagneticPotential.ofStaticVectorPotential_magneticField
statement: formalized
proof: formalized
---

# The Magnetic Field (Kinematics/MagneticField)

The module `Physlib.Electromagnetism.Kinematics.MagneticField`, [Physlib/Electromagnetism/Kinematics/MagneticField.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean): 28 declarations, 9 with a docstring.

## i. Overview

> In 3-spatial dimensions from the electromagnetic potential we can define the magnetic field
> ` \vec B` as `(∇ ⨯ (A.vectorPotential t)) x`.
> In this module we define this magnetic field from the electromagnetic potential.
>
> In general dimensions we define the magnetic field matrix from the spatial components of the
> field strength matrix. This is an antisymmetric matrix.

## ii. Key results

> - `ElectromagneticPotential.magneticField` : The magnetic field from the electromagnetic potential
>   in 3 spatial dimensions.
> - `ElectromagneticPotential.ofPotentials_magneticField` : The potentials `φ` and `A` give the
>   magnetic field `B = ∇ × A`.
> - `ElectromagneticPotential.magneticFieldMatrix` : The magnetic field matrix from the
>   electromagnetic potential in general spatial dimensions.
> - `ElectromagneticPotential.time_deriv_magneticFieldMatrix` : The time derivative of the magnetic
>   field matrix in terms of the vector potential. (Aka Faraday's law).

## iv. References

> * None.

## A. The magnetic field

**`Electromagnetism.ElectromagneticPotential.magneticField`**, a def, [line 82](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L82).

> The magnetic field from the electromagnetic potential.

```lean
noncomputable def magneticField (c : SpeedOfLight := 1) (A : ElectromagneticPotential) :
    MagneticField
```

**`Electromagnetism.ElectromagneticPotential.magneticField_eq`**, a lemma, [line 86](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L86).

```lean
lemma magneticField_eq {c : SpeedOfLight} (A : ElectromagneticPotential) :
    A.magneticField c = fun t x => (∇ ⨯ (A.vectorPotential c t)) x
```

### A.1. Relation between the magnetic field and the field strength tensor

**`Electromagnetism.ElectromagneticPotential.magneticField_coord_eq_toFieldStrength_eval`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L95).

```lean
lemma magneticField_coord_eq_toFieldStrength_eval {i : Fin 3} {c : SpeedOfLight}
    (A : ElectromagneticPotential) (t : Time)
    (x : Space) (hA : Differentiable ℝ A) :
    A.magneticField c t x i = - toScalar {A.toFieldStrength ((toTimeAndSpace c).symm (t, x)) |
      [Sum.inr (i+1)] [Sum.inr (i+2)]}ᵀ
```

### A.2. Divergence of the magnetic field

**`Electromagnetism.ElectromagneticPotential.magneticField_div_eq_zero`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L119).

```lean
lemma magneticField_div_eq_zero (A : ElectromagneticPotential)
    (hA : ContDiff ℝ 2 A) (t : Time) : Space.div (A.magneticField c t) = 0
```

### A.3. The magnetic field on constructors

**`Electromagnetism.ElectromagneticPotential.ofScalarPotential_magneticField`**, a lemma, [line 133](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L133).

> A scalar-only potential produces no magnetic field.

```lean
lemma ofScalarPotential_magneticField (c : SpeedOfLight)
    (φ : Time → Space 3 → ℝ) :
    (ofScalarPotential c φ).magneticField c = 0
```

**`Electromagnetism.ElectromagneticPotential.ofStaticScalarPotential_magneticField`**, a lemma, [line 141](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L141).

> A static scalar potential produces no magnetic field.

```lean
lemma ofStaticScalarPotential_magneticField (c : SpeedOfLight) (φ : Space 3 → ℝ) :
    (ofStaticScalarPotential c φ).magneticField c = 0
```

**`Electromagnetism.ElectromagneticPotential.ofVectorPotential_magneticField`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L147).

> A vector potential `A` produces the magnetic field `B = ∇ × A`.

```lean
lemma ofVectorPotential_magneticField (c : SpeedOfLight)
    (A : Time → Space 3 → EuclideanSpace ℝ (Fin 3)) :
    (ofVectorPotential c A).magneticField c = fun t x => (∇ ⨯ (A t)) x
```

**`Electromagnetism.ElectromagneticPotential.ofStaticVectorPotential_magneticField`**, a lemma, [line 154](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L154).

> A static vector potential `A` produces the static magnetic field `B = ∇ × A`.

```lean
lemma ofStaticVectorPotential_magneticField (c : SpeedOfLight)
    (A : Space 3 → EuclideanSpace ℝ (Fin 3)) :
    (ofStaticVectorPotential c A).magneticField c = fun _ x => (∇ ⨯ A) x
```

**`Electromagnetism.ElectromagneticPotential.ofPotentials_magneticField`**, a lemma, [line 161](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L161).

> The potentials `φ` and `A` produce the magnetic field `B = ∇ × A`.

```lean
lemma ofPotentials_magneticField (c : SpeedOfLight) (φ : Time → Space 3 → ℝ)
    (A : Time → Space 3 → EuclideanSpace ℝ (Fin 3)) :
    (ofPotentials c φ A).magneticField c = fun t x => (∇ ⨯ (A t)) x
```

**`Electromagnetism.ElectromagneticPotential.ofStaticPotentials_magneticField`**, a lemma, [line 168](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L168).

> Static potentials `φ` and `A` produce the static magnetic field `B = ∇ × A`.

```lean
lemma ofStaticPotentials_magneticField (c : SpeedOfLight) (φ : Space 3 → ℝ)
    (A : Space 3 → EuclideanSpace ℝ (Fin 3)) :
    (ofStaticPotentials c φ A).magneticField c = fun _ x => (∇ ⨯ A) x
```

**`Electromagnetism.ElectromagneticPotential.ofElectromagneticField_magneticField`**, a lemma, [line 176](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L176).

> The magnetic field of the electromagnetic potential created from the electric field
> `E` and the magnetic field `B` is `B`, as long as Gauss's law is satisfied.

```lean
lemma ofElectromagneticField_magneticField {c : SpeedOfLight}
    (E : ElectricField) (B : MagneticField) (B_contDiff : ∀ t, ContDiff ℝ 1 (B t))
    (B_grad : ∀ t, ∇ ⬝ (B t) = 0) :
    (ofElectromagneticField c E B).magneticField c = B
```

## B. The components of the field strength tensor in terms of the electric and magnetic fields

**`Electromagnetism.ElectromagneticPotential.toFieldStrength_eval_eq_electric_magnetic`**, a lemma, [line 196](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L196).

```lean
lemma toFieldStrength_eval_eq_electric_magnetic {c} (A : ElectromagneticPotential) (t : Time)
    (x : Space) (hA : Differentiable ℝ A) (μ ν : Fin 1 ⊕ Fin 3) :
    toScalar {A.toFieldStrength ((toTimeAndSpace c).symm (t, x)) | [μ] [ν]}ᵀ =
    match μ, ν with
    | Sum.inl 0, Sum.inl 0 => 0
    | Sum.inl 0, Sum.inr i => - A.electricField c t x i / c
    | Sum.inr i, Sum.inl 0 => A.electricField c t x i / c
    | Sum.inr i, Sum.inr j =>
    match i, j with
    | 0, 0 => 0
    | 0, 1 => - A.magneticField c t x 2
    | 0, 2 => A.magneticField c t x 1
    | 1, 0 => A.magneticField c t x 2
    | 1, 1 => 0
    | 1, 2 => - A.magneticField c t x 0
    | 2, 0 => - A.magneticField c t x 1
    | 2, 1 => A.magneticField c t x 0
    | 2, 2 => 0
```

**`Electromagnetism.ElectromagneticPotential.toFieldStrength_eval_eq_electric_magnetic_of_spaceTime`**, a lemma, [line 226](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L226).

```lean
lemma toFieldStrength_eval_eq_electric_magnetic_of_spaceTime (c : SpeedOfLight)
    (A : ElectromagneticPotential)
    (x : SpaceTime) (hA : Differentiable ℝ A) (μ ν : Fin 1 ⊕ Fin 3) :
    let tx := SpaceTime.toTimeAndSpace c x
    toScalar {A.toFieldStrength x | [μ] [ν]}ᵀ =
    match μ, ν with
    | Sum.inl 0, Sum.inl 0 => 0
    | Sum.inl 0, Sum.inr i => - A.electricField c tx.1 tx.2 i / c
    | Sum.inr i, Sum.inl 0 => A.electricField c tx.1 tx.2 i / c
    | Sum.inr i, Sum.inr j =>
    match i, j with
    | 0, 0 => 0
    | 0, 1 => - A.magneticField c tx.1 tx.2 2
    | 0, 2 => A.magneticField c tx.1 tx.2 1
    | 1, 0 => A.magneticField c tx.1 tx.2 2
    | 1, 1 => 0
    | 1, 2 => - A.magneticField c tx.1 tx.2 0
    | 2, 0 => - A.magneticField c tx.1 tx.2 1
    | 2, 1 => A.magneticField c tx.1 tx.2 0
    | 2, 2 => 0
```

## C. Magnetic field matrix

**`Electromagnetism.ElectromagneticPotential.magneticFieldMatrix`**, a def, [line 259](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L259).

> The matrix corresponding to the magnetic field in general dimensions.
> In `3` space-dimensions this reduces to a vector.

```lean
noncomputable def magneticFieldMatrix (c : SpeedOfLight := 1) (A : ElectromagneticPotential d) :
    Time → Space d → (Fin d × Fin d) → ℝ
```

**`Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_eq`**, a lemma, [line 263](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L263).

```lean
lemma magneticFieldMatrix_eq {c : SpeedOfLight} (A : ElectromagneticPotential d) :
    A.magneticFieldMatrix c = fun t x ij =>
      toScalar {A.toFieldStrength ((toTimeAndSpace c).symm (t, x)) |
        [Sum.inr ij.1] [Sum.inr ij.2]}ᵀ
```

**`Electromagnetism.ElectromagneticPotential.toFieldStrength_eval_inr_inr_eq_magneticFieldMatrix`**, a lemma, [line 268](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L268).

```lean
lemma toFieldStrength_eval_inr_inr_eq_magneticFieldMatrix {c : SpeedOfLight}
    (A : ElectromagneticPotential d)
    (x : SpaceTime d) (i j : Fin d) :
    toScalar {A.toFieldStrength x | [Sum.inr i] [Sum.inr j]}ᵀ =
    A.magneticFieldMatrix c (x.time c) x.space (i, j)
```

### C.1. Antisymmetry of the magnetic field matrix

**`Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_antisymm`**, a lemma, [line 281](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L281).

```lean
lemma magneticFieldMatrix_antisymm {c : SpeedOfLight}
    (A : ElectromagneticPotential d) (t : Time)
    (x : Space d) (i j : Fin d) :
    A.magneticFieldMatrix c t x (i, j) = - A.magneticFieldMatrix c t x (j, i)
```

**`Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_diag_eq_zero`**, a lemma, [line 288](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L288).

```lean
lemma magneticFieldMatrix_diag_eq_zero {c : SpeedOfLight}
    (A : ElectromagneticPotential d) (t : Time)
    (x : Space d) (i : Fin d) :
    A.magneticFieldMatrix c t x (i, i) = 0
```

### C.2. Magnetic field in terms of the magnetic field matrix

**`Electromagnetism.ElectromagneticPotential.magneticField_eq_magneticFieldMatrix`**, a lemma, [line 300](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L300).

```lean
lemma magneticField_eq_magneticFieldMatrix {c : SpeedOfLight} (A : ElectromagneticPotential)
    (hA : Differentiable ℝ A) :
    A.magneticField c = fun t x => WithLp.toLp 2 fun i =>
      - A.magneticFieldMatrix c t x ((i+1), (i+2))
```

**`Electromagnetism.ElectromagneticPotential.magneticField_curl_eq_magneticFieldMatrix`**, a lemma, [line 307](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L307).

```lean
lemma magneticField_curl_eq_magneticFieldMatrix{c : SpeedOfLight} (A : ElectromagneticPotential)
    (hA : ContDiff ℝ 2 A) (t : Time) :
    (∇ ⨯ A.magneticField c t) x i = ∑ j, Space.deriv j (A.magneticFieldMatrix c t · (j, i)) x
```

### C.3. Magnetic field matrix in terms of vector potentials

**`Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_eq_vectorPotential`**, a lemma, [line 328](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L328).

```lean
lemma magneticFieldMatrix_eq_vectorPotential {c : SpeedOfLight} (A : ElectromagneticPotential d)
    (hA : Differentiable ℝ A) (t : Time) (x : Space d) (i j : Fin d) :
    A.magneticFieldMatrix c t x (i, j) = Space.deriv j (A.vectorPotential c t · i) x -
    Space.deriv i (A.vectorPotential c t · j) x
```

### C.4. Smoothness of the magnetic field matrix

**`Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_contDiff`**, a lemma, [line 351](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L351).

```lean
lemma magneticFieldMatrix_contDiff {n} {c : SpeedOfLight} (A : ElectromagneticPotential d)
    (hA : ContDiff ℝ (n + 1) A) (ij) :
    ContDiff ℝ n ↿(fun t x => A.magneticFieldMatrix c t x ij)
```

**`Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_space_contDiff`**, a lemma, [line 357](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L357).

```lean
lemma magneticFieldMatrix_space_contDiff {n} {c : SpeedOfLight} (A : ElectromagneticPotential d)
    (hA : ContDiff ℝ (n + 1) A) (t : Time) (ij) :
    ContDiff ℝ n (fun x => A.magneticFieldMatrix c t x ij)
```

### C.5. Differentiablity of the magnetic field matrix

**`Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_differentiable`**, a lemma, [line 369](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L369).

```lean
lemma magneticFieldMatrix_differentiable {c : SpeedOfLight} (A : ElectromagneticPotential d)
    (hA : ContDiff ℝ 2 A) (ij) : Differentiable ℝ ↿(fun t x => A.magneticFieldMatrix c t x ij)
```

### C.6. Spatial derivative of the magnetic field matrix

**`Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_space_deriv_eq`**, a lemma, [line 379](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L379).

```lean
lemma magneticFieldMatrix_space_deriv_eq {c : SpeedOfLight} (A : ElectromagneticPotential d)
    (hA : ContDiff ℝ 2 A) (t : Time) (x : Space d) (i j k : Fin d) :
    ∂[k] (A.magneticFieldMatrix c t · (i, j)) x =
    ∂[i] (A.magneticFieldMatrix c t · (k, j)) x
    - ∂[j] (A.magneticFieldMatrix c t · (k, i)) x
```

### C.7. Temporal derivative of the magnetic field matrix

**`Electromagnetism.ElectromagneticPotential.time_deriv_magneticFieldMatrix`**, a lemma, [line 406](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L406).

```lean
lemma time_deriv_magneticFieldMatrix {d : ℕ} {c : SpeedOfLight} (A : ElectromagneticPotential d)
    (hA : ContDiff ℝ 2 A) (t : Time) (x : Space d) (i j : Fin d) :
    ∂ₜ (A.magneticFieldMatrix c · x (i, j)) t =
    ∂[i] (A.electricField c t · j) x - ∂[j] (A.electricField c t · i) x
```

**`Electromagnetism.ElectromagneticPotential.time_deriv_time_deriv_magneticFieldMatrix`**, a lemma, [line 442](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L442).

```lean
lemma time_deriv_time_deriv_magneticFieldMatrix {d : ℕ} {c : SpeedOfLight}
    (A : ElectromagneticPotential d)
    (hA : ContDiff ℝ 3 A) (t : Time) (x : Space d) (i j : Fin d) :
    ∂ₜ (∂ₜ (A.magneticFieldMatrix c · x (i, j))) t =
    ∂[i] (fun x => ∂ₜ (fun t => A.electricField c t x) t j) x -
    ∂[j] (fun x => ∂ₜ (fun t => A.electricField c t x) t i) x
```

### C.8. `curl` of the magnetic field matrix

**`Electromagnetism.ElectromagneticPotential.curl_magneticFieldMatrix_eq_electricField_toFieldStrength_eval`**, a lemma, [line 469](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean#L469).

```lean
lemma curl_magneticFieldMatrix_eq_electricField_toFieldStrength_eval {d : ℕ} {c : SpeedOfLight}
    (A : ElectromagneticPotential d)
    (hA : ContDiff ℝ 2 A) (t : Time) (x : Space d) (i : Fin d) :
    ∑ j, Space.deriv j (A.magneticFieldMatrix c t · (j, i)) x =
    (1/c^2) * ∂ₜ (fun t => A.electricField c t x) t i +
    (∑ (μ : (Fin 1 ⊕ Fin d)), (∂_ μ (fun x => toScalar {A.toFieldStrength x | [μ] [Sum.inr i]}ᵀ)
    ((toTimeAndSpace c).symm (t, x))))
```

## Depends on

- [The Electric Field (Kinematics/ElectricField)](electricfield.md)

## Sources

- [Physlib/Electromagnetism/Kinematics/MagneticField.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/MagneticField.lean)
