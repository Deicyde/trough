---
declaration: module
origin: cited
lean: Electromagnetism.ElectromagneticPotential.electricField_apply_x_boost_zero, Electromagnetism.ElectromagneticPotential.electricField_apply_x_boost_succ, Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_apply_x_boost_zero_succ, Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_apply_x_boost_succ_succ, Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_x_boost_of_rest_zero, Electromagnetism.ElectromagneticPotential.electricField_sq_sub_magneticFieldMatrix_sq_x_boost
statement: formalized
proof: formalized
---

# Boosts on the electric and magnetic fields

The module `Physlib.Electromagnetism.Kinematics.Boosts`, [Physlib/Electromagnetism/Kinematics/Boosts.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Electromagnetism/Kinematics/Boosts.lean): 6 declarations, 2 with a docstring.

## i. Overview

> We find the transformations of the electric and magnetic field matrix under
> boosts in the 'x' direction. We do this in full-generality for `d+1` space dimensions.

## ii. Key results

> - `electricField_apply_x_boost_zero` : The transformation of the x-component of the electric
>   field under a boost in the 'x' direction.
> - `electricField_apply_x_boost_succ` : The transformation of the other components of the electric
>   field under a boost in the 'x' direction.
> - `magneticFieldMatrix_apply_x_boost_zero_succ` : The transformation of the 'x-components' of the
>   magnetic field matrix under a boost in the 'x' direction
> - `magneticFieldMatrix_apply_x_boost_succ_succ` : The transformation of the other components of the
>   magnetic field matrix under a boost in the 'x' direction.
> - `magneticFieldMatrix_x_boost_of_rest_zero` : Boosted law `B_{0, i+1} = (β / c) E_{i+1}`
>   when the rest-frame magnetic component vanishes.
> - `electricField_sq_sub_magneticFieldMatrix_sq_x_boost` : Boost invariance of
>   `E_{i+1}² - c² B_{0, i+1}²`.

## iv. References

> * https://en.wikipedia.org/wiki/Classical\_electromagnetism\_and\_special\_relativity.
>   [ref: wiki\_classical\_em\_and\_sr]

## A. Boost of the electric field

### A.1. Boost of the x-component of the electric field

**`Electromagnetism.ElectromagneticPotential.electricField_apply_x_boost_zero`**, a lemma, [line 71](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Electromagnetism/Kinematics/Boosts.lean#L71).

```lean
lemma electricField_apply_x_boost_zero {d : ℕ} {c : SpeedOfLight} (β : ℝ) (hβ : |β| < 1)
    (A : ElectromagneticPotential d.succ) (hA : Differentiable ℝ A) (t : Time) (x : Space d.succ) :
    let Λ := LorentzGroup.boost (d := d.succ) 0 β hβ
    let t' : Time := γ β * (t.val + β /c * x 0)
    let x' : Space d.succ := ⟨fun
      | 0 => γ β * (x 0 + c * β * t.val)
      | ⟨Nat.succ n, ih⟩ => x ⟨Nat.succ n, ih⟩⟩
    electricField c (Λ • A) t x 0 =
    A.electricField c t' x' 0
```

### A.2. Boost of other components of the electric field

**`Electromagnetism.ElectromagneticPotential.electricField_apply_x_boost_succ`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Electromagnetism/Kinematics/Boosts.lean#L106).

```lean
lemma electricField_apply_x_boost_succ {d : ℕ} {c : SpeedOfLight} (β : ℝ) (hβ : |β| < 1)
    (A : ElectromagneticPotential d.succ) (hA : Differentiable ℝ A) (t : Time) (x : Space d.succ)
    (i : Fin d) :
    let Λ := LorentzGroup.boost (d := d.succ) 0 β hβ
    let t' : Time := γ β * (t.val + β /c * x 0)
    let x' : Space d.succ := ⟨fun
      | 0 => γ β * (x 0 + c * β * t.val)
      | ⟨Nat.succ n, ih⟩ => x ⟨Nat.succ n, ih⟩⟩
    electricField c (Λ • A) t x i.succ =
    γ β * (A.electricField c t' x' i.succ + c * β * A.magneticFieldMatrix c t' x' (0, i.succ))
```

## B. Boost of the magnetic field

### B.1. Boost of the 'x-components' of the magnetic field matrix

**`Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_apply_x_boost_zero_succ`**, a lemma, [line 142](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Electromagnetism/Kinematics/Boosts.lean#L142).

```lean
lemma magneticFieldMatrix_apply_x_boost_zero_succ {d : ℕ} {c : SpeedOfLight} (β : ℝ) (hβ : |β| < 1)
    (A : ElectromagneticPotential d.succ) (hA : Differentiable ℝ A) (t : Time) (x : Space d.succ)
    (i : Fin d) :
    let Λ := LorentzGroup.boost (d := d.succ) 0 β hβ
    let t' : Time := γ β * (t.val + β /c * x 0)
    let x' : Space d.succ := ⟨fun
      | 0 => γ β * (x 0 + c * β * t.val)
      | ⟨Nat.succ n, ih⟩ => x ⟨Nat.succ n, ih⟩⟩
    magneticFieldMatrix c (Λ • A) t x (0, i.succ) =
    γ β * (A.magneticFieldMatrix c t' x' (0, i.succ) + β / c * A.electricField c t' x' i.succ)
```

### B.2. Boost of the other components of the magnetic field matrix

**`Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_apply_x_boost_succ_succ`**, a lemma, [line 170](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Electromagnetism/Kinematics/Boosts.lean#L170).

```lean
lemma magneticFieldMatrix_apply_x_boost_succ_succ {d : ℕ} {c : SpeedOfLight} (β : ℝ) (hβ : |β| < 1)
    (A : ElectromagneticPotential d.succ) (hA : Differentiable ℝ A) (t : Time) (x : Space d.succ)
    (i j : Fin d) :
    let Λ := LorentzGroup.boost (d := d.succ) 0 β hβ
    let t' : Time := γ β * (t.val + β /c * x 0)
    let x' : Space d.succ := ⟨fun
      | 0 => γ β * (x 0 + c * β * t.val)
      | ⟨Nat.succ n, ih⟩ => x ⟨Nat.succ n, ih⟩⟩
    magneticFieldMatrix c (Λ • A) t x (i.succ, j.succ) =
    A.magneticFieldMatrix c t' x' (i.succ, j.succ)
```

## C. Boost invariants and purely electric rest frames

> Consider an electromagnetic potential `A` whose magnetic field vanishes in its rest frame
> (a purely electric rest frame, such as the field of a static charge distribution). In particular,
> each transverse magnetic component `A.magneticFieldMatrix c t' x' (0, i.succ)` vanishes at the
> corresponding rest-frame event `(t', x')`. Under an `x`-boost `Λ` with speed parameter `β`
> (`|β| < 1`), the boosted potential `Λ • A` acquires a transverse electric field
> `E_{i+1} = γ E'_{i+1}` and an induced magnetic field component `B_{0, i+1} = (β / c) E_{i+1}`
> generated purely by the rest-frame electric field.
>
> For a general electromagnetic potential `A` (not necessarily purely electric), we also prove
> exact invariance of the transverse quadratic combination `E_{i+1}² - c² B_{0, i+1}²` under
> an `x`-boost.

**`Electromagnetism.ElectromagneticPotential.magneticFieldMatrix_x_boost_of_rest_zero`**, a lemma, [line 208](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Electromagnetism/Kinematics/Boosts.lean#L208).

> When the rest-frame transverse magnetic component `B'_{0, i+1}` vanishes at `(t', x')` (for
> instance in a purely electric rest frame where the magnetic field of `A` is identically zero), an
> `x`-boost of speed `β` (`|β| < 1`) produces `E_{i+1} = γ E'_{i+1}` and an induced magnetic
> component `B_{0, i+1} = (β / c) E_{i+1}` in the boosted frame.

```lean
lemma magneticFieldMatrix_x_boost_of_rest_zero {d : ℕ} {c : SpeedOfLight} (β : ℝ) (hβ : |β| < 1)
    (A : ElectromagneticPotential d.succ) (hA : Differentiable ℝ A) (t : Time) (x : Space d.succ)
    (i : Fin d)
    (hB0 :
      let t' : Time := γ β * (t.val + β / c * x 0)
      let x' : Space d.succ := ⟨fun
        | 0 => γ β * (x 0 + c * β * t.val)
        | ⟨Nat.succ n, ih⟩ => x ⟨Nat.succ n, ih⟩⟩
      A.magneticFieldMatrix c t' x' (0, i.succ) = 0) :
    let Λ := LorentzGroup.boost (d := d.succ) 0 β hβ
    magneticFieldMatrix c (Λ • A) t x (0, i.succ) =
      (β / c) * electricField c (Λ • A) t x i.succ
```

**`Electromagnetism.ElectromagneticPotential.electricField_sq_sub_magneticFieldMatrix_sq_x_boost`**, a lemma, [line 229](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Electromagnetism/Kinematics/Boosts.lean#L229).

> Exact Lorentz invariance of the transverse quadratic combination `E_{i+1}² - c² B_{0, i+1}²`
> under an `x`-boost in arbitrary spatial dimension `d + 1`.

```lean
lemma electricField_sq_sub_magneticFieldMatrix_sq_x_boost {d : ℕ} {c : SpeedOfLight}
    (β : ℝ) (hβ : |β| < 1)
    (A : ElectromagneticPotential d.succ) (hA : Differentiable ℝ A) (t : Time) (x : Space d.succ)
    (i : Fin d) :
    let Λ := LorentzGroup.boost (d := d.succ) 0 β hβ
    let t' : Time := γ β * (t.val + β / c * x 0)
    let x' : Space d.succ := ⟨fun
      | 0 => γ β * (x 0 + c * β * t.val)
      | ⟨Nat.succ n, ih⟩ => x ⟨Nat.succ n, ih⟩⟩
    (electricField c (Λ • A) t x i.succ) ^ 2 -
      (c : ℝ) ^ 2 * (magneticFieldMatrix c (Λ • A) t x (0, i.succ)) ^ 2 =
    (A.electricField c t' x' i.succ) ^ 2 -
      (c : ℝ) ^ 2 * (A.magneticFieldMatrix c t' x' (0, i.succ)) ^ 2
```

## Depends on

- [The Magnetic Field (Kinematics/MagneticField)](magneticfield.md)
- [Boosts in the Lorentz group](../../relativity/lorentzgroup/boosts-basic.md)

## Proof depends on

- [Boosts of space time](../../spaceandtime/spacetime/boosts.md)

## Sources

- [Physlib/Electromagnetism/Kinematics/Boosts.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Electromagnetism/Kinematics/Boosts.lean)
