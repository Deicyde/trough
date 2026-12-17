---
declaration: module
origin: cited
lean: WaveVectorSpace, WaveVectorSpace.eq_of_val, WaveVectorSpace.val_eq_iff, WaveVectorSpace.eq_of_apply, WaveVectorSpace.instZero, WaveVectorSpace.zero_val, WaveVectorSpace.add_val, WaveVectorSpace.sub_val
statement: formalized
proof: formalized
---

# Wave Vector Space

The module `Physlib.SpaceAndTime.WaveVectorSpace.Basic`, [Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean): 46 declarations (12 instances with no name), 6 with a docstring.

## i. Overview

> In this module we define the type `WaveVectorSpace d` corresponding to the `d`-dimensional
> space of (angular) wave vectors in `Space d`.
>
> In contrast to `Space d`, `WaveVectorSpace d` has a distinguished zero;
> the purpose of this file is to define this zero, the structure of a `Module`
> on `WaveVectorSpace d`, and the structure of a real `InnerProductSpace` on `WaveVectorSpace d`,
> none of which requires any non-canonical choices.
>
> `WaveVectorSpace d` is implemented as a structure with a field `val : Fin d → ℝ`
> rather than as an `abbrev` of `EuclideanSpace ℝ (Fin d)` or a `def` of a type with value
> `EuclideanSpace ℝ (Fin d)` for the same reasons as for `Space d`;
> see `Physlib.SpaceAndTime.Space.Basic` for a discussion of the (dis)advantages of each.

## ii. Key results

> - `WaveVectorSpace d` : the space of wave vectors in `Space d`
> - `instModuleReal` : `WaveVectorSpace d` is a module over `ℝ`
> - `instCarriesDimension` : wavevectors have units of inverse-length
> - `instInnerProductSpaceReal` : `WaveVectorSpace d` is a real inner product space
> - `equivEuclideanSpace` : the linear isometric equivalence between `WaveVectorSpace d` and `ℝᵈ`

## iv. References

## A. The `WaveVectorSpace` type

**`WaveVectorSpace`**, a structure, [line 70](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L70).

> The type `WaveVectorSpace d` is the real vector space which corresponds to `d`-dimensional
> (angular) wave vectors in `Space d` with a given (but arbitrary) choice of inverse length unit.
>
> The default value of `d` is `3`. Thus `WaveVectorSpace = WaveVectorSpace 3`

```lean
structure WaveVectorSpace (d : ℕ := 3) where
  /-- The underlying map `Fin d → ℝ` associated with a vector in `WaveVectorSpace`. -/
  val : Fin d → ℝ
```

**`WaveVectorSpace.eq_of_val`**, a lemma, [line 78](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L78).

```lean
lemma eq_of_val {k₁ k₂ : WaveVectorSpace d} (h : k₁.val = k₂.val) : k₁ = k₂
```

**`WaveVectorSpace.val_eq_iff`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L83).

```lean
lemma val_eq_iff {k₁ k₂ : WaveVectorSpace d} : k₁.val = k₂.val ↔ k₁ = k₂
```

## B. Instances on `WaveVectorSpace`

### B.1. Coercion to functions

**An instance with no name**, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L94).

```lean
instance : CoeFun (WaveVectorSpace d) (fun _ ↦ Fin d → ℝ)
```

**`WaveVectorSpace.eq_of_apply`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L98).

```lean
lemma eq_of_apply {k₁ k₂ : WaveVectorSpace d} (h : ∀ i, k₁ i = k₂ i) : k₁ = k₂
```

### B.2. Subsingleton for `d = 0`

**An instance with no name**, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L107).

```lean
instance : Subsingleton (WaveVectorSpace 0)
```

### B.3. Zero

**`WaveVectorSpace.instZero`**, an instance, [line 114](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L114).

```lean
instance instZero : Zero (WaveVectorSpace d)
```

**`WaveVectorSpace.zero_val`**, a lemma, [line 118](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L118).

```lean
lemma zero_val : (0 : WaveVectorSpace d).val = 0
```

### B.4. Additive commutative group

**An instance with no name**, [line 128](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L128).

```lean
instance : Add (WaveVectorSpace d)
```

**`WaveVectorSpace.add_val`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L132).

```lean
lemma add_val : (k₁ + k₂).val = k₁.val + k₂.val
```

**An instance with no name**, [line 134](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L134).

```lean
instance : Sub (WaveVectorSpace d)
```

**`WaveVectorSpace.sub_val`**, a lemma, [line 138](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L138).

```lean
lemma sub_val : (k₁ - k₂).val = k₁.val - k₂.val
```

**An instance with no name**, [line 140](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L140).

```lean
instance : Neg (WaveVectorSpace d)
```

**`WaveVectorSpace.neg_val`**, a lemma, [line 144](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L144).

```lean
lemma neg_val : (-k).val = -k.val
```

**An instance with no name**, [line 146](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L146).

```lean
instance : AddCommGroup (WaveVectorSpace d)
```

### B.5. Module over `ℝ`

**An instance with no name**, [line 161](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L161).

```lean
instance : SMul ℝ (WaveVectorSpace d)
```

**`WaveVectorSpace.smul_val`**, a lemma, [line 165](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L165).

```lean
lemma smul_val (c : ℝ) (k : WaveVectorSpace d) : (c • k).val = c • k.val
```

**`WaveVectorSpace.instModuleReal`**, an instance, [line 167](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L167).

```lean
instance instModuleReal : Module ℝ (WaveVectorSpace d)
```

### B.6. CarriesDimension

**`WaveVectorSpace.instCarriesDimension`**, an instance, [line 180](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L180).

> Wavevectors are dimensionful with units of inverse-length.

```lean
instance instCarriesDimension : CarriesDimension (WaveVectorSpace d)
```

### B.7. Inner product space

**An instance with no name**, [line 191](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L191).

```lean
instance : Inner ℝ (WaveVectorSpace d)
```

**`WaveVectorSpace.inner_apply`**, a lemma, [line 194](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L194).

```lean
lemma inner_apply (k₁ k₂ : WaveVectorSpace d) : ⟪k₁, k₂⟫ = ∑ i, k₁ i * k₂ i
```

**An instance with no name**, [line 196](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L196).

```lean
instance : InnerProductSpace.Core ℝ (WaveVectorSpace d)
```

**`WaveVectorSpace.instNormedAddCommGroup`**, an instance, [line 206](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L206).

```lean
noncomputable instance instNormedAddCommGroup : NormedAddCommGroup (WaveVectorSpace d)
```

**`WaveVectorSpace.instNormedSpace`**, an instance, [line 209](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L209).

```lean
noncomputable instance instNormedSpace : NormedSpace ℝ (WaveVectorSpace d)
```

**`WaveVectorSpace.instInnerProductSpaceReal`**, an instance, [line 212](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L212).

```lean
noncomputable instance instInnerProductSpaceReal : InnerProductSpace ℝ (WaveVectorSpace d)
```

**`WaveVectorSpace.norm_eq`**, a lemma, [line 215](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L215).

```lean
lemma norm_eq (k : WaveVectorSpace d) : ‖k‖ = √(∑ i, k i ^ 2)
```

**`WaveVectorSpace.norm_sq_eq`**, a lemma, [line 218](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L218).

```lean
lemma norm_sq_eq (k : WaveVectorSpace d) : ‖k‖ ^ 2 = ∑ i, k i ^ 2
```

### B.8. Measurable space

**An instance with no name**, [line 227](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L227).

```lean
noncomputable instance : MeasurableSpace (WaveVectorSpace d)
```

**An instance with no name**, [line 229](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L229).

```lean
instance : BorelSpace (WaveVectorSpace d)
```

## C. Linear isometric equivalence with `ℝᵈ`

**`WaveVectorSpace.equivEuclideanSpace`**, a def, [line 236](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L236).

> The linear isometric equivalence between `WaveVectorSpace d` and `ℝᵈ`.

```lean
def equivEuclideanSpace : WaveVectorSpace d ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin d)
```

**`WaveVectorSpace.equivEuclideanSpace_apply`**, a lemma, [line 244](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L244).

```lean
lemma equivEuclideanSpace_apply (k : WaveVectorSpace d) (i : Fin d) :
    equivEuclideanSpace k i = k i
```

**`WaveVectorSpace.equivEuclideanSpace_symm_apply`**, a lemma, [line 249](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L249).

```lean
lemma equivEuclideanSpace_symm_apply (v : EuclideanSpace ℝ (Fin d)) (i : Fin d) :
    equivEuclideanSpace.symm v i = v i
```

**`WaveVectorSpace.finrank_waveVectorSpace`**, a lemma, [line 254](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L254).

```lean
lemma finrank_waveVectorSpace : Module.finrank ℝ (WaveVectorSpace d) = d
```

### C.1. Standard basis

**`WaveVectorSpace.basis`**, a def, [line 266](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L266).

> The standard basis of `WaveVectorSpace d`.

```lean
def basis : OrthonormalBasis (Fin d) ℝ (WaveVectorSpace d)
```

**`WaveVectorSpace.basis_repr_apply`**, a lemma, [line 270](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L270).

```lean
lemma basis_repr_apply : basis.repr k i = k i
```

**`WaveVectorSpace.basis_repr_symm_apply`**, a lemma, [line 273](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L273).

```lean
lemma basis_repr_symm_apply : basis.repr.symm v i = v i
```

**`WaveVectorSpace.basis_apply`**, a lemma, [line 276](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L276).

```lean
lemma basis_apply : basis i j = δ[i,j]
```

**`WaveVectorSpace.inner_basis`**, a lemma, [line 279](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L279).

```lean
lemma inner_basis : inner ℝ k (basis i) = k i
```

**`WaveVectorSpace.basis_inner`**, a lemma, [line 283](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L283).

```lean
lemma basis_inner : inner ℝ (basis i) k = k i
```

**An instance with no name**, [line 286](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L286).

```lean
instance : FiniteDimensional ℝ (WaveVectorSpace d)
```

### C.2. Coordinate functions

**`WaveVectorSpace.coord`**, a def, [line 301](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L301).

> The standard coordinate functions of `WaveVectorSpace` based on `Fin d`.

```lean
def coord : ℝ
```

**`WaveVectorSpace.coord_apply`**, a lemma, [line 303](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L303).

```lean
lemma coord_apply : k.coord i = k i
```

**`WaveVectorSpace.coordCLM`**, a def, [line 307](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L307).

> The standard coordinate functions of `WaveVectorSpace` based on `Fin d`,
> as a continuous linear map.

```lean
def coordCLM : WaveVectorSpace d →L[ℝ] ℝ
```

**`WaveVectorSpace.coordCLM_apply`**, a lemma, [line 315](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L315).

```lean
lemma coordCLM_apply : coordCLM i k = k.coord i
```

**`WaveVectorSpace.coord_contDiff`**, a lemma, [line 318](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L318).

```lean
lemma coord_contDiff : ContDiff ℝ n (coord i)
```

**`WaveVectorSpace.val_contDiff`**, a lemma, [line 321](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean#L321).

```lean
lemma val_contDiff : ContDiff ℝ n (val · i)
```

## Depends on

- [Kronecker delta](../../mathematics/kroneckerdelta/basic.md)
- [Dimensions and unit](../../units/basic.md)

## Sources

- [Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/WaveVectorSpace/Basic.lean)
