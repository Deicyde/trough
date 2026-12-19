---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.reduceOnce, CompPoly.CPolynomial.NTTFast.Packed.add, CompPoly.CPolynomial.NTTFast.Packed.sub, CompPoly.CPolynomial.NTTFast.Packed.mul, CompPoly.CPolynomial.NTTFast.Packed.ofWord, CompPoly.CPolynomial.NTTFast.Packed.ofWord_val, CompPoly.CPolynomial.NTTFast.Packed.reduceOnce_eq, CompPoly.CPolynomial.NTTFast.Packed.add_val, CompPoly.CPolynomial.NTTFast.Packed.sub_eq, CompPoly.CPolynomial.NTTFast.Packed.sub_val, CompPoly.CPolynomial.NTTFast.Packed.mont_quotients, CompPoly.CPolynomial.NTTFast.Packed.mul_eq_reduceOnce, CompPoly.CPolynomial.NTTFast.Packed.mul_val
statement: formalized
proof: formalized
---

# Raw Montgomery words for the packed FFT

`CompPoly.Univariate.NTTFast.Packed.Arithmetic`, in [CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean), by Gregor Mitscha-Baude.

> The packed kernels operate on the Montgomery residues of a `Mont32Field p` as raw words, with
> the field's constants taken from the instance. These lemmas connect their word arithmetic
> directly to the verified field operations of `FastField p`. Kernels using them are
> `@[specialize]`d, so a concrete instance turns the constants into immediates.

`CompPoly.CPolynomial.NTTFast.Packed.reduceOnce` (definition, [line 27](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L27))

> Reduce `u < 2 p` below `p` as the unsigned minimum of `u` and `u - p`, which vectorizes to a
> single minimum instruction.

```lean
def reduceOnce (u : UInt32) : UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.add` (definition, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L32))

> Add canonical Montgomery residues without converting their representation.

```lean
def add (x y : UInt32) : UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.sub` (definition, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L36))

> Subtract canonical Montgomery residues: the unsigned minimum of `x - y` and `x - y + p`.

```lean
def sub (x y : UInt32) : UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.mul` (definition, [line 45](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L45))

> Multiply canonical Montgomery residues: the high word of the product minus the high word of
> its Montgomery quotient `q = x y p⁻¹ mod 2 ^ 32` times `p`, reduced as in `sub`. The quotient is a
> product of words, so the compiler computes it with one vector multiplication per lane group, and
> the difference needs no 64-bit comparison.

```lean
def mul (x y : UInt32) : UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.ofWord` (definition, [line 50](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L50))

> Decode a Montgomery coordinate, rejecting a noncanonical word.

```lean
def ofWord (x : UInt32) : FastField p
```

`CompPoly.CPolynomial.NTTFast.Packed.ofWord_val` (theorem, [line 55](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L55))

```lean
theorem ofWord_val (x : FastField p) : ofWord p x.val = x
```

`CompPoly.CPolynomial.NTTFast.Packed.reduceOnce_eq` (theorem, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L60))

> The minimum form of the conditional subtraction.

```lean
theorem reduceOnce_eq (u : UInt32) :
    reduceOnce p u = if u < P.modulus32 then u else u - P.modulus32
```

`CompPoly.CPolynomial.NTTFast.Packed.add_val` (theorem, [line 69](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L69))

> The raw addition is exactly the carrier's verified addition.

```lean
theorem add_val (x y : FastField p) : add p x.val y.val = (x + y).val
```

`CompPoly.CPolynomial.NTTFast.Packed.sub_eq` (theorem, [line 74](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L74))

> The minimum form of the subtraction of canonical residues.

```lean
theorem sub_eq (x y : UInt32) (hx : x.toNat < p) (hy : y.toNat < p) :
    sub p x y = if y ≤ x then x - y else x + P.modulus32 - y
```

`CompPoly.CPolynomial.NTTFast.Packed.sub_val` (theorem, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L83))

> The raw subtraction is exactly the carrier's verified subtraction.

```lean
theorem sub_val (x y : FastField p) : sub p x.val y.val = (x - y).val
```

`CompPoly.CPolynomial.NTTFast.Packed.mont_quotients` (theorem, [line 90](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L90))

> The Montgomery quotients `q₁ = L n` and `q₂ = L (-n)` of `L`, with `n m ≡ -1` modulo
> `2 ^ 32`: `L + q₁ m ≡ 0` and `q₁ + q₂ ≡ 0`.

```lean
theorem mont_quotients (L n m : Nat) (hn : n < 2 ^ 32) (hnp : n * m % 2 ^ 32 = 2 ^ 32 - 1) :
    (L + L * n % 2 ^ 32 * m) % 2 ^ 32 = 0 ∧
      (L * n % 2 ^ 32 + L * ((2 ^ 32 - n) % 2 ^ 32) % 2 ^ 32) % 2 ^ 32 = 0
```

`CompPoly.CPolynomial.NTTFast.Packed.mul_eq_reduceOnce` (theorem, [line 115](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L115))

> On canonical residues, `mul` is the Montgomery reduction `(z + (z n mod 2 ^ 32) p) / 2 ^ 32`
> of the product `z`, reduced once.

```lean
theorem mul_eq_reduceOnce (x y : UInt32) (hx : x.toNat < p) (hy : y.toNat < p) :
    mul p x y = reduceOnce p (((x.toUInt64 * y.toUInt64 + ((x.toUInt64 * y.toUInt64).toUInt32 *
      P.montgomeryNegInv).toUInt64 * P.modulus64) >>> 32).toUInt32)
```

`CompPoly.CPolynomial.NTTFast.Packed.mul_val` (theorem, [line 209](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean#L209))

> The raw multiplication is exactly the carrier's verified multiplication.

```lean
theorem mul_val (x y : FastField p) : mul p x.val y.val = (x * y).val
```

## Depends on

- [Fast 32-bit Montgomery Fields](../../../../../fields/montgomery/part-01/native32field.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arithmetic.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Arithmetic.json)
