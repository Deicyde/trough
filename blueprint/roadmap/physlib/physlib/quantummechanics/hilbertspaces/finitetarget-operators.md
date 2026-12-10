---
declaration: module
origin: cited
lean: QuantumMechanics.FiniteHilbertSpace.toOperator, QuantumMechanics.FiniteHilbertSpace.cstarMatrix_toOperator_single_nonneg, QuantumMechanics.FiniteHilbertSpace.cstarToOperator, QuantumMechanics.FiniteHilbertSpace.cstarToOperator_ofMatrix, QuantumMechanics.FiniteHilbertSpace.cstarToOperator_symm_apply
statement: formalized
proof: formalized
---

# Matrices as operators on a finite target Hilbert space

The module `Physlib.QuantumMechanics.HilbertSpaces.FiniteTarget.Operators`, [Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean): 5 declarations, 5 with a docstring.

## i. Overview

> A square matrix indexed by `d` acts on `𝓗[d]` through the standard basis. `toOperator` packages
> this as a star algebra equivalence between `Matrix d d ℂ` and the bounded operators `𝓑(𝓗[d])`, so
> that products, adjoints and unitaries of matrices correspond to those of operators. Identities
> between operators can then be proved by computing with matrices, and general results such as
> `IsSelfAdjoint.map` and `Unitary.map_mem` transfer self-adjointness and unitarity.
>
> `cstarToOperator` lifts this identification to the C⋆-algebra `CStarMatrix d d ℂ` of square
> matrices with the operator norm. We also record that the canonical block matrix of standard
> matrix units `(i, j) ↦ toOperator (Matrix.single i j 1)` is positive in `CStarMatrix d d 𝓑(𝓗[d])`.

## ii. Key results

> - `FiniteHilbertSpace.toOperator` : square matrices as operators on `𝓗[d]`.
> - `FiniteHilbertSpace.cstarToOperator` : C⋆-matrices as operators on `𝓗[d]`.
> - `FiniteHilbertSpace.cstarMatrix_toOperator_single_nonneg` : positivity of the canonical block
>   matrix of standard matrix units on `𝓗[d]`.

## iv. References

> * None.

## A. Matrices as operators

**`QuantumMechanics.FiniteHilbertSpace.toOperator`**, a def, [line 64](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean#L64).

> Square matrices as operators on `𝓗[d]`, via the standard basis. This is a star algebra
> equivalence, so products, adjoints and unitaries correspond.

```lean
noncomputable def toOperator : Matrix d d ℂ ≃⋆ₐ[ℂ] 𝓑(FiniteHilbertSpace d)
```

**`QuantumMechanics.FiniteHilbertSpace.cstarMatrix_toOperator_single_nonneg`**, a lemma, [line 69](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean#L69).

> The block matrix of standard matrix units `(i, j) ↦ toOperator (Matrix.single i j 1)` is a
> positive element of `CStarMatrix d d 𝓑(𝓗[d])`.

```lean
lemma cstarMatrix_toOperator_single_nonneg :
    (0 : CStarMatrix d d 𝓑(FiniteHilbertSpace d)) ≤
      CStarMatrix.ofMatrix (Matrix.of fun i j => toOperator (Matrix.single i j 1))
```

## B. C⋆-matrices as operators

**`QuantumMechanics.FiniteHilbertSpace.cstarToOperator`**, a def, [line 108](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean#L108).

> C⋆-matrices as operators on `𝓗[d]`, via the standard basis. This is a star algebra
> equivalence between `CStarMatrix d d ℂ` and `𝓑(𝓗[d])`.

```lean
noncomputable def cstarToOperator : CStarMatrix d d ℂ ≃⋆ₐ[ℂ] 𝓑(FiniteHilbertSpace d)
```

**`QuantumMechanics.FiniteHilbertSpace.cstarToOperator_ofMatrix`**, a lemma, [line 114](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean#L114).

> Applying `cstarToOperator` to a matrix wrapped with `CStarMatrix.ofMatrix` agrees with
> `toOperator`.

```lean
lemma cstarToOperator_ofMatrix (M : Matrix d d ℂ) :
    cstarToOperator (CStarMatrix.ofMatrix M) = toOperator M
```

**`QuantumMechanics.FiniteHilbertSpace.cstarToOperator_symm_apply`**, a lemma, [line 120](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean#L120).

> The matrix entries of an operator under `cstarToOperator.symm` agree with those under
> `toOperator.symm`.

```lean
lemma cstarToOperator_symm_apply (A : 𝓑(FiniteHilbertSpace d)) (i j : d) :
    cstarToOperator.symm A i j = toOperator.symm A i j
```

## Depends on

- [The Hilbert space of a finite target quantum mechanical system](finitetarget-basic.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/FiniteTarget/Operators.lean)
