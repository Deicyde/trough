---
catalog: module
lean: CompPoly.CPolynomial.size_eq_val_size, CompPoly.CPolynomial.size_le_iff_degree_lt, CompPoly.CPolynomial.degree_lt_size, CompPoly.CPolynomial.natDegree_eq_size_sub_one, CompPoly.CPolynomial.size_eq_zero_iff, CompPoly.CPolynomial.size_eq_natDegree_add_one_iff, CompPoly.CPolynomial.size_le_iff_natDegree_lt, CompPoly.CPolynomial.size_le_of_natDegree_lt, CompPoly.CPolynomial.size_le_natDegree_add_one, CompPoly.CPolynomial.size_C_le, CompPoly.CPolynomial.size_add_le, CompPoly.CPolynomial.size_nsmul_le, CompPoly.CPolynomial.size_smul_le, CompPoly.CPolynomial.size_neg, CompPoly.CPolynomial.size_sub_le, CompPoly.CPolynomial.size_X, CompPoly.CPolynomial.size_X_sub_C_le, CompPoly.CPolynomial.size_mul_le
statement: formalized
proof: formalized
---

# Stored sizes of canonical polynomials

`CompPoly.Univariate.Size`, in [CompPoly/Univariate/Size.lean](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean), by Alexander Hicks, Devon Tuma.

> The number of stored coefficients is at most `d` exactly when the degree is below `d`.
> This works at `d = 0` because the zero polynomial has degree `⊥`. Its natural degree
> is zero, so the corresponding test with `natDegree` requires a positive cap.
> For arithmetic operations, trimming can shorten the arrays returned by raw operations.
>
> The bounds on constants, subtraction, linear factors, degree and multiplication adapt
> ArkLib's `ToCompPoly/Univariate/Size.lean` under Apache 2.0.

`CompPoly.CPolynomial.size_eq_val_size` (theorem, [line 31](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L31))

> The size counts the entries of the underlying coefficient array.

```lean
theorem size_eq_val_size [Zero R] (p : CPolynomial R) : p.size = p.val.size
```

`CompPoly.CPolynomial.size_le_iff_degree_lt` (theorem, [line 34](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L34))

> A degree cutoff bounds the stored size even when the cutoff is zero.

```lean
theorem size_le_iff_degree_lt [Zero R] (p : CPolynomial R) {d : ℕ} :
    p.val.size ≤ d ↔ p.degree < d
```

`CompPoly.CPolynomial.degree_lt_size` (theorem, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L39))

> The stored size is a strict upper bound on the degree, including for zero.

```lean
theorem degree_lt_size [Zero R] (p : CPolynomial R) : p.degree < p.val.size
```

`CompPoly.CPolynomial.natDegree_eq_size_sub_one` (theorem, [line 43](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L43))

> The natural degree uses truncated subtraction for the empty array.

```lean
theorem natDegree_eq_size_sub_one [Zero R] (p : CPolynomial R) :
    p.natDegree = p.val.size - 1
```

`CompPoly.CPolynomial.size_eq_zero_iff` (theorem, [line 48](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L48))

> Exactly the zero polynomial has an empty coefficient array.

```lean
theorem size_eq_zero_iff [Zero R] (p : CPolynomial R) : p.val.size = 0 ↔ p = 0
```

`CompPoly.CPolynomial.size_eq_natDegree_add_one_iff` (theorem, [line 52](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L52))

> The zero polynomial is the only exception to counting one more slot than the degree.

```lean
theorem size_eq_natDegree_add_one_iff [Zero R] (p : CPolynomial R) :
    p.val.size = p.natDegree + 1 ↔ p ≠ 0
```

`CompPoly.CPolynomial.size_le_iff_natDegree_lt` (theorem, [line 58](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L58))

> For a positive cap, testing the array length suffices to test the degree.

```lean
theorem size_le_iff_natDegree_lt [Zero R] (p : CPolynomial R) {d : ℕ}
    (hd : 0 < d) : p.val.size ≤ d ↔ p.natDegree < d
```

`CompPoly.CPolynomial.size_le_of_natDegree_lt` (theorem, [line 64](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L64))

> A strict natural-degree bound bounds the stored coefficient count.

```lean
theorem size_le_of_natDegree_lt [Zero R] (p : CPolynomial R) {d : ℕ}
    (h : p.natDegree < d) : p.val.size ≤ d
```

`CompPoly.CPolynomial.size_le_natDegree_add_one` (theorem, [line 69](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L69))

> A canonical coefficient array has at most one more entry than its natural degree.

```lean
theorem size_le_natDegree_add_one [Zero R] (p : CPolynomial R) :
    p.val.size ≤ p.natDegree + 1
```

`CompPoly.CPolynomial.size_C_le` (theorem, [line 74](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L74))

> A canonical constant stores at most one coefficient.

```lean
theorem size_C_le [Zero R] [BEq R] [LawfulBEq R] (x : R) :
    (C x).val.size ≤ 1
```

`CompPoly.CPolynomial.size_add_le` (theorem, [line 79](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L79))

> A sum stores at most as many coefficients as its longer summand.

```lean
theorem size_add_le [Semiring R] [BEq R] [LawfulBEq R]
    (p q : CPolynomial R) : (p + q).val.size ≤ max p.val.size q.val.size
```

`CompPoly.CPolynomial.size_nsmul_le` (theorem, [line 84](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L84))

> Repeated addition can drop trailing coefficients but cannot add slots.

```lean
theorem size_nsmul_le [Semiring R] [BEq R] [LawfulBEq R]
    (n : ℕ) (p : CPolynomial R) : (n • p).val.size ≤ p.val.size
```

`CompPoly.CPolynomial.size_smul_le` (theorem, [line 89](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L89))

> Scaling the coefficients does not increase the stored size.

```lean
theorem size_smul_le [Semiring R] [BEq R] [LawfulBEq R]
    (r : R) (p : CPolynomial R) : (r • p).val.size ≤ p.val.size
```

`CompPoly.CPolynomial.size_neg` (theorem, [line 94](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L94))

> Negation preserves the coefficient count.

```lean
theorem size_neg [Ring R] [BEq R] [LawfulBEq R] (p : CPolynomial R) :
    (-p).val.size = p.val.size
```

`CompPoly.CPolynomial.size_sub_le` (theorem, [line 99](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L99))

> Canonical subtraction stores at most the larger input size.

```lean
theorem size_sub_le [Ring R] [BEq R] [LawfulBEq R]
    (p q : CPolynomial R) : (p - q).val.size ≤ max p.val.size q.val.size
```

`CompPoly.CPolynomial.size_X` (theorem, [line 105](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L105))

> The variable polynomial stores its zero constant and unit linear coefficient.

```lean
theorem size_X [Semiring R] [BEq R] [LawfulBEq R] [Nontrivial R] :
    (X : CPolynomial R).val.size = 2
```

`CompPoly.CPolynomial.size_X_sub_C_le` (theorem, [line 109](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L109))

> A linear monic factor stores at most two coefficients.

```lean
theorem size_X_sub_C_le [Ring R] [BEq R] [LawfulBEq R]
    [Nontrivial R] (x : R) : (X - C x).val.size ≤ 2
```

`CompPoly.CPolynomial.size_mul_le` (theorem, [line 114](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean#L114))

> Canonical multiplication stores no more coefficients than its padded convolution.

```lean
theorem size_mul_le [Semiring R] [BEq R] [LawfulBEq R]
    (p q : CPolynomial R) : (p * q).val.size ≤ p.val.size + q.val.size - 1
```

## Depends on

- [Computable Univariate Polynomials](../part-01/basic.md)

## Proof depends on

- [Sizes of raw polynomial operations](raw/size.md)

## Sources

- [CompPoly/Univariate/Size.lean at 7f9b9477](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Size.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Univariate.Size.json)
