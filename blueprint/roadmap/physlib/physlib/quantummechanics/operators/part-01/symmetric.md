---
declaration: module
origin: cited
lean: LinearPMap.IsSymmetric, LinearPMap.isSymmetric_def, LinearPMap.isSymmetric_iff_inner_map_self_real, LinearPMap.isSymmetric_iff_le_adjoint, LinearPMap.add_adjoint_isSymmetric, LinearPMap.IsSymmetric.isClosable, LinearPMap.IsSymmetric.closure_isClosed, LinearPMap.IsSymmetric.im_inner_map_self_eq_zero
statement: formalized
proof: formalized
---

# Symmetric operators

The module `Physlib.QuantumMechanics.Operators.Symmetric`, [Physlib/QuantumMechanics/Operators/Symmetric.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean): 21 declarations, 11 with a docstring.

## i. Overview

> A symmetric operator `T` on an inner product space is one for which `⟪T x, y⟫ = ⟪x, T y⟫`
> for all `x` and `y` in its domain. When `H` is complete (a Hilbert space) this is a weaker notio
> than `T` being self-adjoint: it amounts to `T ≤ T†` rather than `T = T†`.
>
> This module is dedicated to defining the `IsSymmetric` property and collecting its basic properties.
> For aspects of the spectral theory of symmetric operators
> see `Physlib.QuantumMechanics.Operators.SpectralTheory.Symmetric`.

## ii. Key results

> - `IsSymmetric` : An operator `T` is symmetric if `⟪T x, y⟫ = ⟪x, T y⟫` for all `x` and `y` in its
>   domain.
> - `isSymmetric_iff_inner_map_self_real` : An operator `T` is symmetric *if and only if* `⟪T x, x⟫`
>   is real for all `x` in its domain.
> - `isSymmetric_iff_le_adjoint` : An operator `T` is symmetric *if and only if* `T ≤ T†`.
> - `add_adjoint_isSymmetric` : For *any* densely-defined operator `T`, `T + T†` is symmetric.

## iv. References

## A. Definition of symmetric operator

**`LinearPMap.IsSymmetric`**, a def, [line 57](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L57).

> An operator `T` is symmetric if `⟪T x, y⟫_ℂ = ⟪x, T y⟫_ℂ` for all `x y : T.domain`.

```lean
def IsSymmetric (T : H →ₗ.[ℂ] H) : Prop
```

**`LinearPMap.isSymmetric_def`**, a lemma, [line 59](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L59).

```lean
lemma isSymmetric_def : T.IsSymmetric ↔ T.IsFormalAdjoint T
```

## B. Criteria for symmetric operators

**`LinearPMap.isSymmetric_iff_inner_map_self_real`**, a lemma, [line 66](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L66).

```lean
lemma isSymmetric_iff_inner_map_self_real :
    T.IsSymmetric ↔ ∀ x : T.domain, conj ⟪T x, x⟫_ℂ = ⟪T x, x⟫_ℂ
```

**`LinearPMap.isSymmetric_iff_le_adjoint`**, a lemma, [line 76](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L76).

> A densely-defined operator on a Hilbert space is symmetric *if and only if*
> it has its adjoint as an extension.

```lean
lemma isSymmetric_iff_le_adjoint [CompleteSpace H] (h : T.HasDenseDomain) :
    T.IsSymmetric ↔ T ≤ T†
```

**`LinearPMap.add_adjoint_isSymmetric`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L83).

> For a densely-defined operator `T` on a Hilbert space, `T + T†` is symmetric.

```lean
lemma add_adjoint_isSymmetric [CompleteSpace H] (h : T.HasDenseDomain) : (T + T†).IsSymmetric
```

## C. Properties

**`LinearPMap.IsSymmetric.isClosable`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L102).

> A densely-defined symmetric operator on a Hilbert space is closable.

```lean
lemma isClosable [CompleteSpace H] (h' : T.HasDenseDomain) : T.IsClosable
```

**`LinearPMap.IsSymmetric.closure_isClosed`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L106).

> The closure of a densely-defined symmetric operator is closed.

```lean
lemma closure_isClosed [CompleteSpace H] (h' : T.HasDenseDomain) : T.closure.IsClosed
```

**`LinearPMap.IsSymmetric.im_inner_map_self_eq_zero`**, a lemma, [line 111](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L111).

> The inner product `⟪T x, x⟫` of a symmetric operator is real.

```lean
lemma im_inner_map_self_eq_zero (x : T.domain) : (⟪T x, x⟫_ℂ).im = 0
```

**`LinearPMap.IsSymmetric.isUnbounded_iff_hasDenseDomain`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L116).

> A symmetric operator on a Hilbert space is unbounded (densely defined and closed)
> *if and only if* it is densely defined.

```lean
lemma isUnbounded_iff_hasDenseDomain [CompleteSpace H] : T.IsUnbounded ↔ T.HasDenseDomain
```

**`LinearPMap.IsSymmetric.closure_le_adjoint`**, a lemma, [line 120](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L120).

> The adjoint of a densely-defined symmetric operator is an extension of its closure.

```lean
lemma closure_le_adjoint [CompleteSpace H] (h' : T.HasDenseDomain) : T.closure ≤ T†
```

**`LinearPMap.IsSymmetric.pow`**, a lemma, [line 125](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L125).

```lean
protected lemma pow (n : ℕ) : (T ^ n).IsSymmetric
```

**`LinearPMap.IsSymmetric.neg`**, a lemma, [line 141](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L141).

```lean
protected lemma neg : (-T).IsSymmetric
```

**`LinearPMap.IsSymmetric.add`**, a lemma, [line 144](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L144).

```lean
protected lemma add (h₂ : T₂.IsSymmetric) : (T + T₂).IsSymmetric
```

**`LinearPMap.IsSymmetric.sub`**, a lemma, [line 150](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L150).

```lean
protected lemma sub (h₂ : T₂.IsSymmetric) : (T - T₂).IsSymmetric
```

**`LinearPMap.IsSymmetric.smul`**, a lemma, [line 154](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L154).

```lean
protected lemma smul {c : ℂ} (hc : conj c = c) : (c • T).IsSymmetric
```

**`LinearPMap.IsSymmetric.real_smul`**, a lemma, [line 158](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L158).

```lean
protected lemma real_smul (r : ℝ) : (r • T).IsSymmetric
```

**`LinearPMap.IsSymmetric.sum`**, a lemma, [line 162](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L162).

```lean
protected lemma sum {α : Type*} [Fintype α] {S : α → H →ₗ.[ℂ] H} (h : ∀ a, (S a).IsSymmetric) :
    (sum S).IsSymmetric
```

**`LinearPMap.IsSymmetric.of_le`**, a lemma, [line 167](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L167).

```lean
protected lemma of_le (h_le : T₂ ≤ T) : T₂.IsSymmetric
```

**`LinearPMap.IsSymmetric.closure`**, a lemma, [line 175](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L175).

> The closure of a symmetric densely-defined operator is symmetric: `T††` is a symmetric
> closed extension of `T`, so it extends `T.closure`, whose symmetry then descends.

```lean
lemma closure [CompleteSpace H] (h' : T.HasDenseDomain) : T.closure.IsSymmetric
```

## D. Unbounded operator from symmetric endomorphism

**`LinearPMap.isUnbounded_of_dense_of_isSymmetric`**, a lemma, [line 193](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L193).

> A LinearPMap constructed from a symmetric LinearMap with dense domain
> is an unbounded operator.

```lean
lemma isUnbounded_of_dense_of_isSymmetric [CompleteSpace H] {E : Submodule ℂ H}
    (hE : Dense (E : Set H)) {f : E →ₗ[ℂ] H} (h : ∀ x y : E, ⟪f x, ↑y⟫_ℂ = ⟪↑x, f y⟫_ℂ) :
    (mk E f).IsUnbounded
```

**`LinearPMap.isUnbounded_of_dense_of_isSymmetric'`**, a lemma, [line 200](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean#L200).

> Variant of `isUnbounded_of_dense_of_isSymmetric` for an endomorphism
> satisfying `LinearMap.IsSymmetric`.

```lean
lemma isUnbounded_of_dense_of_isSymmetric' [CompleteSpace H]
    {E : Submodule ℂ H} (hE : Dense (E : Set H)) {f : E →ₗ[ℂ] E} (h : f.IsSymmetric) :
    (mk E (E.subtype ∘ₗ f)).IsUnbounded
```

## Depends on

- [Unbounded operators (Operators/Unbounded)](unbounded.md)

## Sources

- [Physlib/QuantumMechanics/Operators/Symmetric.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/Symmetric.lean)
