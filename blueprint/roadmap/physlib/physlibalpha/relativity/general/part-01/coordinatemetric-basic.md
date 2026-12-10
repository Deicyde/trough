---
declaration: module
origin: cited
lean: GeneralRelativity.CoordinateMetric, GeneralRelativity.CoordinateMetric.gComp, GeneralRelativity.CoordinateMetric.ginvComp, GeneralRelativity.CoordinateMetric.g_basis_repr_apply, GeneralRelativity.CoordinateMetric.ginv_basis_repr_apply, GeneralRelativity.CoordinateMetric.gMatrix, GeneralRelativity.CoordinateMetric.ginvMatrix, GeneralRelativity.CoordinateMetric.gComp_symm
statement: formalized
proof: formalized
---

# Coordinate metric fields

The module `PhyslibAlpha.Relativity.General.CoordinateMetric.Basic`, [PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean): 36 declarations, 36 with a docstring.

> Spacetime coordinate metric fields `g_{μν}` and inverse metric fields `g^{μν}` on `SpaceTime d`,
> together with symmetry, differentiability, and Kronecker-delta contraction identities.

## i. Overview

> On a coordinate chart in `(1 + d)` spacetime dimensions, the metric tensor field `g_{μν}`
> determines spacetime intervals, raises and lowers indices via its inverse `g^{μν}`, and satisfies
> the mutual inverse contraction `g_{μρ} g^{ρν} = δ_μ^ν` on the regular coordinate patch `domain`
> where the metric is nondegenerate. Here `SpaceTime d` and `realLorentzTensor d` serve as the
> coordinate carrier and tensor index space, while all curved-space contractions and index
> raising/lowering are carried out explicitly with the chart metric `g` and inverse `ginv` rather
> than the flat Minkowski metric `η`. On `domain`, the inverse metric is automatically symmetric,
> agrees with the matrix inverse of the covariant components, and inherits componentwise
> differentiability from `g`.

## ii. Key results

> - `CoordinateMetric` : spacetime metric and inverse metric fields on a coordinate chart with
>   symmetry and mutual inverse contractions.
> - `CoordinateMetric.gComp`, `CoordinateMetric.ginvComp` : standard-basis components `g_{μν}` and
>   `g^{μν}` indexed by `Fin 1 ⊕ Fin d`.
> - `CoordinateMetric.ofInvLeft` : derives the right-inverse contraction from the left-inverse
>   contraction.
> - `CoordinateMetric.const`, `CoordinateMetric.minkowski` : constant metric fields and the
>   `(1 + d)`-dimensional flat Minkowski metric built from `η' d` and `η d`.
> - `CoordinateMetric.ofComponents` : a coordinate metric from component functions `g_{μν}` and
>   `g^{μν}`, with `CoordinateMetric.covTensorOfComp`, `CoordinateMetric.contraTensorOfComp` and
>   their standard-basis evaluation lemmas.
> - `CoordinateMetric.ginv_symm`, `CoordinateMetric.ginvComp_symm` : symmetry of the inverse metric
>   on the regular domain.
> - `CoordinateMetric.ginvComp_differentiableAt` : differentiability of inverse metric components at
>   interior points of the regular domain.
> - `CoordinateMetric.sum_g_mul_ginv`, `CoordinateMetric.sum_ginv_mul_g` : Kronecker-delta
>   contraction identities on the regular domain.
> - `CoordinateMetric.sum_ginvComp_mul_gComp` : the trace of the metric,
>   `∑ μ ν, g^{μν} g_{μν} = 1 + d`.
> - `CoordinateMetric.transpose_ginvMatrix`, `CoordinateMetric.ginvMatrix_mul_gMatrix` : symmetry of
>   the inverse metric matrix and both matrix inverse relations on the regular domain.
> - `CoordinateMetric.contract_ginvComp_gComp` : recovering a vector from its metric-lowered
>   components by raising the index with the inverse metric.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 2, Sec. 2.3. [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 8, Sec. 8.4.
>   [ref: mtw\_1973\_gravitation]
> * B. O'Neill, *Semi-Riemannian Geometry With Applications to Relativity* (1983), Ch. 3,
>   Metric Tensors. [ref: oneill\_1983\_semi\_riemannian]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 2, The Metric Again
>   (https://arxiv.org/pdf/gr-qc/9712019#page=54). [ref: Carroll1997]

## A. Coordinate metric structure

> A coordinate metric carries a covariant metric field `g_{μν}`, a contravariant inverse metric
> field `g^{μν}`, symmetry of `g`, and the regular coordinate patch `domain` on which `g` and `ginv`
> contract to the Kronecker delta.

**`GeneralRelativity.CoordinateMetric`**, a structure, [line 100](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L100).

> A spacetime metric tensor field `g_{μν}` and its inverse `g^{μν}` on a coordinate chart
> `SpaceTime d` that are symmetric and mutual inverses on the regular coordinate patch `domain`.
> Carrying `ginv` explicitly alongside `domain` allows closed-form inverse metrics (such as diagonal
> or constant metrics) to be used directly on open chart domains where the metric is nondegenerate,
> without inverting matrices pointwise.

```lean
structure CoordinateMetric (d : ℕ := 3) where
  /-- Covariant metric tensor field `g_{μν}` on `SpaceTime d`. -/
  g : SpaceTime d → ℝT[d, .down, .down]
  /-- Contravariant inverse metric tensor field `g^{μν}` on `SpaceTime d`. -/
  ginv : SpaceTime d → ℝT[d, .up, .up]
  /-- Coordinate domain where the metric is nondegenerate and invertible. -/
  domain : Set (SpaceTime d)
  /-- Symmetry of the covariant metric tensor: `g_{μν} = g_{νμ}`. -/
  symm : ∀ x, {g x | μ ν = g x | ν μ}ᵀ
  /-- Left inverse contraction `g_{μρ} g^{ρν} = δ_μ^ν` on `domain`. -/
  inv_left : ∀ x ∈ domain,
    permT id (IsReindexing.auto) {g x | μ ρ ⊗ ginv x | ρ ν}ᵀ =
      unitTensor (S := realLorentzTensor d) .up
  /-- Right inverse contraction `g^{μρ} g_{ρν} = δ^μ_ν` on `domain`. -/
  inv_right : ∀ x ∈ domain,
    permT id (IsReindexing.auto) {ginv x | μ ρ ⊗ g x | ρ ν}ᵀ =
      unitTensor (S := realLorentzTensor d) .down
```

### A.1. Metric components and matrix representation

> Evaluating the covariant and inverse metric fields in the standard basis gives coordinate
> components `g_{μν}` and `g^{μν}` and their corresponding `(Fin 1 ⊕ Fin d)`-indexed matrices.

**`GeneralRelativity.CoordinateMetric.gComp`**, a def, [line 130](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L130).

> Standard-basis covariant metric component `g_{μν}` at a spacetime point.

```lean
noncomputable def gComp {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (μ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.CoordinateMetric.ginvComp`**, a def, [line 135](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L135).

> Standard-basis contravariant inverse metric component `g^{μν}` at a spacetime point.

```lean
noncomputable def ginvComp {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (μ ν : Fin 1 ⊕ Fin d) : ℝ
```

**`GeneralRelativity.CoordinateMetric.g_basis_repr_apply`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L140).

> Standard-basis evaluation of the covariant metric matches `gComp`.

```lean
lemma g_basis_repr_apply {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (b : ComponentIdx (S := realLorentzTensor d) ![.down, .down]) :
    (Tensor.basis _).repr (C.g x) b = C.gComp x (b 0) (b 1)
```

**`GeneralRelativity.CoordinateMetric.ginv_basis_repr_apply`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L147).

> Standard-basis evaluation of the inverse metric matches `ginvComp`.

```lean
lemma ginv_basis_repr_apply {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (b : ComponentIdx (S := realLorentzTensor d) ![.up, .up]) :
    (Tensor.basis _).repr (C.ginv x) b = C.ginvComp x (b 0) (b 1)
```

**`GeneralRelativity.CoordinateMetric.gMatrix`**, a def, [line 154](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L154).

> Matrix of covariant metric components `g_{μν}` at a spacetime point.

```lean
noncomputable def gMatrix {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) :
    Matrix (Fin 1 ⊕ Fin d) (Fin 1 ⊕ Fin d) ℝ
```

**`GeneralRelativity.CoordinateMetric.ginvMatrix`**, a def, [line 159](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L159).

> Matrix of contravariant inverse metric components `g^{μν}` at a spacetime point.

```lean
noncomputable def ginvMatrix {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) :
    Matrix (Fin 1 ⊕ Fin d) (Fin 1 ⊕ Fin d) ℝ
```

**`GeneralRelativity.CoordinateMetric.gComp_symm`**, a lemma, [line 164](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L164).

> Symmetry of covariant metric components: `g_{μν} = g_{νμ}`.

```lean
lemma gComp_symm {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d) (μ ν : Fin 1 ⊕ Fin d) :
    C.gComp x μ ν = C.gComp x ν μ
```

**`GeneralRelativity.CoordinateMetric.contr_g_ginv_basis_repr`**, a lemma, [line 174](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L174).

> Componentwise expansion of the left contraction `g_{μρ} g^{ρν}`.

```lean
lemma contr_g_ginv_basis_repr {d : ℕ} (G : ℝT[d, .down, .down]) (Ginv : ℝT[d, .up, .up])
    {h : IsReindexing (Fin.append ![Color.down, Color.down] ![Color.up, Color.up] ∘
      Fin.succSuccAbove 1 2) ![(realLorentzTensor d).τ Color.up, Color.up] id}
    (b : ComponentIdx (S := realLorentzTensor d) ![(realLorentzTensor d).τ Color.up, Color.up]) :
    (Tensor.basis _).repr (permT id h {G | μ ρ ⊗ Ginv | ρ ν}ᵀ) b =
      ∑ ρ : Fin 1 ⊕ Fin d,
        (Tensor.basis _).repr G ![b 0, ρ] * (Tensor.basis _).repr Ginv ![ρ, b 1]
```

**`GeneralRelativity.CoordinateMetric.contr_ginv_g_basis_repr`**, a lemma, [line 189](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L189).

> Componentwise expansion of the right contraction `g^{μρ} g_{ρν}`.

```lean
lemma contr_ginv_g_basis_repr {d : ℕ} (G : ℝT[d, .down, .down]) (Ginv : ℝT[d, .up, .up])
    {h : IsReindexing (Fin.append ![Color.up, Color.up] ![Color.down, Color.down] ∘
      Fin.succSuccAbove 1 2) ![(realLorentzTensor d).τ Color.down, Color.down] id}
    (b : ComponentIdx (S := realLorentzTensor d)
      ![(realLorentzTensor d).τ Color.down, Color.down]) :
    (Tensor.basis _).repr (permT id h {Ginv | μ ρ ⊗ G | ρ ν}ᵀ) b =
      ∑ ρ : Fin 1 ⊕ Fin d,
        (Tensor.basis _).repr Ginv ![b 0, ρ] * (Tensor.basis _).repr G ![ρ, b 1]
```

### A.2. Constant and Minkowski metrics

> A coordinate metric is uniquely determined on its regular domain by symmetry and the single
> left-inverse contraction `g_{μρ} g^{ρν} = δ_μ^ν`; constant metrics and the flat Minkowski metric
> `η` provide globally regular examples on `SpaceTime d`.

**`GeneralRelativity.CoordinateMetric.ofInvLeft`**, a def, [line 217](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L217).

> Construct a coordinate metric from the covariant metric, its inverse, symmetry, and the
> left-inverse contraction `g_{μρ} g^{ρν} = δ_μ^ν` on `domain`, which also determines the
> right-inverse contraction `g^{μρ} g_{ρν} = δ^μ_ν`.

```lean
noncomputable def ofInvLeft {d : ℕ}
    (g : SpaceTime d → ℝT[d, .down, .down])
    (ginv : SpaceTime d → ℝT[d, .up, .up])
    (domain : Set (SpaceTime d))
    (symm : ∀ x, {g x | μ ν = g x | ν μ}ᵀ)
    (inv_left : ∀ x ∈ domain,
      permT id (IsReindexing.auto) {g x | μ ρ ⊗ ginv x | ρ ν}ᵀ =
        unitTensor (S := realLorentzTensor d) .up) : CoordinateMetric d
```

**`GeneralRelativity.CoordinateMetric.const`**, a def, [line 250](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L250).

> Constant symmetric invertible metric field defined everywhere on `SpaceTime d`.

```lean
noncomputable def const {d : ℕ} (G : ℝT[d, .down, .down]) (Ginv : ℝT[d, .up, .up])
    (hsymm : {G | μ ν = G | ν μ}ᵀ)
    (hinv : permT id (IsReindexing.auto) {G | μ ρ ⊗ Ginv | ρ ν}ᵀ =
      unitTensor (S := realLorentzTensor d) .up) : CoordinateMetric d
```

**`GeneralRelativity.CoordinateMetric.minkowski`**, a def, [line 259](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L259).

> The `(1 + d)`-dimensional flat Minkowski spacetime metric field built directly from
> `realLorentzTensor.coMetric d` (`η' d`) and `realLorentzTensor.contrMetric d` (`η d`) on
> `SpaceTime d` with global regular domain `Set.univ`.

```lean
noncomputable def minkowski (d : ℕ := 3) : CoordinateMetric d
```

**`GeneralRelativity.CoordinateMetric.minkowski_ginvComp_eq`**, a lemma, [line 279](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L279).

> The inverse Minkowski metric has the same components at every chart point, `minkowski` being a
> constant field.

```lean
lemma minkowski_ginvComp_eq {d : ℕ} (x y : SpaceTime d) (μ ν : Fin 1 ⊕ Fin d) :
    (minkowski d).ginvComp y μ ν = (minkowski d).ginvComp x μ ν
```

### A.3. Inverse metric symmetry, differentiability, and contractions

> On the regular domain of a coordinate metric, the inverse metric matrix equals the matrix inverse
> of the covariant metric, the inverse metric tensor is symmetric, its components inherit
> differentiability at interior points, and the Kronecker-delta contraction identities hold.

**`GeneralRelativity.CoordinateMetric.sum_g_mul_ginv`**, a lemma, [line 295](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L295).

> Componentwise metric-inverse contraction on the regular domain:
> `∑ ρ, g_{μρ} g^{ρν} = δ_μ^ν`.

```lean
lemma sum_g_mul_ginv {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d} (hx : x ∈ C.domain)
    (μ ν : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, C.gComp x μ ρ * C.ginvComp x ρ ν) = if μ = ν then 1 else 0
```

**`GeneralRelativity.CoordinateMetric.sum_ginv_mul_g`**, a lemma, [line 306](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L306).

> Componentwise inverse-metric contraction on the regular domain:
> `∑ ρ, g^{μρ} g_{ρν} = δ^μ_ν`.

```lean
lemma sum_ginv_mul_g {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d} (hx : x ∈ C.domain)
    (μ ν : Fin 1 ⊕ Fin d) :
    (∑ ρ : Fin 1 ⊕ Fin d, C.ginvComp x μ ρ * C.gComp x ρ ν) = if μ = ν then 1 else 0
```

**`GeneralRelativity.CoordinateMetric.sum_ginvComp_mul_gComp`**, a lemma, [line 317](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L317).

> The inverse-metric contraction of the metric components is the spacetime dimension:
> `∑ μ ν, g^{μν} g_{μν} = 1 + d`, the trace of the metric.

```lean
lemma sum_ginvComp_mul_gComp {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hx : x ∈ C.domain) :
    (∑ μ : Fin 1 ⊕ Fin d, ∑ ν : Fin 1 ⊕ Fin d,
        C.ginvComp x μ ν * C.gComp x μ ν) = (d : ℝ) + 1
```

**`GeneralRelativity.CoordinateMetric.gMatrix_mul_ginvMatrix`**, a lemma, [line 341](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L341).

> Matrix product `gMatrix * ginvMatrix = 1` on the regular domain.

```lean
lemma gMatrix_mul_ginvMatrix {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hx : x ∈ C.domain) : C.gMatrix x * C.ginvMatrix x = 1
```

**`GeneralRelativity.CoordinateMetric.transpose_ginvMatrix`**, a lemma, [line 347](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L347).

> The inverse metric matrix is symmetric on the regular domain.

```lean
lemma transpose_ginvMatrix {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hx : x ∈ C.domain) : Matrix.transpose (C.ginvMatrix x) = C.ginvMatrix x
```

**`GeneralRelativity.CoordinateMetric.ginvMatrix_mul_gMatrix`**, a lemma, [line 364](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L364).

> Multiplying the inverse metric matrix by the metric matrix gives the identity on the regular
> domain.

```lean
lemma ginvMatrix_mul_gMatrix {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hx : x ∈ C.domain) : C.ginvMatrix x * C.gMatrix x = 1
```

**`GeneralRelativity.CoordinateMetric.sum_ginvComp_mul_gComp_eq_mulVec`**, a lemma, [line 371](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L371).

> Lowering the index of `v` with the metric and raising it again with the inverse metric,
> written as a product of matrices and vectors: `∑ l, g^{ρl} (∑ a, g_{la} v^a)`.

```lean
lemma sum_ginvComp_mul_gComp_eq_mulVec {d : ℕ} (C : CoordinateMetric d) (x : SpaceTime d)
    (v : Fin 1 ⊕ Fin d → ℝ) (ρ : Fin 1 ⊕ Fin d) :
    (∑ l, C.ginvComp x ρ l * (∑ a, C.gComp x l a * v a)) =
      Matrix.mulVec (C.ginvMatrix x) (Matrix.mulVec (C.gMatrix x) v) ρ
```

**`GeneralRelativity.CoordinateMetric.contract_ginvComp_gComp`**, a lemma, [line 380](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L380).

> Lowering the components of `v` with the metric and raising them again with the inverse metric
> returns `v`: `∑ l, g^{ρl} (∑ a, g_{la} v^a) = v^ρ`. This is the component form of
> `g^{ρl} g_{la} = δ^ρ_a`.

```lean
lemma contract_ginvComp_gComp {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hx : x ∈ C.domain) (ρ : Fin 1 ⊕ Fin d) (v : Fin 1 ⊕ Fin d → ℝ) :
    (∑ l, C.ginvComp x ρ l * (∑ a, C.gComp x l a * v a)) = v ρ
```

**`GeneralRelativity.CoordinateMetric.ginvMatrix_eq_inv`**, a lemma, [line 387](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L387).

> On the regular domain, the inverse metric matrix equals the matrix inverse of `gMatrix`.

```lean
lemma ginvMatrix_eq_inv {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d} (hx : x ∈ C.domain) :
    C.ginvMatrix x = (C.gMatrix x)⁻¹
```

**`GeneralRelativity.CoordinateMetric.ginvComp_symm`**, a lemma, [line 393](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L393).

> On the regular domain of a symmetric coordinate metric, the inverse metric components are
> symmetric: `g^{μν} = g^{νμ}`.

```lean
lemma ginvComp_symm {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d} (hx : x ∈ C.domain)
    (μ ν : Fin 1 ⊕ Fin d) : C.ginvComp x μ ν = C.ginvComp x ν μ
```

**`GeneralRelativity.CoordinateMetric.ginv_symm`**, a lemma, [line 398](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L398).

> Symmetry of the inverse metric tensor on the regular domain: `g^{μν} = g^{νμ}`.

```lean
lemma ginv_symm {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d} (hx : x ∈ C.domain) :
    {C.ginv x | μ ν = C.ginv x | ν μ}ᵀ
```

**`GeneralRelativity.CoordinateMetric.ginvComp_differentiableAt`**, a lemma, [line 408](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L408).

> For a coordinate metric whose components are differentiable at an interior point of its regular
> domain, the inverse metric components are also differentiable at that point.

```lean
lemma ginvComp_differentiableAt {d : ℕ} (C : CoordinateMetric d) {x : SpaceTime d}
    (hdom : C.domain ∈ nhds x)
    (hgD : ∀ a b, DifferentiableAt ℝ (fun y => C.gComp y a b) x)
    (a b : Fin 1 ⊕ Fin d) :
    DifferentiableAt ℝ (fun y => C.ginvComp y a b) x
```

### A.4. Metrics from component functions

> Physical metrics are usually given by their components in a coordinate chart. The constructors below
> turn component functions into the tensor fields of a `CoordinateMetric`, so a solution such as the
> static spherically symmetric metric is specified by `g_{μν}(x)` and `g^{μν}(x)` alone, and its
> chart, symmetry and inverse data follow from the component identities.

**`GeneralRelativity.CoordinateMetric.covTensorOfComp`**, a def, [line 431](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L431).

> The covariant `(0, 2)` tensor with the standard-basis components `f`.

```lean
noncomputable def covTensorOfComp {d : ℕ} (f : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ) :
    ℝT[d, .down, .down]
```

**`GeneralRelativity.CoordinateMetric.covTensorOfComp_basis_repr`**, a lemma, [line 438](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L438).

> The standard-basis components of `covTensorOfComp f` are `f`.

```lean
lemma covTensorOfComp_basis_repr {d : ℕ} (f : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (b : ComponentIdx (S := realLorentzTensor d) ![Color.down, Color.down]) :
    (Tensor.basis (S := realLorentzTensor d) ![Color.down, Color.down]).repr
        (covTensorOfComp f) b = f (b 0) (b 1)
```

**`GeneralRelativity.CoordinateMetric.contraTensorOfComp`**, a def, [line 446](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L446).

> The contravariant `(2, 0)` tensor with the standard-basis components `f`.

```lean
noncomputable def contraTensorOfComp {d : ℕ} (f : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ) :
    ℝT[d, .up, .up]
```

**`GeneralRelativity.CoordinateMetric.contraTensorOfComp_basis_repr`**, a lemma, [line 453](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L453).

> The standard-basis components of `contraTensorOfComp f` are `f`.

```lean
lemma contraTensorOfComp_basis_repr {d : ℕ} (f : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (b : ComponentIdx (S := realLorentzTensor d) ![Color.up, Color.up]) :
    (Tensor.basis (S := realLorentzTensor d) ![Color.up, Color.up]).repr
        (contraTensorOfComp f) b = f (b 0) (b 1)
```

**`GeneralRelativity.CoordinateMetric.covTensorOfComp_symm`**, a lemma, [line 462](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L462).

> Component-symmetric data give a symmetric covariant tensor: `f_{μν} = f_{νμ}` implies
> `{covTensorOfComp f | μ ν = covTensorOfComp f | ν μ}ᵀ`.

```lean
lemma covTensorOfComp_symm {d : ℕ} (f : Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ)
    (hf : ∀ μ ν, f μ ν = f ν μ) :
    {covTensorOfComp f | μ ν = covTensorOfComp f | ν μ}ᵀ
```

**`GeneralRelativity.CoordinateMetric.ofComponents`**, a def, [line 474](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L474).

> A coordinate metric on a chart `domain` from its component functions: symmetry of the covariant
> components and the Kronecker-delta contraction `∑ ρ, g_{μρ} g^{ρν} = δ_μ^ν` on `domain`, which
> also gives the right-inverse contraction and hence invertibility of the metric there.

```lean
noncomputable def ofComponents {d : ℕ}
    (g ginv : SpaceTime d → Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ) (domain : Set (SpaceTime d))
    (hg : ∀ x μ ν, g x μ ν = g x ν μ)
    (hinv : ∀ x ∈ domain, ∀ μ ν, ∑ ρ : Fin 1 ⊕ Fin d, g x μ ρ * ginv x ρ ν =
      if μ = ν then 1 else 0) :
    CoordinateMetric d
```

**`GeneralRelativity.CoordinateMetric.ofComponents_g`**, a lemma, [line 492](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L492).

> The metric field of `ofComponents` has the prescribed covariant components.

```lean
lemma ofComponents_g {d : ℕ} {g ginv : SpaceTime d → Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ}
    {domain : Set (SpaceTime d)} {hg : ∀ x μ ν, g x μ ν = g x ν μ}
    {hinv : ∀ x ∈ domain, ∀ μ ν, ∑ ρ : Fin 1 ⊕ Fin d, g x μ ρ * ginv x ρ ν =
      if μ = ν then 1 else 0} (x : SpaceTime d) :
    (ofComponents g ginv domain hg hinv).g x = covTensorOfComp (g x)
```

**`GeneralRelativity.CoordinateMetric.ofComponents_ginv`**, a lemma, [line 500](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L500).

> The inverse metric field of `ofComponents` has the prescribed contravariant components.

```lean
lemma ofComponents_ginv {d : ℕ} {g ginv : SpaceTime d → Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ}
    {domain : Set (SpaceTime d)} {hg : ∀ x μ ν, g x μ ν = g x ν μ}
    {hinv : ∀ x ∈ domain, ∀ μ ν, ∑ ρ : Fin 1 ⊕ Fin d, g x μ ρ * ginv x ρ ν =
      if μ = ν then 1 else 0} (x : SpaceTime d) :
    (ofComponents g ginv domain hg hinv).ginv x = contraTensorOfComp (ginv x)
```

**`GeneralRelativity.CoordinateMetric.ofComponents_gComp`**, a lemma, [line 508](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L508).

> The covariant components of `ofComponents` are the prescribed `g_{μν}`.

```lean
lemma ofComponents_gComp {d : ℕ} {g ginv : SpaceTime d → Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ}
    {domain : Set (SpaceTime d)} {hg : ∀ x μ ν, g x μ ν = g x ν μ}
    {hinv : ∀ x ∈ domain, ∀ μ ν, ∑ ρ : Fin 1 ⊕ Fin d, g x μ ρ * ginv x ρ ν =
      if μ = ν then 1 else 0} (x : SpaceTime d) (μ ν : Fin 1 ⊕ Fin d) :
    (ofComponents g ginv domain hg hinv).gComp x μ ν = g x μ ν
```

**`GeneralRelativity.CoordinateMetric.ofComponents_ginvComp`**, a lemma, [line 517](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean#L517).

> The contravariant components of `ofComponents` are the prescribed `g^{μν}`.

```lean
lemma ofComponents_ginvComp {d : ℕ} {g ginv : SpaceTime d → Fin 1 ⊕ Fin d → Fin 1 ⊕ Fin d → ℝ}
    {domain : Set (SpaceTime d)} {hg : ∀ x μ ν, g x μ ν = g x ν μ}
    {hinv : ∀ x ∈ domain, ∀ μ ν, ∑ ρ : Fin 1 ⊕ Fin d, g x μ ρ * ginv x ρ ν =
      if μ = ν then 1 else 0} (x : SpaceTime d) (μ ν : Fin 1 ⊕ Fin d) :
    (ofComponents g ginv domain hg hinv).ginvComp x μ ν = ginv x μ ν
```

## Depends on

- [Spacetime](../../../../physlib/spaceandtime/spacetime/basic.md)

## Proof depends on

- [Unit tensors for real Lorentz tensors](../../../../physlib/relativity/tensors/part-03/realtensor-units-basic.md)
- [Differentiability of matrix determinants, adjugates, and inverses](../../../mathematics/part-02/calculus/matrixderiv.md)
- [Reindexing inverse helpers for tensor permutations](../../tensors/reindexing.md)

## Sources

- [PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Relativity/General/CoordinateMetric/Basic.lean)
