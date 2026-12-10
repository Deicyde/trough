---
declaration: module
origin: cited
lean: QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron, QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron.one, QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron.zero, QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron.depolarizing, QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron.abs_le_one, QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron.mul, QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron.convex, QuantumMechanics.Qubit.pauliConj
statement: formalized
proof: formalized
---

# Qubit Pauli channels

The module `Physlib.QuantumMechanics.HilbertSpaces.Qubit.PauliChannel`, [Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean): 36 declarations, 36 with a docstring.

> The Fujiwara–Algoet tetrahedron, qubit Pauli maps on `𝓑(Qubit)`, their complete positivity
> characterization, and the induced `QuantumChannel Qubit Qubit` channels.

## i. Overview

> Bounded linear operators on the single-qubit Hilbert space `Qubit` form the C⋆-algebra `𝓑(Qubit)`,
> which is star-algebra isomorphic to `Matrix (Fin 2) (Fin 2) ℂ` via `FiniteHilbertSpace.toOperator`
> and to `CStarMatrix (Fin 2) (Fin 2) ℂ` via `FiniteHilbertSpace.cstarToOperator`.
>
> The file is organized around four definitions:
>
> 1. `QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron`: the predicate on three real parameters
>    `(lx, ly, lz)` cutting out the closed tetrahedron `0 ≤ 1 + lx + ly + lz`,
>    `0 ≤ 1 + lx - ly - lz`, `0 ≤ 1 - lx + ly - lz`, `0 ≤ 1 - lx - ly + lz`. It contains the
>    identity vertex `(1, 1, 1)`, the depolarizing segment `[-1/3, 1]`, is contained in `[-1, 1]³`,
>    is convex, and is closed under componentwise multiplication.
> 2. `QuantumMechanics.Qubit.pauliConj`: conjugation by a Pauli gate `Qubit.pauli μ` (`μ : Fin 4`)
>    as a unital star-algebra automorphism of `𝓑(Qubit)`, which is completely positive and
>    trace-preserving.
> 3. `QuantumMechanics.Qubit.pauliMap`: the unital, trace-preserving qubit Pauli map on `𝓑(Qubit)`,
>    defined as an affine combination of the four Pauli conjugations scaling `pauli 1`, `pauli 2`,
>    and `pauli 3` by `lx`, `ly`, and `lz`. It is completely positive if and only if
>    `IsFujiwaraAlgoetTetrahedron lx ly lz` (`pauliMap_isCompletelyPositive_iff`): sufficiency
>    follows from complete positivity of the four Pauli conjugations, and necessity follows by
>    evaluating `pauliMap` on the canonical positive Choi input
>    `cstarMatrix_toOperator_single_nonneg`, transporting to `CStarMatrix` along
>    `cstarToOperator.symm`, and conjugating by four Bell witnesses.
> 4. `QuantumMechanics.Qubit.pauliChannel`: the bundled `QuantumChannel Qubit Qubit` built via
>    `Channel.completelyPositiveEquiv.symm`, whose composition multiplies the three Pauli eigenvalues
>    componentwise.

## ii. Key results

> - `QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron` : the Fujiwara–Algoet tetrahedron
>   predicate, with closure under multiplication (`IsFujiwaraAlgoetTetrahedron.mul`) and convex
>   combinations (`IsFujiwaraAlgoetTetrahedron.convex`).
> - `QuantumMechanics.Qubit.pauliConj` : conjugation by a Pauli gate as a unital `ℂ`-star-algebra
>   homomorphism on `𝓑(Qubit)`.
> - `QuantumMechanics.Qubit.pauliMap` : the unital trace-preserving qubit Pauli map on `𝓑(Qubit)`.
> - `QuantumMechanics.Qubit.pauliMap_trace` : every qubit Pauli map preserves `LinearMap.trace`.
> - `QuantumMechanics.Qubit.pauliMap_comp` : composition multiplies Pauli eigenvalues componentwise.
> - `QuantumMechanics.Qubit.pauliMap_isCompletelyPositive_iff` : the Fujiwara–Algoet complete
>   positivity characterization of qubit Pauli maps on `𝓑(Qubit)`.
> - `QuantumMechanics.Qubit.pauliChannel` : the bundled `QuantumChannel Qubit Qubit`, with identity
>   `pauliChannel_id` and composition `pauliChannel_comp`.

## iv. References

> * A. Fujiwara and P. Algoet, One-to-one parametrization of quantum channels, Phys. Rev. A 59,
>   3290–3294 (1999). [ref: fujiwara\_algoet\_1999]
> * M. A. Nielsen and I. L. Chuang, Quantum Computation and Quantum Information, Cambridge
>   University Press (2010). [ref: nielsen\_chuang\_qci]

## A. The Fujiwara–Algoet tetrahedron

**`QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron`**, a def, [line 95](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L95).

> The Fujiwara–Algoet tetrahedron condition on the three real Pauli eigenvalues of a qubit
> Pauli map.

```lean
def IsFujiwaraAlgoetTetrahedron (lx ly lz : ℝ) : Prop
```

**`QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron.one`**, a lemma, [line 102](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L102).

> The identity Pauli parameters `(1, 1, 1)` lie in the Fujiwara–Algoet tetrahedron.

```lean
lemma one : IsFujiwaraAlgoetTetrahedron 1 1 1
```

**`QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron.zero`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L106).

> The completely depolarizing parameters `(0, 0, 0)` lie in the Fujiwara–Algoet tetrahedron.

```lean
lemma zero : IsFujiwaraAlgoetTetrahedron 0 0 0
```

**`QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron.depolarizing`**, a lemma, [line 111](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L111).

> Isotropic depolarizing parameters `(p, p, p)` lie in the Fujiwara–Algoet tetrahedron whenever
> `-1 / 3 ≤ p ≤ 1`.

```lean
lemma depolarizing {p : ℝ} (hlo : -(1 / 3 : ℝ) ≤ p) (hhi : p ≤ 1) :
    IsFujiwaraAlgoetTetrahedron p p p
```

**`QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron.abs_le_one`**, a lemma, [line 117](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L117).

> Every parameter triple in the Fujiwara–Algoet tetrahedron lies in the closed unit cube
> `[-1, 1]³`.

```lean
lemma abs_le_one {lx ly lz : ℝ} (h : IsFujiwaraAlgoetTetrahedron lx ly lz) :
    |lx| ≤ 1 ∧ |ly| ≤ 1 ∧ |lz| ≤ 1
```

**`QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron.mul`**, a lemma, [line 124](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L124).

> The Fujiwara–Algoet tetrahedron is closed under componentwise multiplication.

```lean
lemma mul {lx₁ ly₁ lz₁ lx₂ ly₂ lz₂ : ℝ}
    (h₁ : IsFujiwaraAlgoetTetrahedron lx₁ ly₁ lz₁)
    (h₂ : IsFujiwaraAlgoetTetrahedron lx₂ ly₂ lz₂) :
    IsFujiwaraAlgoetTetrahedron (lx₁ * lx₂) (ly₁ * ly₂) (lz₁ * lz₂)
```

**`QuantumMechanics.Qubit.IsFujiwaraAlgoetTetrahedron.convex`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L137).

> The Fujiwara–Algoet tetrahedron is convex.

```lean
lemma convex {lx₁ ly₁ lz₁ lx₂ ly₂ lz₂ t : ℝ}
    (h₁ : IsFujiwaraAlgoetTetrahedron lx₁ ly₁ lz₁)
    (h₂ : IsFujiwaraAlgoetTetrahedron lx₂ ly₂ lz₂)
    (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    IsFujiwaraAlgoetTetrahedron
      ((1 - t) * lx₁ + t * lx₂)
      ((1 - t) * ly₁ + t * ly₂)
      ((1 - t) * lz₁ + t * lz₂)
```

## B. Pauli conjugations

**`QuantumMechanics.Qubit.pauliConj`**, a def, [line 163](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L163).

> Conjugation by a Pauli gate as a unital star-algebra homomorphism on `𝓑(Qubit)`.

```lean
def pauliConj (μ : Fin 4) : 𝓑(Qubit) →⋆ₐ[ℂ] 𝓑(Qubit)
```

**`QuantumMechanics.Qubit.pauliConj_apply`**, a lemma, [line 180](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L180).

> Action of Pauli conjugation on a bounded operator on `Qubit`.

```lean
lemma pauliConj_apply (μ : Fin 4) (A : 𝓑(Qubit)) :
    pauliConj μ A = pauli μ * A * pauli μ
```

**`QuantumMechanics.Qubit.pauliConj_zero`**, a lemma, [line 185](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L185).

> Conjugation by the identity Pauli gate `pauli 0` is the identity on `𝓑(Qubit)`.

```lean
lemma pauliConj_zero (A : 𝓑(Qubit)) : pauliConj 0 A = A
```

**`QuantumMechanics.Qubit.toOperator_symm_pauliConj_one`**, a lemma, [line 189](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L189).

> Matrix representation of Pauli conjugation by `pauli 1` under `toOperator.symm`.

```lean
lemma toOperator_symm_pauliConj_one (A : 𝓑(Qubit)) :
    toOperator.symm (pauliConj 1 A) =
      !![0, 1; 1, 0] * toOperator.symm A * !![0, 1; 1, 0]
```

**`QuantumMechanics.Qubit.toOperator_symm_pauliConj_two`**, a lemma, [line 196](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L196).

> Matrix representation of Pauli conjugation by `pauli 2` under `toOperator.symm`.

```lean
lemma toOperator_symm_pauliConj_two (A : 𝓑(Qubit)) :
    toOperator.symm (pauliConj 2 A) =
      !![0, -Complex.I; Complex.I, 0] * toOperator.symm A * !![0, -Complex.I; Complex.I, 0]
```

**`QuantumMechanics.Qubit.toOperator_symm_pauliConj_three`**, a lemma, [line 203](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L203).

> Matrix representation of Pauli conjugation by `pauli 3` under `toOperator.symm`.

```lean
lemma toOperator_symm_pauliConj_three (A : 𝓑(Qubit)) :
    toOperator.symm (pauliConj 3 A) =
      !![1, 0; 0, -1] * toOperator.symm A * !![1, 0; 0, -1]
```

**`QuantumMechanics.Qubit.pauliConj_trace`**, a lemma, [line 210](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L210).

> Conjugation by any Pauli gate preserves the operator trace on `Qubit`.

```lean
lemma pauliConj_trace (μ : Fin 4) (A : 𝓑(Qubit)) :
    LinearMap.trace ℂ Qubit (pauliConj μ A).toLinearMap =
      LinearMap.trace ℂ Qubit A.toLinearMap
```

## C. Qubit Pauli maps

### C.1. Matrix entries and algebraic properties

**`QuantumMechanics.Qubit.pauliMap`**, a def, [line 229](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L229).

> The unital, trace-preserving qubit Pauli map on `𝓑(Qubit)` scaling `pauli 1`, `pauli 2`, and
> `pauli 3` by three real eigenvalues.

```lean
def pauliMap (lx ly lz : ℝ) : 𝓑(Qubit) →ₗ[ℂ] 𝓑(Qubit)
```

**`QuantumMechanics.Qubit.pauliMap_apply`**, a lemma, [line 236](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L236).

> Action of a qubit Pauli map as an affine combination of the four Pauli conjugations.

```lean
lemma pauliMap_apply (lx ly lz : ℝ) (A : 𝓑(Qubit)) :
    pauliMap lx ly lz A =
      (((1 + lx + ly + lz) / 4 : ℝ) : ℂ) • pauliConj 0 A +
      (((1 + lx - ly - lz) / 4 : ℝ) : ℂ) • pauliConj 1 A +
      (((1 - lx + ly - lz) / 4 : ℝ) : ℂ) • pauliConj 2 A +
      (((1 - lx - ly + lz) / 4 : ℝ) : ℂ) • pauliConj 3 A
```

**`QuantumMechanics.Qubit.pauliMap_matrix_00`**, a lemma, [line 244](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L244).

> The `(0, 0)` matrix entry of a qubit Pauli map under `toOperator.symm`.

```lean
lemma pauliMap_matrix_00 (lx ly lz : ℝ) (A : 𝓑(Qubit)) :
    toOperator.symm (pauliMap lx ly lz A) 0 0 =
      ((1 + lz : ℝ) : ℂ) / 2 * toOperator.symm A 0 0 +
        ((1 - lz : ℝ) : ℂ) / 2 * toOperator.symm A 1 1
```

**`QuantumMechanics.Qubit.pauliMap_matrix_01`**, a lemma, [line 258](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L258).

> The `(0, 1)` matrix entry of a qubit Pauli map under `toOperator.symm`.

```lean
lemma pauliMap_matrix_01 (lx ly lz : ℝ) (A : 𝓑(Qubit)) :
    toOperator.symm (pauliMap lx ly lz A) 0 1 =
      ((lx + ly : ℝ) : ℂ) / 2 * toOperator.symm A 0 1 +
        ((lx - ly : ℝ) : ℂ) / 2 * toOperator.symm A 1 0
```

**`QuantumMechanics.Qubit.pauliMap_matrix_10`**, a lemma, [line 272](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L272).

> The `(1, 0)` matrix entry of a qubit Pauli map under `toOperator.symm`.

```lean
lemma pauliMap_matrix_10 (lx ly lz : ℝ) (A : 𝓑(Qubit)) :
    toOperator.symm (pauliMap lx ly lz A) 1 0 =
      ((lx - ly : ℝ) : ℂ) / 2 * toOperator.symm A 0 1 +
        ((lx + ly : ℝ) : ℂ) / 2 * toOperator.symm A 1 0
```

**`QuantumMechanics.Qubit.pauliMap_matrix_11`**, a lemma, [line 286](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L286).

> The `(1, 1)` matrix entry of a qubit Pauli map under `toOperator.symm`.

```lean
lemma pauliMap_matrix_11 (lx ly lz : ℝ) (A : 𝓑(Qubit)) :
    toOperator.symm (pauliMap lx ly lz A) 1 1 =
      ((1 - lz : ℝ) : ℂ) / 2 * toOperator.symm A 0 0 +
        ((1 + lz : ℝ) : ℂ) / 2 * toOperator.symm A 1 1
```

**`QuantumMechanics.Qubit.toOperator_symm_pauliMap_single`**, a lemma, [line 300](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L300).

> Matrix entries of a qubit Pauli map applied to a standard matrix unit.

```lean
lemma toOperator_symm_pauliMap_single (lx ly lz : ℝ) (p q a b : Fin 2) :
    toOperator.symm (pauliMap lx ly lz (toOperator (Matrix.single p q 1))) a b =
      match p, q, a, b with
      | 0, 0, 0, 0 => ((1 + lz : ℝ) : ℂ) / 2
      | 0, 0, 1, 1 => ((1 - lz : ℝ) : ℂ) / 2
      | 0, 1, 0, 1 => ((lx + ly : ℝ) : ℂ) / 2
      | 0, 1, 1, 0 => ((lx - ly : ℝ) : ℂ) / 2
      | 1, 0, 0, 1 => ((lx - ly : ℝ) : ℂ) / 2
      | 1, 0, 1, 0 => ((lx + ly : ℝ) : ℂ) / 2
      | 1, 1, 0, 0 => ((1 - lz : ℝ) : ℂ) / 2
      | 1, 1, 1, 1 => ((1 + lz : ℝ) : ℂ) / 2
      | _, _, _, _ => 0
```

**`QuantumMechanics.Qubit.pauliMap_one`**, a lemma, [line 318](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L318).

> Every qubit Pauli map is unital.

```lean
lemma pauliMap_one (lx ly lz : ℝ) : pauliMap lx ly lz 1 = 1
```

**`QuantumMechanics.Qubit.pauliMap_pauli_zero`**, a lemma, [line 326](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L326).

> Every qubit Pauli map fixes `pauli 0`.

```lean
lemma pauliMap_pauli_zero (lx ly lz : ℝ) : pauliMap lx ly lz (pauli 0) = pauli 0
```

**`QuantumMechanics.Qubit.pauliMap_pauli_one`**, a lemma, [line 331](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L331).

> A qubit Pauli map scales `pauli 1` by its first real eigenvalue.

```lean
lemma pauliMap_pauli_one (lx ly lz : ℝ) :
    pauliMap lx ly lz (pauli 1) = (lx : ℂ) • pauli 1
```

**`QuantumMechanics.Qubit.pauliMap_pauli_two`**, a lemma, [line 345](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L345).

> A qubit Pauli map scales `pauli 2` by its second real eigenvalue.

```lean
lemma pauliMap_pauli_two (lx ly lz : ℝ) :
    pauliMap lx ly lz (pauli 2) = (ly : ℂ) • pauli 2
```

**`QuantumMechanics.Qubit.pauliMap_pauli_three`**, a lemma, [line 361](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L361).

> A qubit Pauli map scales `pauli 3` by its third real eigenvalue.

```lean
lemma pauliMap_pauli_three (lx ly lz : ℝ) :
    pauliMap lx ly lz (pauli 3) = (lz : ℂ) • pauli 3
```

**`QuantumMechanics.Qubit.pauliMap_trace`**, a lemma, [line 378](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L378).

> Every qubit Pauli map preserves the operator trace on `Qubit`.

```lean
lemma pauliMap_trace (lx ly lz : ℝ) (A : 𝓑(Qubit)) :
    LinearMap.trace ℂ Qubit (pauliMap lx ly lz A).toLinearMap =
      LinearMap.trace ℂ Qubit A.toLinearMap
```

**`QuantumMechanics.Qubit.pauliMap_id`**, a lemma, [line 395](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L395).

> The qubit Pauli map with eigenvalues `(1, 1, 1)` is the identity map.

```lean
lemma pauliMap_id : pauliMap 1 1 1 = LinearMap.id
```

**`QuantumMechanics.Qubit.pauliMap_comp`**, a lemma, [line 406](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L406).

> Composition of two qubit Pauli maps multiplies their Pauli eigenvalues componentwise.

```lean
lemma pauliMap_comp (lx₁ ly₁ lz₁ lx₂ ly₂ lz₂ : ℝ) :
    (pauliMap lx₁ ly₁ lz₁).comp (pauliMap lx₂ ly₂ lz₂) =
      pauliMap (lx₁ * lx₂) (ly₁ * ly₂) (lz₁ * lz₂)
```

### C.2. Complete positivity

**`QuantumMechanics.Qubit.map_pauliMap_eq_sum`**, a lemma, [line 426](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L426).

> Entrywise application of a qubit Pauli map to a block matrix of qubit operators decomposes as
> a linear combination of the four Pauli conjugations.

```lean
lemma map_pauliMap_eq_sum {k : ℕ} (lx ly lz : ℝ)
    (M : CStarMatrix (Fin k) (Fin k) 𝓑(Qubit)) :
    M.map (pauliMap lx ly lz) =
      (((1 + lx + ly + lz) / 4 : ℝ) : ℂ) • M.map (pauliConj 0) +
      (((1 + lx - ly - lz) / 4 : ℝ) : ℂ) • M.map (pauliConj 1) +
      (((1 - lx + ly - lz) / 4 : ℝ) : ℂ) • M.map (pauliConj 2) +
      (((1 - lx - ly + lz) / 4 : ℝ) : ℂ) • M.map (pauliConj 3)
```

**`QuantumMechanics.Qubit.pauliMap_isFujiwaraAlgoetTetrahedron_of_choi_nonneg`**, a lemma, [line 439](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L439).

> If the Choi matrix of a qubit Pauli map is positive, then its three Pauli eigenvalues lie in
> the Fujiwara–Algoet tetrahedron.

```lean
lemma pauliMap_isFujiwaraAlgoetTetrahedron_of_choi_nonneg (lx ly lz : ℝ)
    (hChoi : 0 ≤ (CStarMatrix.ofMatrix (Matrix.of fun i j : Fin 2 =>
      toOperator (Matrix.single i j (1 : ℂ)))).map (pauliMap lx ly lz)) :
    IsFujiwaraAlgoetTetrahedron lx ly lz
```

**`QuantumMechanics.Qubit.pauliMap_isCompletelyPositive_iff`**, a lemma, [line 477](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L477).

> A qubit Pauli map is completely positive on `𝓑(Qubit)` if and only if its three real Pauli
> eigenvalues satisfy `IsFujiwaraAlgoetTetrahedron`.

```lean
lemma pauliMap_isCompletelyPositive_iff (lx ly lz : ℝ) :
    (∀ (k : ℕ) (M : CStarMatrix (Fin k) (Fin k) 𝓑(Qubit)),
      0 ≤ M → 0 ≤ M.map (pauliMap lx ly lz)) ↔
      IsFujiwaraAlgoetTetrahedron lx ly lz
```

## D. Qubit Pauli quantum channels

**`QuantumMechanics.Qubit.pauliChannel`**, a def, [line 504](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L504).

> The qubit Pauli channel bundled as a `QuantumChannel Qubit Qubit`.

```lean
def pauliChannel (lx ly lz : ℝ) (h : IsFujiwaraAlgoetTetrahedron lx ly lz) :
    QuantumChannel Qubit Qubit
```

**`QuantumMechanics.Qubit.pauliChannel_extend_apply`**, a lemma, [line 515](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L515).

> Extending a qubit Pauli quantum channel back to all bounded operators on `Qubit` recovers its
> Pauli map.

```lean
lemma pauliChannel_extend_apply (lx ly lz : ℝ) (h : IsFujiwaraAlgoetTetrahedron lx ly lz)
    (A : 𝓑(Qubit)) :
    (pauliChannel lx ly lz h).1.extend A = pauliMap lx ly lz A
```

**`QuantumMechanics.Qubit.pauliChannel_id`**, a lemma, [line 527](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L527).

> The qubit Pauli channel with parameters `(1, 1, 1)` is the identity channel on `Qubit`.

```lean
lemma pauliChannel_id :
    (pauliChannel 1 1 1 IsFujiwaraAlgoetTetrahedron.one).1 =
      Channel.id (quantum Qubit)
```

**`QuantumMechanics.Qubit.pauliChannel_comp`**, a lemma, [line 537](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean#L537).

> Composing two qubit Pauli quantum channels multiplies their Pauli parameters componentwise.

```lean
lemma pauliChannel_comp {lx₁ ly₁ lz₁ lx₂ ly₂ lz₂ : ℝ}
    (h₁ : IsFujiwaraAlgoetTetrahedron lx₁ ly₁ lz₁)
    (h₂ : IsFujiwaraAlgoetTetrahedron lx₂ ly₂ lz₂) :
    (pauliChannel lx₁ ly₁ lz₁ h₁).1.comp (pauliChannel lx₂ ly₂ lz₂ h₂).1 =
      (pauliChannel (lx₁ * lx₂) (ly₁ * ly₂) (lz₁ * lz₂) (h₁.mul h₂)).1
```

## Depends on

- [The Hilbert space of a quantum system](basic.md)
- [The Pauli gates](qubit-gates-pauli.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/HilbertSpaces/Qubit/PauliChannel.lean)
