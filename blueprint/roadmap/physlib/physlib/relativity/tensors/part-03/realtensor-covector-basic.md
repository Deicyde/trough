---
declaration: module
origin: cited
lean: Lorentz.CoVector, Lorentz.CoVector.eq_of_apply_eq, Lorentz.CoVector.valEquiv, Lorentz.CoVector.valLinearEquiv, Lorentz.CoVector.valLinearEquiv_apply, Lorentz.CoVector.valLinearEquiv_symm_apply, Lorentz.CoVector.equivEuclid, Lorentz.CoVector.norm_eq_equivEuclid
statement: formalized
proof: formalized
---

# Lorentz covectors

The module `Physlib.Relativity.Tensors.RealTensor.CoVector.Basic`, [Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean): 29 declarations (7 instances with no name), 7 with a docstring.

> The real Lorentz covectors `α_μ` in `1 + d` dimensions, as a structure around their components.

## i. Overview

> `Lorentz.CoVector d` is a one-field structure around the components `Fin 1 ⊕ Fin d → ℝ` of a
> covector with a lower index, so that a covector is not a vector (`Lorentz.Vector d`). It is a real
> vector space, a normed space and an inner product space through its components (A). Its standard
> basis is labelled by `Fin 1 ⊕ Fin d` (B).

## ii. Key results

> - `Lorentz.CoVector` : a real Lorentz covector, a structure around its components.
> - `Lorentz.CoVector.basis` : the standard basis.

## iv. References

> There are no known references for the material in this module.

## A. The vector space

**`Lorentz.CoVector`**, a structure, [line 58](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L58).

> Real covariant Lorentz vector.

```lean
structure CoVector (d : ℕ := 3) where
  /-- The components of the covector. -/
  val : Fin 1 ⊕ Fin d → ℝ
```

**An instance with no name**, [line 64](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L64).

```lean
instance {d} : CoeFun (CoVector d) (fun _ => Fin 1 ⊕ Fin d → ℝ)
```

**`Lorentz.CoVector.eq_of_apply_eq`**, a lemma, [line 68](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L68).

```lean
lemma eq_of_apply_eq {d : ℕ} {v w : CoVector d} (h : ∀ i, v i = w i) : v = w
```

**`Lorentz.CoVector.valEquiv`**, a def, [line 72](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L72).

> The equivalence between `CoVector d` and its components `Fin 1 ⊕ Fin d → ℝ`.

```lean
def valEquiv (d : ℕ) : CoVector d ≃ (Fin 1 ⊕ Fin d → ℝ)
```

**An instance with no name**, [line 78](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L78).

```lean
instance {d} : AddCommGroup (CoVector d)
```

**An instance with no name**, [line 80](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L80).

```lean
instance {d} : Module ℝ (CoVector d)
```

**`Lorentz.CoVector.valLinearEquiv`**, a def, [line 83](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L83).

> The linear equivalence between `CoVector d` and its components `Fin 1 ⊕ Fin d → ℝ`.

```lean
def valLinearEquiv (d : ℕ) : CoVector d ≃ₗ[ℝ] (Fin 1 ⊕ Fin d → ℝ)
```

**`Lorentz.CoVector.valLinearEquiv_apply`**, a lemma, [line 87](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L87).

```lean
lemma valLinearEquiv_apply {d : ℕ} (v : CoVector d) : valLinearEquiv d v = v.val
```

**`Lorentz.CoVector.valLinearEquiv_symm_apply`**, a lemma, [line 90](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L90).

```lean
lemma valLinearEquiv_symm_apply {d : ℕ} (f : Fin 1 ⊕ Fin d → ℝ) :
    (valLinearEquiv d).symm f = ⟨f⟩
```

**An instance with no name**, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L93).

```lean
instance {d} : FiniteDimensional ℝ (CoVector d)
```

**`Lorentz.CoVector.equivEuclid`**, a def, [line 97](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L97).

> The equivalence between `CoVector d` and `EuclideanSpace ℝ (Fin 1 ⊕ Fin d)`.

```lean
def equivEuclid (d : ℕ) :
    CoVector d ≃ₗ[ℝ] EuclideanSpace ℝ (Fin 1 ⊕ Fin d)
```

**An instance with no name**, [line 101](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L101).

```lean
instance (d : ℕ) : Norm (CoVector d)
```

**`Lorentz.CoVector.norm_eq_equivEuclid`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L104).

```lean
lemma norm_eq_equivEuclid (d : ℕ) (v : CoVector d) :
    ‖v‖ = ‖equivEuclid d v‖
```

**`Lorentz.CoVector.isNormedAddCommGroup`**, an instance, [line 107](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L107).

```lean
instance isNormedAddCommGroup (d : ℕ) : NormedAddCommGroup (CoVector d)
```

**`Lorentz.CoVector.isNormedSpace`**, an instance, [line 122](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L122).

```lean
instance isNormedSpace (d : ℕ) : NormedSpace ℝ (CoVector d)
```

**An instance with no name**, [line 129](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L129).

```lean
instance (d : ℕ) : Inner ℝ (CoVector d)
```

**`Lorentz.CoVector.inner_eq_equivEuclid`**, a lemma, [line 132](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L132).

```lean
lemma inner_eq_equivEuclid (d : ℕ) (v w : CoVector d) :
    ⟪v, w⟫_ℝ = ⟪equivEuclid d v, equivEuclid d w⟫_ℝ
```

**`Lorentz.CoVector.innerProductSpace`**, an instance, [line 136](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L136).

> The Euclidean inner product structure on `CoVector`.

```lean
instance innerProductSpace (d : ℕ) : InnerProductSpace ℝ (CoVector d)
```

**An instance with no name**, [line 151](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L151).

> The instance of a `ChartedSpace` on `CoVector d`.

```lean
instance : ChartedSpace (CoVector d) (CoVector d)
```

**`Lorentz.CoVector.apply_smul`**, a lemma, [line 154](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L154).

```lean
lemma apply_smul {d : ℕ} (c : ℝ) (v : CoVector d) (i : Fin 1 ⊕ Fin d) :
    (c • v) i = c * v i
```

**`Lorentz.CoVector.apply_add`**, a lemma, [line 158](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L158).

```lean
lemma apply_add {d : ℕ} (v w : CoVector d) (i : Fin 1 ⊕ Fin d) :
    (v + w) i = v i + w i
```

**`Lorentz.CoVector.apply_sub`**, a lemma, [line 162](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L162).

```lean
lemma apply_sub {d : ℕ} (v w : CoVector d) (i : Fin 1 ⊕ Fin d) :
    (v - w) i = v i - w i
```

**`Lorentz.CoVector.apply_sum`**, a lemma, [line 166](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L166).

```lean
lemma apply_sum {d : ℕ} {ι : Type} [Fintype ι] (f : ι → CoVector d) (i : Fin 1 ⊕ Fin d) :
    (∑ j, f j) i = ∑ j, f j i
```

**`Lorentz.CoVector.neg_apply`**, a lemma, [line 173](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L173).

```lean
lemma neg_apply {d : ℕ} (v : CoVector d) (i : Fin 1 ⊕ Fin d) :
    (-v) i = - v i
```

**`Lorentz.CoVector.zero_apply`**, a lemma, [line 177](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L177).

```lean
lemma zero_apply {d : ℕ} (i : Fin 1 ⊕ Fin d) :
    (0 : CoVector d) i = 0
```

## B. The basis

**`Lorentz.CoVector.basis`**, a def, [line 187](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L187).

> The basis on `CoVector d` indexed by `Fin 1 ⊕ Fin d`.

```lean
def basis {d : ℕ} : Basis (Fin 1 ⊕ Fin d) ℝ (CoVector d)
```

**`Lorentz.CoVector.basis_apply`**, a lemma, [line 191](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L191).

```lean
lemma basis_apply {d : ℕ} (μ ν : Fin 1 ⊕ Fin d) :
    basis μ ν = if μ = ν then 1 else 0
```

**`Lorentz.CoVector.basis_repr_apply`**, a lemma, [line 195](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L195).

```lean
lemma basis_repr_apply {d : ℕ} (p : CoVector d) (μ : Fin 1 ⊕ Fin d) :
    basis.repr p μ = p μ
```

**`Lorentz.CoVector.map_apply_eq_basis_mulVec`**, a lemma, [line 199](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean#L199).

```lean
lemma map_apply_eq_basis_mulVec {d : ℕ} (f : CoVector d →ₗ[ℝ] CoVector d) (p : CoVector d) :
    (f p) = (LinearMap.toMatrix basis basis) f *ᵥ p
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/RealTensor/CoVector/Basic.lean)
