---
catalog: module
lean: CPoly.mem_vars_iff_degreeOf_pos, CPoly.degrees_equiv, CPoly.vars_equiv, CPoly.degreeOf_zero, CPoly.degrees_zero, CPoly.vars_zero, CPoly.degrees_one, CPoly.vars_add_subset, CPoly.degreeOf_C, CPoly.degreeOf_X, CPoly.degreeOf_add_le, CPoly.degreeOf_mul_le, CPoly.degreeOf_pow_le
statement: formalized
proof: formalized
---

# Lemmas for `CMvPolynomial.vars` and `CMvPolynomial.degrees`

`CompPoly.Multivariate.VarsDegrees`, in [CompPoly/Multivariate/VarsDegrees.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean), by Fawad Haider.

> Correctness lemmas relating `vars`, `degrees`, and `degreeOf` to Mathlib's `MvPolynomial`.
>
> The bounds on `degreeOf` of constants, variables, sums, products and powers
> (`degreeOf_C`, `degreeOf_X`, `degreeOf_add_le`, `degreeOf_mul_le`, `degreeOf_pow_le`) have the
> statements of the Mathlib lemmas of the same names. They are proved on the sparse representation
> rather than transferred from Mathlib, so each assumes only the coefficient operations its
> statement uses. All five assume `Zero R`, `BEq R` and `LawfulBEq R`, which the representation and
> its constructors need. In addition, `degreeOf_X` assumes `One R` and `NeZero (1 : R)`,
> `degreeOf_add_le` assumes `Add R`, `degreeOf_mul_le` assumes `Add R` and `Mul R`, and
> `degreeOf_pow_le` assumes `Add R`, `Mul R` and `NatCast R`. The proofs use
> three facts about the representation. Normalization (`Lawful.fromUnlawful`) only removes
> monomials, a sum has no monomial outside the two summands, and every monomial of a product is a
> sum of a monomial of each factor.
>
> …

`CPoly.mem_vars_iff_degreeOf_pos` (lemma, [line 41](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L41))

> `i ∈ p.vars` iff `0 < p.degreeOf i`.

```lean
lemma mem_vars_iff_degreeOf_pos [Zero R]
    (i : Fin n) (p : CMvPolynomial n R) :
    i ∈ p.vars ↔ 0 < p.degreeOf i
```

`CPoly.degrees_equiv` (lemma, [line 47](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L47))

> `degrees` agrees with `MvPolynomial.degrees` via `fromCMvPolynomial`.

```lean
lemma degrees_equiv [CommSemiring R] [BEq R] [LawfulBEq R]
    (p : CMvPolynomial n R) :
    p.degrees = (fromCMvPolynomial p).degrees
```

`CPoly.vars_equiv` (lemma, [line 56](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L56))

> `vars` agrees with `MvPolynomial.vars` via `fromCMvPolynomial`.

```lean
lemma vars_equiv [CommSemiring R] [BEq R] [LawfulBEq R]
    (p : CMvPolynomial n R) :
    p.vars = (fromCMvPolynomial p).vars
```

`CPoly.degreeOf_zero` (lemma, [line 69](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L69))

> `(0 : CMvPolynomial n R).degreeOf i = 0`.

```lean
lemma degreeOf_zero [Zero R] [BEq R] [LawfulBEq R]
    (i : Fin n) :
    (0 : CMvPolynomial n R).degreeOf i = 0
```

`CPoly.degrees_zero` (lemma, [line 80](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L80))

> `(0 : CMvPolynomial n R).degrees = 0`.

```lean
lemma degrees_zero [Zero R] [BEq R] [LawfulBEq R] :
    (0 : CMvPolynomial n R).degrees = 0
```

`CPoly.vars_zero` (lemma, [line 86](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L86))

> `(0 : CMvPolynomial n R).vars = ∅`.

```lean
lemma vars_zero [Zero R] [BEq R] [LawfulBEq R] :
    (0 : CMvPolynomial n R).vars = ∅
```

`CPoly.degrees_one` (lemma, [line 92](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L92))

> `(1 : CMvPolynomial n R).degrees = 0`.

```lean
lemma degrees_one [CommSemiring R] [BEq R] [LawfulBEq R] :
    (1 : CMvPolynomial n R).degrees = 0
```

`CPoly.vars_add_subset` (lemma, [line 97](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L97))

> `(p + q).vars ⊆ p.vars ∪ q.vars`.

```lean
lemma vars_add_subset [CommSemiring R] [BEq R] [LawfulBEq R]
    (p q : CMvPolynomial n R) :
    (p + q).vars ⊆ p.vars ∪ q.vars
```

> ## Per-variable degree of constants, variables, sums, products and powers

> ### Monomials of the sparse representation

> ### Degree bounds

`CPoly.degreeOf_C` (lemma, [line 163](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L163))

> A constant has degree `0` in every variable.

```lean
lemma degreeOf_C [Zero R] [BEq R] [LawfulBEq R] (c : R) (i : Fin n) :
    (CMvPolynomial.C c : CMvPolynomial n R).degreeOf i = 0
```

`CPoly.degreeOf_X` (lemma, [line 176](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L176))

> The variable `X j` has degree `1` in variable `j` and degree `0` in every other variable.

```lean
lemma degreeOf_X [Zero R] [One R] [NeZero (1 : R)] [BEq R] [LawfulBEq R] (i j : Fin n) :
    (CMvPolynomial.X j : CMvPolynomial n R).degreeOf i = if i = j then 1 else 0
```

`CPoly.degreeOf_add_le` (lemma, [line 204](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L204))

> The degree of a sum in variable `i` is at most the larger of the two degrees.

```lean
lemma degreeOf_add_le [Zero R] [Add R] [BEq R] [LawfulBEq R] (i : Fin n)
    (p q : CMvPolynomial n R) :
    (p + q).degreeOf i ≤ max (p.degreeOf i) (q.degreeOf i)
```

`CPoly.degreeOf_mul_le` (lemma, [line 213](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L213))

> The degree of a product in variable `i` is at most the sum of the two degrees.

```lean
lemma degreeOf_mul_le [Zero R] [Add R] [Mul R] [BEq R] [LawfulBEq R] (i : Fin n)
    (p q : CMvPolynomial n R) :
    (p * q).degreeOf i ≤ p.degreeOf i + q.degreeOf i
```

`CPoly.degreeOf_pow_le` (lemma, [line 234](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean#L234))

> The degree of `p ^ k` in variable `i` is at most `k` times the degree of `p`.

```lean
lemma degreeOf_pow_le [Zero R] [Add R] [Mul R] [NatCast R] [BEq R] [LawfulBEq R] (i : Fin n)
    (p : CMvPolynomial n R) (k : ℕ) :
    (p ^ k).degreeOf i ≤ k * p.degreeOf i
```

## Depends on

- [`CMvPolynomial`/`MvPolynomial` Core](mvpolyequiv/core.md)

## Proof depends on

- [`CMvPolynomial`/`MvPolynomial` Evaluation](mvpolyequiv/eval.md)

## Sources

- [CompPoly/Multivariate/VarsDegrees.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multivariate/VarsDegrees.lean)
- [Declaration ledger](../../../sources/comppoly/CompPoly.Multivariate.VarsDegrees.json)
