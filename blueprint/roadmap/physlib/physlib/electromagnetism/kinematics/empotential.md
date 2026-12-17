---
declaration: module
origin: cited
lean: Electromagnetism.ElectromagneticPotential, Electromagnetism.ElectromagneticPotential.eq_of_val_eq, Electromagnetism.ElectromagneticPotential.zero_val, Electromagnetism.ElectromagneticPotential.zero_apply, Electromagnetism.ElectromagneticPotential.add_val, Electromagnetism.ElectromagneticPotential.add_apply, Electromagnetism.ElectromagneticPotential.neg_val, Electromagnetism.ElectromagneticPotential.neg_apply
statement: formalized
proof: formalized
---

# The Electromagnetic Potential (EMPotential)

The module `Physlib.Electromagnetism.Kinematics.EMPotential`, [Physlib/Electromagnetism/Kinematics/EMPotential.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean): 59 declarations (10 instances with no name), 16 with a docstring.

## i. Overview

> The electromagnetic potential `A^μ` is the fundamental objects in
> electromagnetism. Mathematically it is related to a connection
> on a `U(1)`-bundle.
>
> We define the electromagnetic potential as a function from
> spacetime to contravariant Lorentz vectors.

## ii. Key results

> - `ElectromagneticPotential` : is the type of electromagnetic potentials.
> - `ElectromagneticPotential.deriv` : the derivative tensor `∂_μ A^ν`.
> - `ElectromagneticPotential.contDiff_deriv_deriv_component` : the second derivatives
>   `∂_μ ∂_ν A^ρ` are `C^n` if the potential is `C^{n+2}`.
> - `ElectromagneticPotential.contDiff_deriv` : the derivative tensor is `C^n` if the potential
>   is `C^{n+1}`.

## iv. References

> * https://quantummechanics.ucsd.edu/ph130a/130\_notes/node452.html. [ref: ucsd\_ph130a\_node452]
> * https://ph.qmul.ac.uk/sites/default/files/EMT10new.pdf. [ref: qmul\_emt10\_notes]

## A. The electromagnetic potential

> We define the electromagnetic potential as a function from spacetime to
> contravariant Lorentz vectors, and prove some simple results about it.

**`Electromagnetism.ElectromagneticPotential`**, a structure, [line 71](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L71).

> The electromagnetic potential is a tensor `A^μ`.

```lean
structure ElectromagneticPotential (d : ℕ := 3) where
  /-- The underlying map from `SpaceTime d` to `Lorentz.Vector d` associated
    with an electromagnetic potential. -/
  val : SpaceTime d → Lorentz.Vector d
```

**`Electromagnetism.ElectromagneticPotential.eq_of_val_eq`**, a lemma, [line 87](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L87).

```lean
lemma eq_of_val_eq (A B : ElectromagneticPotential d) (h : A.val = B.val) : A = B
```

## A.1. Basic instances on the type of electromagnetic potentials

**An instance with no name**, [line 96](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L96).

```lean
instance {d} : CoeFun (ElectromagneticPotential d)
    (fun _ => SpaceTime d → Lorentz.Vector d)
```

**An instance with no name**, [line 100](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L100).

```lean
instance {d} : Zero (ElectromagneticPotential d)
```

**`Electromagnetism.ElectromagneticPotential.zero_val`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L104).

```lean
lemma zero_val {d} : (0 : ElectromagneticPotential d).val = 0
```

**`Electromagnetism.ElectromagneticPotential.zero_apply`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L107).

```lean
lemma zero_apply {d} (x : SpaceTime d) : (0 : ElectromagneticPotential d) x = 0
```

**An instance with no name**, [line 109](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L109).

```lean
instance {d} : Add (ElectromagneticPotential d)
```

**`Electromagnetism.ElectromagneticPotential.add_val`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L113).

```lean
lemma add_val {d} (A B : ElectromagneticPotential d) :
    (A + B).val = A.val + B.val
```

**`Electromagnetism.ElectromagneticPotential.add_apply`**, a lemma, [line 117](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L117).

```lean
lemma add_apply {d} (A B : ElectromagneticPotential d) (x : SpaceTime d) :
    (A + B) x = A x + B x
```

**An instance with no name**, [line 120](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L120).

```lean
instance {d} : Neg (ElectromagneticPotential d)
```

**`Electromagnetism.ElectromagneticPotential.neg_val`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L124).

```lean
lemma neg_val {d} (A : ElectromagneticPotential d) :
    (- A).val = - A.val
```

**`Electromagnetism.ElectromagneticPotential.neg_apply`**, a lemma, [line 128](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L128).

```lean
lemma neg_apply {d} (A : ElectromagneticPotential d) (x : SpaceTime d) :
    (- A) x = - A x
```

**An instance with no name**, [line 131](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L131).

```lean
instance {d} : Sub (ElectromagneticPotential d)
```

**`Electromagnetism.ElectromagneticPotential.sub_val`**, a lemma, [line 135](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L135).

```lean
lemma sub_val {d} (A B : ElectromagneticPotential d) :
    (A - B).val = A.val - B.val
```

**`Electromagnetism.ElectromagneticPotential.sub_apply`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L139).

```lean
lemma sub_apply {d} (A B : ElectromagneticPotential d) (x : SpaceTime d) :
    (A - B) x = A x - B x
```

**An instance with no name**, [line 142](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L142).

```lean
instance {d} : AddCommGroup (ElectromagneticPotential d)
```

**An instance with no name**, [line 161](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L161).

```lean
noncomputable instance {d} : SMul ℝ (ElectromagneticPotential d)
```

**`Electromagnetism.ElectromagneticPotential.smul_val`**, a lemma, [line 165](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L165).

```lean
lemma smul_val {d} (r : ℝ) (A : ElectromagneticPotential d) :
    (r • A).val = r • A.val
```

**`Electromagnetism.ElectromagneticPotential.smul_apply`**, a lemma, [line 169](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L169).

```lean
lemma smul_apply {d} (r : ℝ) (A : ElectromagneticPotential d) (x : SpaceTime d) :
    (r • A) x = r • A x
```

## A.2. Basic constructors of the electromagnetic potential

**`Electromagnetism.ElectromagneticPotential.ofScalarPotential`**, a def, [line 180](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L180).

> The electromagnetic potential from a scalar potential, where
> the vector potential is set to zero.

```lean
noncomputable def ofScalarPotential {d} (c : SpeedOfLight)
    (ϕ : Time → Space d → ℝ) : ElectromagneticPotential d
```

**`Electromagnetism.ElectromagneticPotential.ofStaticScalarPotential`**, a def, [line 188](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L188).

> The creation of an electromagnetic potential from a static scalar potential.

```lean
noncomputable def ofStaticScalarPotential {d} (c : SpeedOfLight)
    (ϕ : Space d → ℝ) : ElectromagneticPotential d
```

**`Electromagnetism.ElectromagneticPotential.ofVectorPotential`**, a def, [line 194](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L194).

> The electromagnetic potential from a vector potential, where
> the scalar potential is set equal to zero.

```lean
noncomputable def ofVectorPotential {d} (c : SpeedOfLight)
    (A : Time → Space d → EuclideanSpace ℝ (Fin d)) :
    ElectromagneticPotential d
```

**`Electromagnetism.ElectromagneticPotential.ofStaticVectorPotential`**, a def, [line 203](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L203).

> The creation of an electromagnetic potential from a static vector potential.

```lean
noncomputable def ofStaticVectorPotential {d} (c : SpeedOfLight)
    (A : Space d → EuclideanSpace ℝ (Fin d)) : ElectromagneticPotential d
```

**`Electromagnetism.ElectromagneticPotential.ofPotentials`**, a def, [line 208](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L208).

> The creation of an electromagnetic potential from the non-relativistic potentials.

```lean
noncomputable def ofPotentials {d} (c : SpeedOfLight) (ϕ : Time → Space d → ℝ)
    (A : Time → Space d → EuclideanSpace ℝ (Fin d)) :
    ElectromagneticPotential d
```

**`Electromagnetism.ElectromagneticPotential.ofPotentials_eq_add`**, a lemma, [line 216](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L216).

```lean
lemma ofPotentials_eq_add {d} (c : SpeedOfLight) (ϕ : Time → Space d → ℝ)
    (A : Time → Space d → EuclideanSpace ℝ (Fin d)) :
    ofPotentials c ϕ A = ofScalarPotential c ϕ + ofVectorPotential c A
```

**`Electromagnetism.ElectromagneticPotential.ofStaticPotentials`**, a def, [line 226](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L226).

> The creation of of an electromagnetic potential from static potentials.

```lean
noncomputable def ofStaticPotentials {d} (c : SpeedOfLight) (ϕ : Space d → ℝ)
    (A : Space d → EuclideanSpace ℝ (Fin d)) : ElectromagneticPotential d
```

**`Electromagnetism.ElectromagneticPotential.ofStaticPotentials_eq_ofPotentials`**, a lemma, [line 230](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L230).

```lean
lemma ofStaticPotentials_eq_ofPotentials {d} (c : SpeedOfLight) (ϕ : Space d → ℝ)
    (A : Space d → EuclideanSpace ℝ (Fin d)) :
    ofStaticPotentials c ϕ A = ofPotentials c (fun _ => ϕ) (fun _ => A)
```

**`Electromagnetism.ElectromagneticPotential.ofElectromagneticField`**, a def, [line 238](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L238).

> The electromagnetic potential from an electric and a magnetic field.
> This defines the electromagnetic potential in the Poincare gauge.

```lean
noncomputable def ofElectromagneticField (c : SpeedOfLight)
    (E : Time → Space 3 → EuclideanSpace ℝ (Fin 3))
    (B : Time → Space 3 → EuclideanSpace ℝ (Fin 3)) :
    ElectromagneticPotential 3
```

## A.3. The group action on the ElectromagneticPotential

**An instance with no name**, [line 252](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L252).

```lean
noncomputable instance {d} : SMul (LorentzGroup d) (ElectromagneticPotential d)
```

**`Electromagnetism.ElectromagneticPotential.action_val`**, a lemma, [line 255](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L255).

```lean
lemma action_val {d} (Λ : LorentzGroup d) (A : ElectromagneticPotential d) :
    (Λ • A).val = fun x => Λ • A (Λ⁻¹ • x)
```

**`Electromagnetism.ElectromagneticPotential.action_apply`**, a lemma, [line 259](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L259).

```lean
lemma action_apply {d} (Λ : LorentzGroup d) (A : ElectromagneticPotential d)
    (x : SpaceTime d) :
    (Λ • A) x = Λ • A (Λ⁻¹ • x)
```

**An instance with no name**, [line 263](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L263).

```lean
noncomputable instance {d} : MulAction (LorentzGroup d) (ElectromagneticPotential d)
```

**An instance with no name**, [line 271](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L271).

```lean
noncomputable instance {d} :
    DistribMulAction (LorentzGroup d) (ElectromagneticPotential d)
```

### A.4. Differentiability

> We show that the potential and its derivatives are differentiable (or smooth) if the potential
> is, in the forms `fun_prop` cannot derive on its own. Differentiability of a component
> `fun x => A x μ` of a differentiable potential is found by `fun_prop` directly.

**`Electromagnetism.ElectromagneticPotential.differentiable_action`**, a lemma, [line 292](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L292).

```lean
lemma differentiable_action {d} (Λ : LorentzGroup d) (A : ElectromagneticPotential d)
    (hA : Differentiable ℝ A) : Differentiable ℝ (Λ • A).val
```

**`Electromagnetism.ElectromagneticPotential.contDiff_action`**, a lemma, [line 299](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L299).

```lean
lemma contDiff_action {d} (Λ : LorentzGroup d) (A : ElectromagneticPotential d)
    (hA : ContDiff ℝ n A) : ContDiff ℝ n (fun x => Λ • A (Λ⁻¹ • x))
```

**`Electromagnetism.ElectromagneticPotential.differentiable_spaceTimeDeriv_of_smooth`**, a lemma, [line 306](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L306).

> The derivative `∂_ μ A` of a smooth potential is differentiable.

```lean
lemma differentiable_spaceTimeDeriv_of_smooth {d} {A : ElectromagneticPotential d}
    (hA : ContDiff ℝ ∞ A) (μ : Fin 1 ⊕ Fin d) : Differentiable ℝ (∂_ μ A)
```

**`Electromagnetism.ElectromagneticPotential.contDiff_spaceTimeDeriv_of_smooth`**, a lemma, [line 313](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L313).

> The derivative `∂_ μ A` of a smooth potential is `C^n`.

```lean
lemma contDiff_spaceTimeDeriv_of_smooth {n : ℕ} {d} {A : ElectromagneticPotential d}
    (hA : ContDiff ℝ ∞ A) (μ : Fin 1 ⊕ Fin d) : ContDiff ℝ n (∂_ μ A)
```

#### A.4.1. Differentiability of the derivative of the potential

> The derivatives `∂_ μ A x ν` of the potential are `C^n` if the potential is `C^{n+2}`.
> This is what is needed to make sense of second derivatives of the potential, as appear for
> example in Maxwell's equations. Differentiability for a `C^3` potential follows by `fun_prop`
> from these lemmas and `SpaceTime.differentiable_deriv`, so is not stated separately.
>
> A second derivative of a component can be written in two ways: as `∂_ μ (fun x => ∂_ ν A x ρ) x`,
> the derivative of the real-valued component `∂_ ν A x ρ` (the `_component` lemmas), or as
> `∂_ μ (∂_ ν A) x ρ`, the component of the derivative of the vector-valued `∂_ ν A`
> (the `_apply` lemmas). The two agree for a `C^2` potential by `SpaceTime.deriv_apply_eq`.
>
> The differentiability of the first-derivative components `∂_ μ A x ν` for a `C^2` (or
> `C^{n+1}`) potential is found by `fun_prop` directly, so only the smooth variants are stated.

**`Electromagnetism.ElectromagneticPotential.contDiff_deriv_deriv_component`**, a lemma, [line 339](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L339).

> The second derivatives `∂_ μ ∂_ ν A^ρ` of a `C^{n+2}` potential are `C^n`.

```lean
lemma contDiff_deriv_deriv_component {n} {d} {A : ElectromagneticPotential d}
    (hA : ContDiff ℝ (n + 2) A) (μ ν ρ : Fin 1 ⊕ Fin d) :
    ContDiff ℝ n (fun x => ∂_ μ (fun x => ∂_ ν A x ρ) x)
```

**`Electromagnetism.ElectromagneticPotential.contDiff_deriv_deriv_apply`**, a lemma, [line 347](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L347).

> The `ρ` component of `∂_ μ (∂_ ν A)` is `C^n` for a `C^{n+2}` potential.

```lean
lemma contDiff_deriv_deriv_apply {n} {d} {A : ElectromagneticPotential d}
    (hA : ContDiff ℝ (n + 2) A) (μ ν ρ : Fin 1 ⊕ Fin d) :
    ContDiff ℝ n (fun x => ∂_ μ (∂_ ν A) x ρ)
```

**`Electromagnetism.ElectromagneticPotential.differentiable_deriv_deriv_apply_of_smooth`**, a lemma, [line 357](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L357).

```lean
lemma differentiable_deriv_deriv_apply_of_smooth {d} {A : ElectromagneticPotential d}
    (hA : ContDiff ℝ ∞ A) (μ ν ρ : Fin 1 ⊕ Fin d) :
    Differentiable ℝ (fun x => ∂_ μ (∂_ ν A) x ρ)
```

### A.5. Differentiability in terms of constructors

**`Electromagnetism.ElectromagneticPotential.differentiable_ofScalarPotential`**, a lemma, [line 369](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L369).

```lean
lemma differentiable_ofScalarPotential {d} (c : SpeedOfLight) (φ : Time → Space d → ℝ)
    (hϕ : Differentiable ℝ ↿φ) : Differentiable ℝ (ofScalarPotential c φ)
```

**`Electromagnetism.ElectromagneticPotential.contDiff_ofScalarPotential`**, a lemma, [line 377](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L377).

```lean
lemma contDiff_ofScalarPotential {n} {d} (c : SpeedOfLight) (φ : Time → Space d → ℝ)
    (hϕ : ContDiff ℝ n ↿φ) : ContDiff ℝ n (ofScalarPotential c φ)
```

**`Electromagnetism.ElectromagneticPotential.differentiable_ofVectorPotential`**, a lemma, [line 385](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L385).

```lean
lemma differentiable_ofVectorPotential {d} (c : SpeedOfLight)
    (A : Time → Space d → EuclideanSpace ℝ (Fin d))
    (hA : Differentiable ℝ ↿A) : Differentiable ℝ (ofVectorPotential c A)
```

**`Electromagnetism.ElectromagneticPotential.contDiff_ofVectorPotential`**, a lemma, [line 394](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L394).

```lean
lemma contDiff_ofVectorPotential {n} {d} (c : SpeedOfLight)
    (A : Time → Space d → EuclideanSpace ℝ (Fin d))
    (hA : ContDiff ℝ n ↿A) : ContDiff ℝ n (ofVectorPotential c A)
```

**`Electromagnetism.ElectromagneticPotential.differentiable_ofPotentials`**, a lemma, [line 403](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L403).

```lean
lemma differentiable_ofPotentials {d} (c : SpeedOfLight) (φ : Time → Space d → ℝ)
    (A : Time → Space d → EuclideanSpace ℝ (Fin d)) (hϕ : Differentiable ℝ ↿φ)
    (hA : Differentiable ℝ ↿A) : Differentiable ℝ (ofPotentials c φ A)
```

**`Electromagnetism.ElectromagneticPotential.contDiff_ofPotentials`**, a lemma, [line 412](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L412).

```lean
lemma contDiff_ofPotentials {n} {d} (c : SpeedOfLight) (φ : Time → Space d → ℝ)
    (A : Time → Space d → EuclideanSpace ℝ (Fin d)) (hϕ : ContDiff ℝ n ↿φ)
    (hA : ContDiff ℝ n ↿A) : ContDiff ℝ n (ofPotentials c φ A)
```

**`Electromagnetism.ElectromagneticPotential.contDiff_ofElectromagneticField`**, a lemma, [line 422](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L422).

```lean
lemma contDiff_ofElectromagneticField {n : ℕ} (c : SpeedOfLight)
    (E : Time → Space 3 → EuclideanSpace ℝ (Fin 3))
    (B : Time → Space 3 → EuclideanSpace ℝ (Fin 3)) (hE : ContDiff ℝ n ↿E)
    (hB : ContDiff ℝ n ↿B) : ContDiff ℝ n (ofElectromagneticField c E B)
```

### A.6. The action on the space-time derivatives

> Given a ElectromagneticPotential `A^μ`, we can consider its derivative `∂_μ A^ν`.
> Under a Lorentz transformation `Λ`, this transforms as
> `∂_ μ (Λ • A)`, we write an expression for this in terms of the tensor.
> `∂_ ρ A (Λ⁻¹ • x) κ`.

**`Electromagnetism.ElectromagneticPotential.spaceTime_deriv_action_eq_sum`**, a lemma, [line 470](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L470).

```lean
lemma spaceTime_deriv_action_eq_sum {d} {μ ν : Fin 1 ⊕ Fin d} {x : SpaceTime d}
    (Λ : LorentzGroup d) (A : ElectromagneticPotential d) (hA : Differentiable ℝ A) :
    ∂_ μ (Λ • A) x ν = ∑ κ, ∑ ρ, (Λ.1 ν κ * Λ⁻¹.1 ρ μ) * ∂_ ρ A (Λ⁻¹ • x) κ
```

### A.7. Variational adjoint derivative of component

> We find the variational adjoint derivative of the components of the potential.
> This will be used to find e.g. the variational derivative of the kinetic term,
> and derive the equations of motion.

**`Electromagnetism.ElectromagneticPotential.hasVarAdjDerivAt_component`**, a lemma, [line 491](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L491).

```lean
lemma hasVarAdjDerivAt_component {d : ℕ} (μ : Fin 1 ⊕ Fin d) (A : SpaceTime d → Lorentz.Vector d)
    (hA : ContDiff ℝ ∞ A) :
        HasVarAdjDerivAt (fun (A' : SpaceTime d → Lorentz.Vector d) x => A' x μ)
          (fun (A' : SpaceTime d → ℝ) x => A' x • Lorentz.Vector.basis μ) A
```

### A.8. Variational adjoint derivative of derivatives of the potential

> We find the variational adjoint derivative of the derivatives of the components of the potential.
> This will again be used to find the variational derivative of the kinetic term,
> and derive the equations of motion (Maxwell's equations).

**`Electromagnetism.ElectromagneticPotential.deriv_hasVarAdjDerivAt`**, a lemma, [line 520](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L520).

```lean
lemma deriv_hasVarAdjDerivAt {d} (μ ν : Fin 1 ⊕ Fin d) (A : SpaceTime d → Lorentz.Vector d)
    (hA : ContDiff ℝ ∞ A) :
    HasVarAdjDerivAt (fun (A : SpaceTime d → Lorentz.Vector d) x => ∂_ μ A x ν)
      (fun ψ x => - (fderiv ℝ ψ x) (Lorentz.Vector.basis μ) • Lorentz.Vector.basis ν) A
```

## B. The derivative tensor of the electromagnetic potential

> We define the derivative as a tensor in `Lorentz.CoVector ⊗[ℝ] Lorentz.Vector` for the
> electromagnetic potential `A^μ`. We then prove that this tensor transforms correctly
> under Lorentz transformations.

**`Electromagnetism.ElectromagneticPotential.deriv`**, a def, [line 544](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L544).

> The derivative of the electric potential, `∂_μ A^ν`.

```lean
noncomputable def deriv {d} (A : ElectromagneticPotential d) :
    SpaceTime d → Lorentz.CoVector d ⊗[ℝ] Lorentz.Vector d
```

**`Electromagnetism.ElectromagneticPotential.deriv_eq_tensorDeriv`**, a lemma, [line 548](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L548).

```lean
lemma deriv_eq_tensorDeriv {d} (A : ElectromagneticPotential d)
    (hA : Differentiable ℝ A) (x : SpaceTime d) :
    A.deriv x = derivOfTensor A.val x
```

### B.1. Equivariance of the derivative tensor

> We show that the derivative tensor is equivariant under the action of the Lorentz group.
> That is, `∂_μ (fun x => Λ • A (Λ⁻¹ • x)) = Λ • (∂_μ A (Λ⁻¹ • x))`, or in words:
> applying the Lorentz transformation to the potential and then taking the derivative is the same
> as taking the derivative and then applying the Lorentz transformation to the resulting tensor.

**`Electromagnetism.ElectromagneticPotential.deriv_equivariant`**, a lemma, [line 582](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L582).

```lean
lemma deriv_equivariant {d} {x : SpaceTime d} (A : ElectromagneticPotential d)
    (Λ : LorentzGroup d)
    (hf : Differentiable ℝ A) : deriv (Λ • A) x = Λ • (deriv A (Λ⁻¹ • x))
```

### B.2. The elements of the derivative tensor in terms of the basis

> We show that in the standard basis, the elements of the derivative tensor
> are just equal to `∂_ μ A x ν`.

**`Electromagnetism.ElectromagneticPotential.tensorDeriv_eval_eq`**, a lemma, [line 599](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L599).

> Evaluation of the tensor components of `∂_ μ A x ν`.

```lean
lemma tensorDeriv_eval_eq {d} {A : ElectromagneticPotential d} (hA : Differentiable ℝ A)
    (x : SpaceTime d) (μ ν : Fin 1 ⊕ Fin d) :
    toScalar {derivOfTensor A.val x | [μ] [ν]}ᵀ = ∂_ μ A x ν
```

**`Electromagnetism.ElectromagneticPotential.deriv_basis_repr_apply`**, a lemma, [line 629](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L629).

```lean
lemma deriv_basis_repr_apply {d} {μν : (Fin 1 ⊕ Fin d) × (Fin 1 ⊕ Fin d)}
    (A : ElectromagneticPotential d)
    (x : SpaceTime d) :
    (Lorentz.CoVector.basis.tensorProduct Lorentz.Vector.basis).repr (deriv A x) μν =
    ∂_ μν.1 A x μν.2
```

**`Electromagnetism.ElectromagneticPotential.toTensor_deriv_basis_repr_apply`**, a lemma, [line 637](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L637).

```lean
lemma toTensor_deriv_basis_repr_apply {d} (A : ElectromagneticPotential d)
    (x : SpaceTime d) (b : ComponentIdx (S := realLorentzTensor d)
      (Fin.append ![Color.down] ![Color.up])) :
    (Tensor.basis _).repr (Tensorial.toTensor (deriv A x)) b =
    ∂_ (b 0) A x (b 1)
```

### B.3. Differentiability of the derivative tensor

> We show that the derivative tensor `∂_μ A^ν`, as a function on spacetime, is differentiable
> (or `C^n`) if the potential is `C^2` (or `C^{n+1}`).

**`Electromagnetism.ElectromagneticPotential.differentiable_deriv`**, a lemma, [line 667](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L667).

> The derivative tensor of a `C^2` potential is differentiable.

```lean
lemma differentiable_deriv {d} {A : ElectromagneticPotential d} (hA : ContDiff ℝ 2 A) :
    Differentiable ℝ A.deriv
```

**`Electromagnetism.ElectromagneticPotential.differentiable_deriv_of_smooth`**, a lemma, [line 673](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L673).

```lean
lemma differentiable_deriv_of_smooth {d} {A : ElectromagneticPotential d}
    (hA : ContDiff ℝ ∞ A) : Differentiable ℝ A.deriv
```

**`Electromagnetism.ElectromagneticPotential.contDiff_deriv`**, a lemma, [line 679](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean#L679).

> The derivative tensor of a `C^{n+1}` potential is `C^n`.

```lean
lemma contDiff_deriv {n} {d} {A : ElectromagneticPotential d} (hA : ContDiff ℝ (n + 1) A) :
    ContDiff ℝ n A.deriv
```

## Depends on

- [Variational adjoint derivative](../../mathematics/variationalcalculus/hasvaradjderiv.md)
- [Time slice](../../spaceandtime/spacetime/timeslice.md)

## Sources

- [Physlib/Electromagnetism/Kinematics/EMPotential.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Electromagnetism/Kinematics/EMPotential.lean)
