---
declaration: module
origin: cited
lean: LinearPMap.IsEssentiallySelfAdjoint.defectNumber_add_eq_zero, LinearPMap.IsEssentiallySelfAdjoint.add_of_relBound
statement: formalized
proof: formalized
---

# The Kato–Rellich theorem

The module `Physlib.QuantumMechanics.Operators.SpectralTheory.KatoRellich`, [Physlib/QuantumMechanics/Operators/SpectralTheory/KatoRellich.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/KatoRellich.lean): 2 declarations, 2 with a docstring.

## i. Overview

> A symmetric perturbation `B` of an essentially self-adjoint operator `A` keeps essential
> self-adjointness when it is small relative to `A`: if `D(A) ⊆ D(B)` and
> `‖B x‖ ≤ a ‖A x‖ + b ‖x‖` with `a < 1`, then `A + B` is essentially self-adjoint on `D(A)`.
> This is the standard tool for showing that Schrödinger operators `-Δ + V` are essentially
> self-adjoint.
>
> The proof works with defect numbers. For `μ > 0` large enough the relative bound becomes
> `‖B x‖ ≤ c ‖(A - μ i) x‖` with `c < 1`. Since the range of `A - μ i` is dense, a vector orthogonal
> to the range of `A + B - μ i` satisfies `‖y‖² ≤ c ‖y‖²` and vanishes. The defect numbers of
> `A + B` at `±μ i` are therefore zero, and by constancy on the half-planes also at `±i`.

## ii. Key results

> - `LinearPMap.IsEssentiallySelfAdjoint.defectNumber_add_eq_zero` : a relative bound
>   `‖B x‖ ≤ c ‖(A - z) x‖` with `c < 1` forces the defect number of `A + B` at a non-real `z` to
>   vanish.
> - `LinearPMap.IsEssentiallySelfAdjoint.add_of_relBound` : the Kato–Rellich theorem.

## iv. References

> - M. Reed, B. Simon, *Methods of Modern Mathematical Physics II*, Theorem X.12.
> - K. Schmüdgen, *Unbounded Self-Adjoint Operators on Hilbert Space*, Theorem 8.5.

## A. Defect numbers of relatively bounded perturbations

**`LinearPMap.IsEssentiallySelfAdjoint.defectNumber_add_eq_zero`**, a lemma, [line 64](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/KatoRellich.lean#L64).

> Key step of the Kato–Rellich theorem: a relative bound `‖B x‖ ≤ c ‖(A - z) x‖` with
> `c < 1` forces the defect number of `A + B` at a non-real `z` to vanish.

```lean
lemma IsEssentiallySelfAdjoint.defectNumber_add_eq_zero (hA : A.IsEssentiallySelfAdjoint)
    (hdom : A.domain ≤ B.domain) {z : ℂ} (hz : z.im ≠ 0) {c : ℝ} (hc : c < 1)
    (hbound : ∀ (x : H) (hx : x ∈ A.domain), ‖B ⟨x, hdom hx⟩‖ ≤ c * ‖A ⟨x, hx⟩ - z • x‖) :
    (A + B).defectNumber z = 0
```

## B. The Kato–Rellich theorem

**`LinearPMap.IsEssentiallySelfAdjoint.add_of_relBound`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/KatoRellich.lean#L102).

> **Kato–Rellich theorem** (essentially self-adjoint version). Let `A` be essentially
> self-adjoint and `B` symmetric with `D(A) ⊆ D(B)` and `‖B x‖ ≤ a ‖A x‖ + b ‖x‖` for some `a < 1`.
> Then `A + B` is essentially self-adjoint on `D(A)`.

```lean
lemma IsEssentiallySelfAdjoint.add_of_relBound (hA : A.IsEssentiallySelfAdjoint)
    (hB : B.IsSymmetric) (hdom : A.domain ≤ B.domain) {a b : ℝ} (ha : a < 1)
    (hbound : ∀ (x : H) (hx : x ∈ A.domain),
      ‖B ⟨x, hdom hx⟩‖ ≤ a * ‖A ⟨x, hx⟩‖ + b * ‖x‖) :
    (A + B).IsEssentiallySelfAdjoint
```

## Depends on

- [Essentially self-adjoint operators](../../part-01/essentiallyselfadjoint.md)
- [Spectral theory for closed operators](basic.md)

## Proof depends on

- [Spectral theory for essentially self-adjoint operators](essentiallyselfadjoint.md)

## Sources

- [Physlib/QuantumMechanics/Operators/SpectralTheory/KatoRellich.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/Operators/SpectralTheory/KatoRellich.lean)
