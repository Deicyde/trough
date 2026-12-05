---
catalog: module
lean: BinaryField.nat_xor_xor_xor_cancel, BinaryField.shiftLeft_shiftRight_of_le, BinaryField.shiftLeft_mod_two_pow, BinaryField.shiftLeft_shiftRight_of_ge, BinaryField.shiftLeft_mod_two_pow_of_le, BinaryField.add_mul_two_pow_eq_xor, BinaryField.testBit_lt_two_pow_of_le, BinaryField.carryLessMulNat, BinaryField.carryLessMulNat_zero, BinaryField.carryLessMulNat_succ, BinaryField.carryLessMulNat_xor_left, BinaryField.carryLessMulNat_xor_right, BinaryField.carryLessMulNat_shiftLeft_right, BinaryField.carryLessMulNat_eq_zero, BinaryField.carryLessMulNat_of_lt, BinaryField.carryLessMulNat_shiftLeft_left, BinaryField.carryLessMulNat_one_right, BinaryField.carryLessMulNat_lt, BinaryField.clCount, BinaryField.clCount_succ, BinaryField.decide_add_mod_two, BinaryField.testBit_carryLessMulNat, BinaryField.sum_range_symm_mod_two, BinaryField.testBit_carryLessMulNat_self, BinaryField.toNat_carryLessMul, BinaryField.toNat_clMul
statement: formalized
proof: formalized
---

# Carry-less multiplication of natural numbers

`CompPoly.Fields.Binary.Common.CarryLessNat`, in [CompPoly/Fields/Binary/Common/CarryLessNat.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean), by Quang Dao.

> A natural number denotes a binary polynomial: bit `i` is the coefficient of `X^i`.
> `carryLessMulNat a b n` multiplies the polynomial of `a`, truncated below `X^n`, by the
> polynomial of `b`. It is the exclusive-or of `b <<< i` over the set bits `i < n` of `a`.
>
> This module states the algebra of that product without polynomials: distributivity over
> exclusive-or on both sides, compatibility with left shifts on both sides, and the
> coefficient formula `testBit_carryLessMulNat`, which reads bit `k` as the parity of the
> number of pairs `i + j = k` with bit `i` of `a` and bit `j` of `b` set. The pairs of a square
> cancel except `i = j`, so the square spreads the bits of `a` to the even positions
> (`testBit_carryLessMulNat_self`). The module also identifies the bit-vector product
> `carryLessMul` with `carryLessMulNat`.
>
> Fast carry-less kernels state their correctness against this product. The module imports
> neither polynomial rings nor quotients, so the executable arithmetic modules can import
> their kernel proofs.

> ### Exclusive-or normal forms

`BinaryField.nat_xor_xor_xor_cancel` (theorem, [line 40](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L40))

```lean
theorem nat_xor_xor_xor_cancel (a b c : ℕ) : (a ^^^ c) ^^^ (b ^^^ c) = a ^^^ b
```

`BinaryField.shiftLeft_shiftRight_of_le` (theorem, [line 44](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L44))

> Shifting left then right by at least as much is a single right shift.

```lean
theorem shiftLeft_shiftRight_of_le (n k m : ℕ) (h : k ≤ m) :
    n <<< k >>> m = n >>> (m - k)
```

`BinaryField.shiftLeft_mod_two_pow` (theorem, [line 52](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L52))

> Truncating a left shift at a width above the shift.

```lean
theorem shiftLeft_mod_two_pow (n k m : ℕ) (h : k ≤ m) :
    n <<< k % 2 ^ m = (n % 2 ^ (m - k)) <<< k
```

`BinaryField.shiftLeft_shiftRight_of_ge` (theorem, [line 64](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L64))

> Shifting left then right by at most as much is a single left shift.

```lean
theorem shiftLeft_shiftRight_of_ge (n k m : ℕ) (h : m ≤ k) :
    n <<< k >>> m = n <<< (k - m)
```

`BinaryField.shiftLeft_mod_two_pow_of_le` (theorem, [line 74](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L74))

> A left shift by at least the width truncates to zero.

```lean
theorem shiftLeft_mod_two_pow_of_le (n k m : ℕ) (h : m ≤ k) : n <<< k % 2 ^ m = 0
```

`BinaryField.add_mul_two_pow_eq_xor` (theorem, [line 82](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L82))

> Disjoint limbs combine by exclusive-or.

```lean
theorem add_mul_two_pow_eq_xor {lo : ℕ} (hi : ℕ) {w : ℕ} (hlo : lo < 2 ^ w) :
    lo + hi * 2 ^ w = lo ^^^ hi <<< w
```

`BinaryField.testBit_lt_two_pow_of_le` (theorem, [line 94](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L94))

> A number below `2 ^ W` has no set bit at or above `W`.

```lean
theorem testBit_lt_two_pow_of_le {X W n : ℕ} (hX : X < 2 ^ W) (hn : W ≤ n) :
    X.testBit n = false
```

> ### The product

`BinaryField.carryLessMulNat` (definition, [line 102](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L102))

> The carry-less product of the polynomial of `a`, truncated below `X^n`, with the
> polynomial of `b`: the exclusive-or of `b <<< i` over the set bits `i < n` of `a`.

```lean
def carryLessMulNat (a b : ℕ) : ℕ → ℕ
```

`BinaryField.carryLessMulNat_zero` (theorem, [line 106](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L106))

```lean
theorem carryLessMulNat_zero (a b : ℕ) : carryLessMulNat a b 0 = 0
```

`BinaryField.carryLessMulNat_succ` (theorem, [line 108](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L108))

```lean
theorem carryLessMulNat_succ (a b n : ℕ) :
    carryLessMulNat a b (n + 1) =
      carryLessMulNat a b n ^^^ (if a.testBit n then b <<< n else 0)
```

`BinaryField.carryLessMulNat_xor_left` (theorem, [line 113](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L113))

> The product distributes over exclusive-or in its first factor.

```lean
theorem carryLessMulNat_xor_left (a a' b n : ℕ) :
    carryLessMulNat (a ^^^ a') b n = carryLessMulNat a b n ^^^ carryLessMulNat a' b n
```

`BinaryField.carryLessMulNat_xor_right` (theorem, [line 124](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L124))

> The product distributes over exclusive-or in its second factor.

```lean
theorem carryLessMulNat_xor_right (a b b' n : ℕ) :
    carryLessMulNat a (b ^^^ b') n = carryLessMulNat a b n ^^^ carryLessMulNat a b' n
```

`BinaryField.carryLessMulNat_shiftLeft_right` (theorem, [line 136](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L136))

> Shifting the second factor shifts the product.

```lean
theorem carryLessMulNat_shiftLeft_right (a b k n : ℕ) :
    carryLessMulNat a (b <<< k) n = carryLessMulNat a b n <<< k
```

`BinaryField.carryLessMulNat_eq_zero` (theorem, [line 147](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L147))

> A first factor with no set bits below `n` contributes nothing.

```lean
theorem carryLessMulNat_eq_zero (a b n : ℕ) (h : ∀ i < n, a.testBit i = false) :
    carryLessMulNat a b n = 0
```

`BinaryField.carryLessMulNat_of_lt` (theorem, [line 156](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L156))

> Bits of the first factor at or above its width contribute nothing.

```lean
theorem carryLessMulNat_of_lt (a b : ℕ) {m n : ℕ} (ha : a < 2 ^ m) (hmn : m ≤ n) :
    carryLessMulNat a b n = carryLessMulNat a b m
```

`BinaryField.carryLessMulNat_shiftLeft_left` (theorem, [line 169](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L169))

> Shifting the first factor shifts the product.

```lean
theorem carryLessMulNat_shiftLeft_left (a b k n : ℕ) :
    carryLessMulNat (a <<< k) b (n + k) = carryLessMulNat a b n <<< k
```

`BinaryField.carryLessMulNat_one_right` (theorem, [line 187](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L187))

> Multiplying by one truncates the first factor.

```lean
theorem carryLessMulNat_one_right (a n : ℕ) : carryLessMulNat a 1 n = a % 2 ^ n
```

`BinaryField.carryLessMulNat_lt` (theorem, [line 205](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L205))

> The product of operands below `2 ^ n` and `2 ^ m` is below `2 ^ (n + m)`.

```lean
theorem carryLessMulNat_lt {b m : ℕ} (a n : ℕ) (hb : b < 2 ^ m) :
    carryLessMulNat a b n < 2 ^ (n + m)
```

> ### Coefficients

`BinaryField.clCount` (definition, [line 224](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L224))

> The number of pairs `i + j = k` with `i < n`, bit `i` of `a` set and bit `j` of `b`
> set. Its parity is coefficient `k` of the carry-less product.

```lean
def clCount (a b n k : ℕ) : ℕ
```

`BinaryField.clCount_succ` (theorem, [line 227](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L227))

```lean
theorem clCount_succ (a b n k : ℕ) : clCount a b (n + 1) k = clCount a b n k +
    if a.testBit n = true ∧ n ≤ k ∧ b.testBit (k - n) = true then 1 else 0
```

`BinaryField.decide_add_mod_two` (theorem, [line 232](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L232))

> Adding at most one to a count flips its parity exactly when one is added.

```lean
theorem decide_add_mod_two (s t : ℕ) (ht : t ≤ 1) :
    decide ((s + t) % 2 = 1) = (decide (s % 2 = 1) ^^ decide (t = 1))
```

`BinaryField.testBit_carryLessMulNat` (theorem, [line 238](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L238))

> Bit `k` of the carry-less product is the parity of `clCount`.

```lean
theorem testBit_carryLessMulNat (a b n k : ℕ) :
    (carryLessMulNat a b n).testBit k = decide (clCount a b n k % 2 = 1)
```

> ### Squares

`BinaryField.sum_range_symm_mod_two` (theorem, [line 256](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L256))

> A sum over `0, …, k` of a function symmetric under `i ↦ k - i` has the parity of its
> middle term.

```lean
theorem sum_range_symm_mod_two {g : ℕ → ℕ} {k : ℕ} (hg : ∀ i ≤ k, g (k - i) = g i) :
    (∑ i ∈ Finset.range (k + 1), g i) % 2 = (if k % 2 = 0 then g (k / 2) else 0) % 2
```

`BinaryField.testBit_carryLessMulNat_self` (theorem, [line 282](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L282))

> The carry-less square of a word spreads its bits: bit `2 i` is bit `i`, and odd bits are
> zero.

```lean
theorem testBit_carryLessMulNat_self {a n : ℕ} (ha : a < 2 ^ n) (k : ℕ) :
    (carryLessMulNat a a n).testBit k = (decide (k % 2 = 0) && a.testBit (k / 2))
```

> ### Bit vectors

`BinaryField.toNat_carryLessMul` (theorem, [line 313](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L313))

> The bit-vector carry-less product is `carryLessMulNat`, truncated to the result
> width.

```lean
theorem toNat_carryLessMul {v w : ℕ} (a b : BitVec v) (h : v ≤ w) :
    (carryLessMul (w := w) a b).toNat = carryLessMulNat a.toNat b.toNat v % 2 ^ w
```

`BinaryField.toNat_clMul` (theorem, [line 331](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean#L331))

> The 128-bit carry-less product is `carryLessMulNat` over the 128 bits of `a`.

```lean
theorem toNat_clMul (a b : B128) :
    (clMul a b).toNat = carryLessMulNat a.toNat b.toNat 128
```

## Depends on

- [Binary polynomial word arithmetic](arithmetic.md)

## Sources

- [CompPoly/Fields/Binary/Common/CarryLessNat.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/CarryLessNat.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Binary.Common.CarryLessNat.json)
