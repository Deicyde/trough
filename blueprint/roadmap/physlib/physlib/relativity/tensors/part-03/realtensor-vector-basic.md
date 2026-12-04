---
declaration: module
origin: cited
lean: Lorentz.Vector, Lorentz.Vector.eq_of_apply_eq, Lorentz.Vector.valEquiv, Lorentz.Vector.valLinearEquiv, Lorentz.Vector.valLinearEquiv_apply, Lorentz.Vector.valLinearEquiv_symm_apply, Lorentz.Vector.equivEuclid, Lorentz.Vector.equivEuclid_apply
statement: formalized
proof: formalized
---

# Lorentz vectors

The module `Physlib.Relativity.Tensors.RealTensor.Vector.Basic`, [Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean): 71 declarations (7 instances with no name), 20 with a docstring.

> The real Lorentz vectors `v^μ` in `1 + d` dimensions, as a structure around their components.

## i. Overview

> `Lorentz.Vector d` is a one-field structure around the components `Fin 1 ⊕ Fin d → ℝ` of a vector
> with an upper index, so that a vector is not a covector (`Lorentz.CoVector d`). It is a real vector
> space, a normed space and an inner product space through its components (A). Its standard basis
> is labelled by `Fin 1 ⊕ Fin d` (B). The spatial part and the time component are continuous linear
> maps (C, D). The vector space is a smooth manifold (E). The inner product is the Euclidean one of
> the components, not the Minkowski product (F).

## ii. Key results

> - `Lorentz.Vector` : a real Lorentz vector, a structure around its components.
> - `Lorentz.Vector.basis` : the standard basis.
> - `Lorentz.Vector.spatialPart`, `Lorentz.Vector.timeComponent` : the spatial and time components.

## iv. References

> There are no known references for the material in this module.

## A. The vector space

**`Lorentz.Vector`**, a structure, [line 65](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L65).

> Real contravariant Lorentz vector.

```lean
structure Vector (d : ℕ := 3) where
  /-- The components of the vector. -/
  val : Fin 1 ⊕ Fin d → ℝ
```

**An instance with no name**, [line 71](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L71).

```lean
instance {d} : CoeFun (Vector d) (fun _ => Fin 1 ⊕ Fin d → ℝ)
```

**`Lorentz.Vector.eq_of_apply_eq`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L75).

```lean
lemma eq_of_apply_eq {d : ℕ} {v w : Vector d} (h : ∀ i, v i = w i) : v = w
```

**`Lorentz.Vector.valEquiv`**, a def, [line 79](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L79).

> The equivalence between `Vector d` and its components `Fin 1 ⊕ Fin d → ℝ`.

```lean
def valEquiv (d : ℕ) : Vector d ≃ (Fin 1 ⊕ Fin d → ℝ)
```

**An instance with no name**, [line 85](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L85).

```lean
instance {d} : AddCommGroup (Vector d)
```

**An instance with no name**, [line 87](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L87).

```lean
instance {d} : Module ℝ (Vector d)
```

**`Lorentz.Vector.valLinearEquiv`**, a def, [line 90](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L90).

> The linear equivalence between `Vector d` and its components `Fin 1 ⊕ Fin d → ℝ`.

```lean
def valLinearEquiv (d : ℕ) : Vector d ≃ₗ[ℝ] (Fin 1 ⊕ Fin d → ℝ)
```

**`Lorentz.Vector.valLinearEquiv_apply`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L94).

```lean
lemma valLinearEquiv_apply {d : ℕ} (v : Vector d) : valLinearEquiv d v = v.val
```

**`Lorentz.Vector.valLinearEquiv_symm_apply`**, a lemma, [line 97](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L97).

```lean
lemma valLinearEquiv_symm_apply {d : ℕ} (f : Fin 1 ⊕ Fin d → ℝ) :
    (valLinearEquiv d).symm f = ⟨f⟩
```

**An instance with no name**, [line 100](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L100).

```lean
instance {d} : FiniteDimensional ℝ (Vector d)
```

**`Lorentz.Vector.equivEuclid`**, a def, [line 104](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L104).

> The equivalence between `Vector d` and `EuclideanSpace ℝ (Fin 1 ⊕ Fin d)`.

```lean
def equivEuclid (d : ℕ) :
    Vector d ≃ₗ[ℝ] EuclideanSpace ℝ (Fin 1 ⊕ Fin d)
```

**`Lorentz.Vector.equivEuclid_apply`**, a lemma, [line 109](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L109).

```lean
lemma equivEuclid_apply (d : ℕ) (v : Vector d) (i : Fin 1 ⊕ Fin d) :
    equivEuclid d v i = v i
```

**An instance with no name**, [line 112](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L112).

```lean
instance (d : ℕ) : Norm (Vector d)
```

**`Lorentz.Vector.norm_eq_equivEuclid`**, a lemma, [line 115](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L115).

```lean
lemma norm_eq_equivEuclid (d : ℕ) (v : Vector d) :
    ‖v‖ = ‖equivEuclid d v‖
```

**`Lorentz.Vector.abs_component_le_norm`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L119).

```lean
lemma abs_component_le_norm {d : ℕ} (v : Vector d) (i : Fin 1 ⊕ Fin d) :
    |v i| ≤ ‖v‖
```

**`Lorentz.Vector.isNormedAddCommGroup`**, an instance, [line 127](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L127).

```lean
instance isNormedAddCommGroup (d : ℕ) : NormedAddCommGroup (Vector d)
```

**`Lorentz.Vector.isNormedSpace`**, an instance, [line 141](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L141).

```lean
instance isNormedSpace (d : ℕ) : NormedSpace ℝ (Vector d)
```

**An instance with no name**, [line 147](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L147).

```lean
instance (d : ℕ) : Inner ℝ (Vector d)
```

**`Lorentz.Vector.inner_eq_equivEuclid`**, a lemma, [line 150](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L150).

```lean
lemma inner_eq_equivEuclid (d : ℕ) (v w : Vector d) :
    ⟪v, w⟫_ℝ = ⟪equivEuclid d v, equivEuclid d w⟫_ℝ
```

**`Lorentz.Vector.innerProductSpace`**, an instance, [line 154](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L154).

> The Euclidean inner product structure on `CoVector`.

```lean
instance innerProductSpace (d : ℕ) : InnerProductSpace ℝ (Vector d)
```

**`Lorentz.Vector.inner_eq_sum`**, a lemma, [line 169](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L169).

> The inner product on `Vector d` as a sum over components.

```lean
lemma inner_eq_sum {d : ℕ} (v w : Vector d) : ⟪v, w⟫_ℝ = ∑ μ, v μ * w μ
```

**An instance with no name**, [line 174](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L174).

> The instance of a `ChartedSpace` on `Vector d`.

```lean
instance : ChartedSpace (Vector d) (Vector d)
```

**`Lorentz.Vector.ext_of_apply`**, a lemma, [line 176](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L176).

```lean
lemma ext_of_apply {d} {v w : Vector d} (h : ∀ i, v i = w i) : v = w
```

**`Lorentz.Vector.apply_smul`**, a lemma, [line 182](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L182).

```lean
lemma apply_smul {d : ℕ} (c : ℝ) (v : Vector d) (i : Fin 1 ⊕ Fin d) :
    (c • v) i = c * v i
```

**`Lorentz.Vector.apply_add`**, a lemma, [line 186](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L186).

```lean
lemma apply_add {d : ℕ} (v w : Vector d) (i : Fin 1 ⊕ Fin d) :
    (v + w) i = v i + w i
```

**`Lorentz.Vector.apply_sub`**, a lemma, [line 190](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L190).

```lean
lemma apply_sub {d : ℕ} (v w : Vector d) (i : Fin 1 ⊕ Fin d) :
    (v - w) i = v i - w i
```

**`Lorentz.Vector.apply_sum`**, a lemma, [line 193](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L193).

```lean
lemma apply_sum {d : ℕ} {ι : Type} [Fintype ι] (f : ι → Vector d) (i : Fin 1 ⊕ Fin d) :
    (∑ j, f j) i = ∑ j, f j i
```

**`Lorentz.Vector.neg_apply`**, a lemma, [line 213](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L213).

```lean
lemma neg_apply {d : ℕ} (v : Vector d) (i : Fin 1 ⊕ Fin d) :
    (-v) i = - v i
```

**`Lorentz.Vector.zero_apply`**, a lemma, [line 217](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L217).

```lean
lemma zero_apply {d : ℕ} (i : Fin 1 ⊕ Fin d) :
    (0 : Vector d) i = 0
```

**`Lorentz.Vector.coordCLM`**, a def, [line 221](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L221).

> The continuous linear map from a Lorentz vector to one of its coordinates.

```lean
def coordCLM {d : ℕ} (i : Fin 1 ⊕ Fin d) : Vector d →L[ℝ] ℝ
```

**`Lorentz.Vector.coordCLM_apply`**, a lemma, [line 226](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L226).

```lean
lemma coordCLM_apply {d : ℕ} (i : Fin 1 ⊕ Fin d) (v : Vector d) :
    coordCLM i v = v i
```

**`Lorentz.Vector.coord_continuous`**, a lemma, [line 230](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L230).

```lean
lemma coord_continuous {d : ℕ} (i : Fin 1 ⊕ Fin d) :
    Continuous (fun v : Vector d => v i)
```

**`Lorentz.Vector.coord_contDiff`**, a lemma, [line 235](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L235).

```lean
lemma coord_contDiff {n} {d : ℕ} (i : Fin 1 ⊕ Fin d) :
    ContDiff ℝ n (fun v : Vector d => v i)
```

**`Lorentz.Vector.coord_differentiable`**, a lemma, [line 240](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L240).

```lean
lemma coord_differentiable {d : ℕ} (i : Fin 1 ⊕ Fin d) :
    Differentiable ℝ (fun v : Vector d => v i)
```

**`Lorentz.Vector.coord_differentiableAt`**, a lemma, [line 245](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L245).

```lean
lemma coord_differentiableAt {d : ℕ} (i : Fin 1 ⊕ Fin d) (v : Vector d) :
    DifferentiableAt ℝ (fun v : Vector d => v i) v
```

**`Lorentz.Vector.euclidCLE`**, a def, [line 250](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L250).

> The continuous linear equivalence between `Vector d` and Euclidean space.

```lean
def euclidCLE (d : ℕ) : Vector d ≃L[ℝ] EuclideanSpace ℝ (Fin 1 ⊕ Fin d)
```

**`Lorentz.Vector.equivPi`**, a def, [line 254](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L254).

> The continuous linear equivalence between `Vector d` and the corresponding `Pi` type.

```lean
def equivPi (d : ℕ) :
    Vector d ≃L[ℝ] Π (_ : Fin 1 ⊕ Fin d), ℝ
```

**`Lorentz.Vector.equivPi_apply`**, a lemma, [line 259](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L259).

```lean
lemma equivPi_apply {d : ℕ} (v : Vector d) (i : Fin 1 ⊕ Fin d) :
    equivPi d v i = v i
```

**`Lorentz.Vector.continuous_of_apply`**, a lemma, [line 263](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L263).

```lean
lemma continuous_of_apply {d : ℕ} {α : Type*} [TopologicalSpace α]
    (f : α → Vector d)
    (h : ∀ i : Fin 1 ⊕ Fin d, Continuous (fun x => f x i)) :
    Continuous f
```

**`Lorentz.Vector.differentiable_apply`**, a lemma, [line 273](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L273).

```lean
lemma differentiable_apply {d : ℕ} {α : Type*} [NormedAddCommGroup α] [NormedSpace ℝ α]
    (f : α → Vector d) :
    (∀ i : Fin 1 ⊕ Fin d, Differentiable ℝ (fun x => f x i)) ↔ Differentiable ℝ f
```

**`Lorentz.Vector.contDiff_apply`**, a lemma, [line 286](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L286).

```lean
lemma contDiff_apply {n : WithTop ℕ∞} {d : ℕ} {α : Type*}
    [NormedAddCommGroup α] [NormedSpace ℝ α]
    (f : α → Vector d) :
    (∀ i : Fin 1 ⊕ Fin d, ContDiff ℝ n (fun x => f x i)) ↔ ContDiff ℝ n f
```

**`Lorentz.Vector.fderiv_apply`**, a lemma, [line 302](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L302).

```lean
lemma fderiv_apply {d : ℕ} {α : Type*}
    [NormedAddCommGroup α] [NormedSpace ℝ α]
    (f : α → Vector d) (h : Differentiable ℝ f)
    (x : α) (dt : α) (ν : Fin 1 ⊕ Fin d) :
    fderiv ℝ f x dt ν = fderiv ℝ (fun y => f y ν) x dt
```

**`Lorentz.Vector.fderiv_coord`**, a lemma, [line 313](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L313).

```lean
lemma fderiv_coord {d : ℕ} (μ : Fin 1 ⊕ Fin d) (x : Vector d) :
    fderiv ℝ (fun v : Vector d => v μ) x = coordCLM μ
```

## B. The basis

**`Lorentz.Vector.basis`**, a def, [line 325](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L325).

> The basis on `Vector d` indexed by `Fin 1 ⊕ Fin d`.

```lean
def basis {d : ℕ} : Basis (Fin 1 ⊕ Fin d) ℝ (Vector d)
```

**`Lorentz.Vector.basis_apply`**, a lemma, [line 329](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L329).

```lean
lemma basis_apply {d : ℕ} (μ ν : Fin 1 ⊕ Fin d) :
    basis μ ν = if μ = ν then 1 else 0
```

**`Lorentz.Vector.basis_repr_apply`**, a lemma, [line 333](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L333).

```lean
lemma basis_repr_apply {d : ℕ} (p : Vector d) (μ : Fin 1 ⊕ Fin d) :
    basis.repr p μ = p μ
```

**`Lorentz.Vector.map_apply_eq_basis_mulVec`**, a lemma, [line 337](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L337).

```lean
lemma map_apply_eq_basis_mulVec {d : ℕ} (f : Vector d →ₗ[ℝ] Vector d) (p : Vector d) :
    (f p) = (LinearMap.toMatrix basis basis) f *ᵥ p
```

**`Lorentz.Vector.sum_basis_eq_zero_iff`**, a lemma, [line 341](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L341).

```lean
lemma sum_basis_eq_zero_iff {d : ℕ} (f : Fin 1 ⊕ Fin d → ℝ) :
    (∑ μ, f μ • basis μ) = 0 ↔ ∀ μ, f μ = 0
```

**`Lorentz.Vector.sum_inl_inr_basis_eq_zero_iff`**, a lemma, [line 351](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L351).

```lean
lemma sum_inl_inr_basis_eq_zero_iff {d : ℕ} (f₀ : ℝ) (f : Fin d → ℝ) :
    f₀ • basis (Sum.inl 0) + (∑ i, f i • basis (Sum.inr i)) = 0 ↔
    f₀ = 0 ∧ ∀ i, f i = 0
```

## C. The spatial part

**`Lorentz.Vector.spatialPart`**, an abbrev, [line 371](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L371).

> Extract spatial components from a Lorentz vector,
> returning them as a vector in Euclidean space.

```lean
abbrev spatialPart {d : ℕ} (v : Vector d) : EuclideanSpace ℝ (Fin d)
```

**`Lorentz.Vector.spatialPart_apply_eq_toCoord`**, a lemma, [line 374](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L374).

```lean
lemma spatialPart_apply_eq_toCoord {d : ℕ} (v : Vector d) (i : Fin d) :
    spatialPart v i = v (Sum.inr i)
```

**`Lorentz.Vector.spatialPart_basis_sum_inr`**, a lemma, [line 377](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L377).

```lean
lemma spatialPart_basis_sum_inr {d : ℕ} (i : Fin d) (j : Fin d) :
    spatialPart (basis (Sum.inr i)) j =
      (Finsupp.single (Sum.inr i : Fin 1 ⊕ Fin d) 1) (Sum.inr j)
```

**`Lorentz.Vector.spatialPart_basis_sum_inl`**, a lemma, [line 384](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L384).

```lean
lemma spatialPart_basis_sum_inl {d : ℕ} (i : Fin d) :
    spatialPart (basis (Sum.inl 0)) i = 0
```

**`Lorentz.Vector.spatialCLM`**, a def, [line 388](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L388).

> The spatial part of a Lorentz vector as a continuous linear map.

```lean
def spatialCLM (d : ℕ) : Vector d →L[ℝ] EuclideanSpace ℝ (Fin d)
```

**`Lorentz.Vector.spatialCLM_apply_eq_spatialPart`**, a lemma, [line 394](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L394).

```lean
lemma spatialCLM_apply_eq_spatialPart {d : ℕ} (v : Vector d) (i : Fin d) :
    spatialCLM d v i = spatialPart v i
```

**`Lorentz.Vector.spatialCLM_basis_sum_inl`**, a lemma, [line 398](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L398).

```lean
lemma spatialCLM_basis_sum_inl {d : ℕ} :
    spatialCLM d (basis (Sum.inl 0)) = 0
```

**`Lorentz.Vector.spatialCLM_basis_sum_inr`**, a lemma, [line 404](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L404).

```lean
lemma spatialCLM_basis_sum_inr {d : ℕ} (i : Fin d) :
    spatialCLM d (basis (Sum.inr i)) = EuclideanSpace.basisFun (Fin d) ℝ i
```

## D. The temporal component

**`Lorentz.Vector.timeComponent`**, an abbrev, [line 419](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L419).

> Extract time component from a Lorentz vector

```lean
abbrev timeComponent {d : ℕ} (v : Vector d) : ℝ
```

**`Lorentz.Vector.timeComponent_basis_sum_inr`**, a lemma, [line 422](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L422).

```lean
lemma timeComponent_basis_sum_inr {d : ℕ} (i : Fin d) :
    timeComponent (basis (Sum.inr i)) = 0
```

**`Lorentz.Vector.timeComponent_basis_sum_inl`**, a lemma, [line 425](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L425).

```lean
lemma timeComponent_basis_sum_inl {d : ℕ} :
    timeComponent (d := d) (basis (Sum.inl 0)) = 1
```

**`Lorentz.Vector.temporalCLM`**, a def, [line 429](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L429).

> The temporal part of a Lorentz vector as a continuous linear map.

```lean
def temporalCLM (d : ℕ) : Vector d →L[ℝ] ℝ
```

**`Lorentz.Vector.temporalCLM_apply_eq_timeComponent`**, a lemma, [line 435](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L435).

```lean
lemma temporalCLM_apply_eq_timeComponent {d : ℕ} (v : Vector d) :
    temporalCLM d v = timeComponent v
```

**`Lorentz.Vector.temporalCLM_basis_sum_inr`**, a lemma, [line 439](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L439).

```lean
lemma temporalCLM_basis_sum_inr {d : ℕ} (i : Fin d) :
    temporalCLM d (basis (Sum.inr i)) = 0
```

**`Lorentz.Vector.temporalCLM_basis_sum_inl`**, a lemma, [line 444](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L444).

```lean
lemma temporalCLM_basis_sum_inl {d : ℕ} :
    temporalCLM d (basis (Sum.inl 0)) = 1
```

**`Lorentz.Vector.ofTemporalComponent`**, a def, [line 450](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L450).

> The continuous linear map corresponding to the creation of a
> Lorentz Vector with only a non-zero temporal component.

```lean
def ofTemporalComponent {d : ℕ} : ℝ →L[ℝ] Vector d
```

**`Lorentz.Vector.ofSpatialComponent`**, a def, [line 457](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L457).

> The continuous linear map corresponding to the creation of a
> Lorentz Vector with only non-zero spatial components.

```lean
def ofSpatialComponent {d : ℕ} : EuclideanSpace ℝ (Fin d) →L[ℝ] Vector d
```

## E. Smoothness

**`Lorentz.Vector.asSmoothManifold`**, a def, [line 472](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L472).

> The structure of a smooth manifold on Vector .

```lean
def asSmoothManifold (d : ℕ) : ModelWithCorners ℝ (Vector d) (Vector d)
```

## F. The Euclidean inner product

**`Lorentz.Vector.basis_inner`**, a lemma, [line 481](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L481).

```lean
lemma basis_inner {d : ℕ} (μ : Fin 1 ⊕ Fin d) (p : Lorentz.Vector d) :
    ⟪Lorentz.Vector.basis μ, p⟫_ℝ = p μ
```

**`Lorentz.Vector.inner_basis`**, a lemma, [line 485](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L485).

```lean
lemma inner_basis {d : ℕ} (p : Lorentz.Vector d) (μ : Fin 1 ⊕ Fin d) :
    ⟪p, Lorentz.Vector.basis μ⟫_ℝ = p μ
```

**`Lorentz.Vector.eq_zero_of_timeComponent_of_spatialPart`**, a lemma, [line 490](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L490).

> A vector with zero time component and zero spatial part is zero.

```lean
lemma eq_zero_of_timeComponent_of_spatialPart {d : ℕ} {u : Vector d} (h0 : u.timeComponent = 0)
    (hs : u.spatialPart = 0) : u = 0
```

**`Lorentz.Vector.apply_inr_eq_zero_of_norm_spatialPart`**, a lemma, [line 500](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean#L500).

> The spatial components of a vector whose spatial part has zero norm vanish.

```lean
lemma apply_inr_eq_zero_of_norm_spatialPart {d : ℕ} {u : Vector d} (h : ‖u.spatialPart‖ = 0)
    (i : Fin d) : u (Sum.inr i) = 0
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Relativity/Tensors/RealTensor/Vector/Basic.lean)
