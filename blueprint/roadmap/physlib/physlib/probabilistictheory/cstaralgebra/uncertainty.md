---
declaration: module
origin: cited
lean: ProbabilisticTheory.State.robertson_det, ProbabilisticTheory.State.robertson_schrodinger, ProbabilisticTheory.State.robertson, ProbabilisticTheory.State.covarianceMatrix_add_commutatorMatrix, ProbabilisticTheory.State.posSemidef_covarianceMatrix_add_commutatorMatrix
statement: formalized
proof: formalized
---

# Uncertainty relations (Physlib)

The module `Physlib.ProbabilisticTheory.CStarAlgebra.Uncertainty`, [Physlib/ProbabilisticTheory/CStarAlgebra/Uncertainty.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Uncertainty.lean): 5 declarations, 5 with a docstring, 3 listed as significant.

> Noncommuting observables cannot have arbitrarily small fluctuations in the same state.

## i. Overview

> For a family of observables `aᵢ` in a state `ω` the values `ω ((aᵢ - ω aᵢ) (aⱼ - ω aⱼ))` form a
> positive semidefinite matrix. Its real part is the covariance matrix `Σ`. Its imaginary part is the
> commutator matrix `Ω` with entries `ω ⁅aᵢ, aⱼ⁆ / 2i`. Positivity of `Σ + i Ω` is the uncertainty
> relation of the family and gives `|det Ω| ≤ det Σ`. For two observables it is the
> Robertson–Schrödinger relation `Cov(a, b)² + |ω ⁅a, b⁆|² / 4 ≤ Var a · Var b`. Dropping the
> covariance leaves the Robertson relation `|ω ⁅a, b⁆|² / 4 ≤ Var a · Var b`.

## ii. Key results

> - `ProbabilisticTheory.State.covarianceMatrix_add_commutatorMatrix` : `Σ + i Ω` is the matrix of
>   values of `ω` on products of centered observables.
> - `ProbabilisticTheory.State.posSemidef_covarianceMatrix_add_commutatorMatrix` : the uncertainty
>   relation for a family of observables.
> - `ProbabilisticTheory.State.robertson_det` : `|det Ω| ≤ det Σ`.
> - `ProbabilisticTheory.State.robertson_schrodinger` : the Robertson–Schrödinger relation.
> - `ProbabilisticTheory.State.robertson` : the Robertson relation.

## iv. References

> * H. P. Robertson, The Uncertainty Principle (1929). [ref: robertson1929uncertainty]
> * E. Schrödinger, Zum Heisenbergschen Unschärfeprinzip (1930). [ref: schrodinger1930heisenberg]
> * H. P. Robertson, An Indeterminacy Relation for Several Observables and Its Classical
>   Interpretation (1934). [ref: robertson1934indeterminacy]
> * R. Simon, N. Mukunda, B. Dutta, Quantum-noise matrix for multimode systems: U(n) invariance,
>   squeezing, and normal forms (1994). [ref: simon1994quantum]

## A. An uncertainty relation for a family of observables

**`ProbabilisticTheory.State.covarianceMatrix_add_commutatorMatrix`**, a lemma, [line 67](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Uncertainty.lean#L67).

> `Σ + i Ω` is the matrix of values of `ω` on products of centered observables.

```lean
lemma covarianceMatrix_add_commutatorMatrix (ω : (ofCStarAlgebra 𝒜).State) {ι : Type*}
    (a : ι → selfAdjoint 𝒜) :
    (ω.covarianceMatrix a).map Complex.ofReal +
        Complex.I • (ω.commutatorMatrix a).map Complex.ofReal =
      Matrix.of fun i j ↦ ω.extend ((ω.centered (a i) : 𝒜) * ω.centered (a j))
```

**`ProbabilisticTheory.State.posSemidef_covarianceMatrix_add_commutatorMatrix`**, a lemma, [line 77](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Uncertainty.lean#L77).

> The uncertainty relation for a family of observables: `Σ + i Ω` is positive semidefinite.

```lean
lemma posSemidef_covarianceMatrix_add_commutatorMatrix (ω : (ofCStarAlgebra 𝒜).State)
    {ι : Type*} (a : ι → selfAdjoint 𝒜) :
    ((ω.covarianceMatrix a).map Complex.ofReal +
      Complex.I • (ω.commutatorMatrix a).map Complex.ofReal).PosSemidef
```

**`ProbabilisticTheory.State.robertson_det`**, a theorem, [line 85](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Uncertainty.lean#L85). Listed as a significant result in [Theorems.txt](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/scripts/lint/exemptions/Theorems.txt).

> The Robertson relation for several observables `|det Ω| ≤ det Σ`.

```lean
theorem robertson_det (ω : (ofCStarAlgebra 𝒜).State) {ι : Type*} [Fintype ι] [DecidableEq ι]
    (a : ι → selfAdjoint 𝒜) : |(ω.commutatorMatrix a).det| ≤ (ω.covarianceMatrix a).det
```

## B. Two observables

**`ProbabilisticTheory.State.robertson_schrodinger`**, a theorem, [line 92](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Uncertainty.lean#L92). Listed as a significant result in [Theorems.txt](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/scripts/lint/exemptions/Theorems.txt).

> The Robertson–Schrödinger relation `Cov(a, b)² + |ω ⁅a, b⁆|² / 4 ≤ Var a · Var b`.

```lean
theorem robertson_schrodinger (ω : (ofCStarAlgebra 𝒜).State) (a b : selfAdjoint 𝒜) :
    ω.covariance a b ^ 2 + ω (commutatorObservable a b) ^ 2 / 4 ≤
      ω.variance a * ω.variance b
```

**`ProbabilisticTheory.State.robertson`**, a theorem, [line 104](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Uncertainty.lean#L104). Listed as a significant result in [Theorems.txt](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/scripts/lint/exemptions/Theorems.txt).

> The Robertson relation `|ω ⁅a, b⁆|² / 4 ≤ Var a · Var b`.

```lean
theorem robertson (ω : (ofCStarAlgebra 𝒜).State) (a b : selfAdjoint 𝒜) :
    ω (commutatorObservable a b) ^ 2 / 4 ≤ ω.variance a * ω.variance b
```

## Depends on

- [Commutators of observables](commutator.md)
- [Statistics of states](statistics.md)

## Proof depends on

- [A determinant bound for positive semidefinite matrices](../../mathematics/formathlib/part-01/possemidef.md)

## Sources

- [Physlib/ProbabilisticTheory/CStarAlgebra/Uncertainty.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/ProbabilisticTheory/CStarAlgebra/Uncertainty.lean)
