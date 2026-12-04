---
declaration: module
origin: cited
lean: LinearPMap.IsSymmetric.realNumericalRange, LinearPMap.IsSymmetric.realNumericalRange_eq, LinearPMap.IsSymmetric.realNumericalRange_neg, LinearPMap.IsSymmetric.im_eq_zero_of_mem_numericalRange, LinearPMap.IsSymmetric.numericalRange_subset, LinearPMap.IsSymmetric.numericalRange_eq, LinearPMap.IsSymmetric.closure_numericalRange_subset, LinearPMap.IsSymmetric.mem_regularityDomain_of_im_ne_zero
statement: formalized
proof: formalized
---

# Spectral theory for symmetric operators

The module `Physlib.QuantumMechanics.Operators.SpectralTheory.Symmetric`, [Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean): 21 declarations, 18 with a docstring.

## i. Overview

> In this module we develop the spectral theory for symmetric operators.
>
> The numerical range of an operator, `Θ T = {⟪x, T x⟫_ℂ | x ∈ T.domain ∧ ‖x‖ = 1}`, is a subset of ℂ.
> For symmetric operators the numerical range consists only of real numbers and it is meaningful
> to discuss its upper/lower bounds. To facilitate this, we define `LinearPMap.realNumericalRange`
> as the projection of `LinearPMap.numericalRange` onto the real axis. For symmetric operators this
> simply reinterprets the numerical range as a subset of ℝ.
>
> A self-adjoint operator generates a one-parameter group of unitary operators (Stone's theorem).
> Operators of quantum mechanics are often first defined on a convenient dense domain, where they
> are only symmetric, and one then asks whether they are essentially self-adjoint, that is, whether
> their closure is self-adjoint. A sufficient criterion is that the eigenvectors of the operator
> lying in its domain span a dense subspace. For example, the eigenfunctions of the Hamiltonian of
> the quantum harmonic oscillator span a dense subspace of `L²(ℝ)` (proved in Physlib assuming
> Plancherel's theorem), so this Hamiltonian, defined on their span, is essentially self-adjoint.

## ii. Key results

> - `realNumericalRange` (`Θᵣₑ`) : The projection of the numerical range onto the real axis.
> - `compl_ofReal_subset_regularityDomain` : The regularity domain of a symmetric operator contains
>     all complex numbers with non-zero imaginary part.
> - `regularityDomain_isConnected_iff` : The regularity domain of a symmetric operator is connected
>     if and only if it contains a real number.
> - `IsSymmetric.norm_sub_smul_I_sq` : `‖(T - μ i) x‖² = ‖T x‖² + μ² ‖x‖²` for a symmetric operator
>     and real `μ`.
> - `IsSymmetric.defectNumber_eq_of_im_pos`, `IsSymmetric.defectNumber_eq_of_im_neg` : The defect
>     number of a densely defined symmetric operator is constant on each open half-plane.
> - `IsSymmetric.isEssentiallySelfAdjoint_of_defectNumber_eq_zero` : The basic criterion for
>     essential self-adjointness: symmetric + densely defined + vanishing defect numbers at `± i`.
> - `IsSymmetric.isEssentiallySelfAdjoint_of_dense_span_eigenvectors` : A symmetric operator whose
>     eigenvectors span a dense subspace is essentially self-adjoint.

## iv. References

> * None.

## A. Numerical range

**`LinearPMap.IsSymmetric.realNumericalRange`**, a def, [line 80](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L80).

> The projection of the numerical range onto the real axis.

```lean
def realNumericalRange (T : H →ₗ.[ℂ] H) : Set ℝ
```

**`LinearPMap.IsSymmetric.realNumericalRange_eq`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L85).

```lean
lemma realNumericalRange_eq (T : H →ₗ.[ℂ] H) : Θᵣₑ T = re '' Θ T
```

**`LinearPMap.IsSymmetric.realNumericalRange_neg`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L88).

```lean
lemma realNumericalRange_neg (T : H →ₗ.[ℂ] H) : Θᵣₑ (-T) = -Θᵣₑ T
```

**`LinearPMap.IsSymmetric.im_eq_zero_of_mem_numericalRange`**, a lemma, [line 96](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L96).

> The numerical range of a symmetric operator is contained in the real axis.

```lean
lemma im_eq_zero_of_mem_numericalRange {z : ℂ} (hz : z ∈ Θ T) : z.im = 0
```

**`LinearPMap.IsSymmetric.numericalRange_subset`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L102).

> The numerical range of a symmetric operator is contained in the real axis.

```lean
lemma numericalRange_subset : Θ T ⊆ range ofReal
```

**`LinearPMap.IsSymmetric.numericalRange_eq`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L106).

> The numerical range of a symmetric operator is equal to its projection onto the real axis.

```lean
lemma numericalRange_eq : Θ T = ofReal '' Θᵣₑ T
```

**`LinearPMap.IsSymmetric.closure_numericalRange_subset`**, a lemma, [line 111](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L111).

```lean
lemma closure_numericalRange_subset : _root_.closure (Θ T) ⊆ range ofReal
```

## B. Regularity domain

**`LinearPMap.IsSymmetric.mem_regularityDomain_of_im_ne_zero`**, a lemma, [line 121](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L121).

> The regularity domain of a symmetric operator contains all complex numbers with non-zero
> imaginary part.

```lean
lemma mem_regularityDomain_of_im_ne_zero {z : ℂ} (hz : z.im ≠ 0) : z ∈ T.regularityDomain
```

**`LinearPMap.IsSymmetric.compl_ofReal_subset_regularityDomain`**, a lemma, [line 129](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L129).

> The regularity domain of a symmetric operator contains all complex numbers with non-zero
> imaginary part.

```lean
lemma compl_ofReal_subset_regularityDomain : (range ofReal)ᶜ ⊆ T.regularityDomain
```

**`LinearPMap.IsSymmetric.Iio_subset_regularityDomain`**, a lemma, [line 133](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L133).

> If `m` is a lower bound on the numerical range then the regularity domain contains `(-∞,m)`.

```lean
lemma Iio_subset_regularityDomain {m : ℝ} (h : m ∈ lowerBounds (Θᵣₑ T)) :
    ofReal '' Iio m ⊆ T.regularityDomain
```

**`LinearPMap.IsSymmetric.Ioi_subset_regularityDomain`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L153).

> If `m` is an upper bound on the numerical range then the regularity domain contains `(m,∞)`.

```lean
lemma Ioi_subset_regularityDomain {m : ℝ} (h : m ∈ upperBounds (Θᵣₑ T)) :
    ofReal '' Ioi m ⊆ T.regularityDomain
```

**`LinearPMap.IsSymmetric.regularityDomain_isConnected_iff`**, a lemma, [line 162](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L162).

> The regularity domain of a symmetric operator is connected iff it contains a real number.

```lean
lemma regularityDomain_isConnected_iff :
    IsConnected T.regularityDomain ↔ (ofReal ⁻¹' T.regularityDomain).Nonempty
```

**`LinearPMap.IsSymmetric.regularityDomain_isConnected_of_bddBelow`**, a lemma, [line 210](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L210).

> The regularity domain of a lower semibounded symmetric operator is connected.

```lean
lemma regularityDomain_isConnected_of_bddBelow (h : BddBelow (Θᵣₑ T)) :
    IsConnected T.regularityDomain
```

**`LinearPMap.IsSymmetric.regularityDomain_isConnected_of_bddAbove`**, a lemma, [line 217](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L217).

> The regularity domain of an upper semibounded symmetric operator is connected.

```lean
lemma regularityDomain_isConnected_of_bddAbove (h : BddAbove (Θᵣₑ T)) :
    IsConnected T.regularityDomain
```

## C. Point spectrum

**`LinearPMap.IsSymmetric.pointSpectrum_real`**, a lemma, [line 228](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L228).

> Eigenvalues of a symmetric unbounded operator are real.

```lean
lemma pointSpectrum_real : σᵖ T ⊆ range ofReal
```

**`LinearPMap.IsSymmetric.mem_range_sub_of_apply_eq_of_im_ne_zero`**, a lemma, [line 243](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L243).

> If `T` is symmetric and `T x = c • x`, then `x` lies in the range of `T - z • 1` for every `z`
> with non-zero imaginary part.

```lean
lemma mem_range_sub_of_apply_eq_of_im_ne_zero {x : T.domain} {c z : ℂ}
    (hx : T x = c • (x : H)) (hz : z.im ≠ 0) : (x : H) ∈ (T - z • 1).toFun.range
```

## D. The norm of `T - μ i`

**`LinearPMap.IsSymmetric.norm_sub_smul_I_sq`**, a lemma, [line 258](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L258).

> For a symmetric operator and real `μ`, `‖(T - μ i) x‖² = ‖T x‖² + μ² ‖x‖²`.

```lean
lemma norm_sub_smul_I_sq (μ : ℝ) (x : T.domain) :
    ‖T x - ((μ : ℂ) * I) • (x : H)‖ ^ 2 = ‖T x‖ ^ 2 + μ ^ 2 * ‖(x : H)‖ ^ 2
```

## E. Defect numbers on the half-planes

**`LinearPMap.IsSymmetric.defectNumber_eq_of_im_pos`**, a lemma, [line 272](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L272).

> The defect number of a densely defined symmetric operator is constant on the upper
> half-plane.

```lean
lemma defectNumber_eq_of_im_pos (hdense : T.HasDenseDomain) {z₁ z₂ : ℂ} (h₁ : 0 < z₁.im)
    (h₂ : 0 < z₂.im) : T.defectNumber z₁ = T.defectNumber z₂
```

**`LinearPMap.IsSymmetric.defectNumber_eq_of_im_neg`**, a lemma, [line 280](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L280).

> The defect number of a densely defined symmetric operator is constant on the lower
> half-plane.

```lean
lemma defectNumber_eq_of_im_neg (hdense : T.HasDenseDomain) {z₁ z₂ : ℂ} (h₁ : z₁.im < 0)
    (h₂ : z₂.im < 0) : T.defectNumber z₁ = T.defectNumber z₂
```

## F. Essential self-adjointness

**`LinearPMap.IsSymmetric.isEssentiallySelfAdjoint_of_defectNumber_eq_zero`**, a lemma, [line 294](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L294).

> The basic criterion for essential self-adjointness: a symmetric, densely-defined operator
> whose defect numbers at `I` and `-I` both vanish is essentially self-adjoint.

```lean
lemma isEssentiallySelfAdjoint_of_defectNumber_eq_zero
    (hdense : T.HasDenseDomain) (hpos : T.defectNumber I = 0) (hneg : T.defectNumber (-I) = 0) :
    T.IsEssentiallySelfAdjoint
```

**`LinearPMap.IsSymmetric.isEssentiallySelfAdjoint_of_dense_span_eigenvectors`**, a lemma, [line 315](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean#L315).

> A symmetric operator `T` is essentially self-adjoint if a family of vectors `v j` of its
> domain, with `T (v j) = c j • v j`, spans a dense subspace. The `v j` need not be orthonormal,
> and some of them may be zero.

```lean
lemma isEssentiallySelfAdjoint_of_dense_span_eigenvectors {ι : Type*} (v : ι → T.domain)
    {c : ι → ℂ} (hv : ∀ j, T (v j) = c j • (v j : H))
    (hspan : Dense (Submodule.span ℂ (Set.range fun j ↦ (v j : H)) : Set H)) :
    T.IsEssentiallySelfAdjoint
```

## Depends on

- [Essentially self-adjoint operators](../../part-01/essentiallyselfadjoint.md)
- [Spectral theory for closed operators](basic.md)

## Sources

- [Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/Symmetric.lean)
