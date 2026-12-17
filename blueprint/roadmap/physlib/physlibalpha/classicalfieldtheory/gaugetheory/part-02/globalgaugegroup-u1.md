---
declaration: module
origin: cited
lean: GlobalGaugeGroup.mem_U1_iff, GlobalGaugeGroup.mem_lieAlgebra_U1, GlobalGaugeGroup.exists_eq_I_smul_scalar_of_mem_lieAlgebra_U1
statement: formalized
proof: formalized
---

# The phases and the Lie algebra of U(1)

The module `PhyslibAlpha.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.U1`, [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean): 3 declarations, 3 with a docstring.

> The elements of the global gauge group `U(1)` as phases, and its imaginary generators.

## i. Overview

> An invertible `1 × 1` complex matrix lies in the global gauge group `U(1)` exactly when its
> entry has modulus one.
>
> Its generators are the anti-hermitian `1 × 1` matrices, the imaginary numbers `i θ`, whose
> exponentials `e^{i t θ}` are phases. The hermitian generator of physics is the real charge
> `θ`.

## ii. Key results

> - `GlobalGaugeGroup.mem_U1_iff` : an invertible `1 × 1` matrix lies in `U(1)` exactly when
>   its entry has modulus one.
> - `GlobalGaugeGroup.mem_lieAlgebra_U1` : anti-hermitian `1 × 1` matrices are generators of
>   `U(1)`.
> - `GlobalGaugeGroup.exists_eq_I_smul_scalar_of_mem_lieAlgebra_U1` : generators of `U(1)` are
>   imaginary scalars.

## iv. References

> * None.

## A. Elements as phases

**`GlobalGaugeGroup.mem_U1_iff`**, a lemma, [line 60](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean#L60).

> An invertible `1 × 1` matrix lies in `U(1)` exactly when its entry is a phase, of
> modulus one.

```lean
lemma mem_U1_iff {g : GeneralLinearGroup (Fin 1) ℂ} :
    g ∈ U1.toSubgroup ↔ ‖(g : Matrix (Fin 1) (Fin 1) ℂ) 0 0‖ = 1
```

## B. The Lie algebra of U(1)

**`GlobalGaugeGroup.mem_lieAlgebra_U1`**, a lemma, [line 83](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean#L83).

> An anti-hermitian `1 × 1` matrix is a generator of `U(1)`. Its exponential is unitary,
> with conjugate transpose the exponential of `−X`.

```lean
lemma mem_lieAlgebra_U1 {X : Matrix (Fin 1) (Fin 1) ℂ} (hX : star X = -X) :
    X ∈ U1.lieAlgebra
```

**`GlobalGaugeGroup.exists_eq_I_smul_scalar_of_mem_lieAlgebra_U1`**, a lemma, [line 96](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean#L96).

> A generator of `U(1)` is an imaginary scalar `i a` with `a` real. The entry of `exp (X)` is
> `exp (x)` and has modulus one, so `x` has vanishing real part.

```lean
lemma exists_eq_I_smul_scalar_of_mem_lieAlgebra_U1 {X : Matrix (Fin 1) (Fin 1) ℂ}
    (hX : X ∈ U1.lieAlgebra) : ∃ a : ℝ, X = Complex.I • scalar (Fin 1) (a : ℂ)
```

## Depends on

- [The global gauge group U(1)](../../../../physlib/classicalfieldtheory/gaugetheory/globalgaugegroup-u1.md)
- [The Lie algebra of a global gauge group](../part-03/globalgaugegroup-liealgebra-basic.md)

## Proof depends on

- [Lie's Trace Formula](../../../../physlib/mathematics/formathlib/part-02/datastructures-matrix-lietrace.md)
- [Scalar matrices](../../../mathematics/part-02/formathlib/datastructures-matrix-scalar.md)

## Sources

- [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/U1.lean)
