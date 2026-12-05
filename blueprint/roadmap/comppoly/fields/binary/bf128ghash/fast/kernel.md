---
catalog: module
lean: BF128Ghash.Fast.ghashFoldNat, BF128Ghash.Fast.ghashReduceNat, BF128Ghash.Fast.ghashFoldNat_xor, BF128Ghash.Fast.ghashFoldNat_shiftLeft, BF128Ghash.Fast.ghashFoldNat_lt, BF128Ghash.Fast.ghashFoldNat_mod_two_pow_64, BF128Ghash.Fast.ghashFoldNat_shiftRight_64, BF128Ghash.Fast.carryLessMulNat_135, BF128Ghash.Fast.toNat_foldLo, BF128Ghash.Fast.toNat_foldHi, BF128Ghash.Fast.FastBF128Ghash.toNat_mk, BF128Ghash.Fast.FastBF128Ghash.toNat_eq_xor, BF128Ghash.Fast.FastBF128Ghash.toNat_reduce, BF128Ghash.Fast.carryLessMulNat_limbs, BF128Ghash.Fast.carryLessMulNat_middle, BF128Ghash.Fast.FastBF128Ghash.toNat_mul, BF128Ghash.Fast.FastBF128Ghash.toNat_lt, BF128Ghash.Fast.FastBF128Ghash.toNat_ofNat, BF128Ghash.Fast.FastBF128Ghash.ofNat_toNat, BF128Ghash.Fast.FastBF128Ghash.toNat_injective, BF128Ghash.Fast.FastBF128Ghash.toNat_add
statement: formalized
proof: formalized
---

# Correctness of the fast GHASH multiplication kernel

`CompPoly.Fields.Binary.BF128Ghash.Fast.Kernel`, in [CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean), by Quang Dao.

> This module states the GHASH reduction on natural numbers (`ghashReduceNat`) and proves
> that the two-limb kernel of `CompPoly.Fields.Binary.BF128Ghash.Fast.Defs` computes it:
>
> * `FastBF128Ghash.toNat_reduce`: `FastBF128Ghash.reduce` reduces the 256-bit word given by its
>   four limbs.
> * `FastBF128Ghash.toNat_mul`: `FastBF128Ghash.mul` reduces the carry-less product of its
>   operands.
> * `FastBF128Ghash.toNat_ofNat`, `FastBF128Ghash.ofNat_toNat` and `FastBF128Ghash.toNat_add`
>   describe the word maps and addition.
>
> `ghashReduceNat` folds the high half twice by `X^7 + X^2 + X + 1`, as
> `BF128Ghash.reduce_clMul` does on bit vectors. Both sides are rewritten to one
> exclusive-or of shifted limbs. The proof uses only exclusive-or and shift identities, so
> the module imports no polynomial ring.

> ### The reduction on natural numbers

`BF128Ghash.Fast.ghashFoldNat` (definition, [line 40](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L40))

> Multiplication of a binary polynomial by `X^7 + X^2 + X + 1`.

```lean
def ghashFoldNat (h : ℕ) : ℕ
```

`BF128Ghash.Fast.ghashReduceNat` (definition, [line 44](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L44))

> The GHASH reduction of a 256-bit word: fold the bits above 128 by
> `X^128 = X^7 + X^2 + X + 1` twice, then keep the low 128 bits.

```lean
def ghashReduceNat (W : ℕ) : ℕ
```

`BF128Ghash.Fast.ghashFoldNat_xor` (theorem, [line 48](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L48))

```lean
theorem ghashFoldNat_xor (a b : ℕ) :
    ghashFoldNat (a ^^^ b) = ghashFoldNat a ^^^ ghashFoldNat b
```

`BF128Ghash.Fast.ghashFoldNat_shiftLeft` (theorem, [line 53](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L53))

```lean
theorem ghashFoldNat_shiftLeft (a k : ℕ) : ghashFoldNat (a <<< k) = ghashFoldNat a <<< k
```

`BF128Ghash.Fast.ghashFoldNat_lt` (theorem, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L60))

```lean
theorem ghashFoldNat_lt {a m : ℕ} (ha : a < 2 ^ m) : ghashFoldNat a < 2 ^ (m + 7)
```

`BF128Ghash.Fast.ghashFoldNat_mod_two_pow_64` (theorem, [line 70](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L70))

> The low 64 bits of the fold of a word.

```lean
theorem ghashFoldNat_mod_two_pow_64 (a : ℕ) (ha : a < 2 ^ 64) :
    ghashFoldNat a % 2 ^ 64 = a ^^^ a <<< 1 % 2 ^ 64 ^^^ a <<< 2 % 2 ^ 64 ^^^ a <<< 7 % 2 ^ 64
```

`BF128Ghash.Fast.ghashFoldNat_shiftRight_64` (theorem, [line 75](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L75))

> The bits of the fold of a word above bit 64.

```lean
theorem ghashFoldNat_shiftRight_64 (a : ℕ) (ha : a < 2 ^ 64) :
    ghashFoldNat a >>> 64 = a >>> 63 ^^^ a >>> 62 ^^^ a >>> 57
```

`BF128Ghash.Fast.carryLessMulNat_135` (theorem, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L83))

> A product with `X^7 + X^2 + X + 1`, written as `135`, is a fold.

```lean
theorem carryLessMulNat_135 {h : ℕ} (hh : h < 2 ^ 128) :
    carryLessMulNat h 135 128 = ghashFoldNat h
```

> ### The reduction kernel

`BF128Ghash.Fast.toNat_foldLo` (theorem, [line 127](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L127))

> The low-limb fold step of `FastBF128Ghash.reduce`.

```lean
theorem toNat_foldLo (c w : UInt64) :
    (c ^^^ w ^^^ (w <<< 1) ^^^ (w <<< 2) ^^^ (w <<< 7)).toNat =
      c.toNat ^^^ ghashFoldNat w.toNat % 2 ^ 64
```

`BF128Ghash.Fast.toNat_foldHi` (theorem, [line 137](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L137))

> The high-limb fold step of `FastBF128Ghash.reduce`.

```lean
theorem toNat_foldHi (c w : UInt64) :
    (c ^^^ (w >>> 63) ^^^ (w >>> 62) ^^^ (w >>> 57)).toNat =
      c.toNat ^^^ ghashFoldNat w.toNat >>> 64
```

`BF128Ghash.Fast.FastBF128Ghash.toNat_mk` (theorem, [line 148](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L148))

```lean
theorem toNat_mk (lo hi : UInt64) : FastBF128Ghash.toNat ⟨lo, hi⟩ = lo.toNat ^^^ hi.toNat <<< 64
```

`BF128Ghash.Fast.FastBF128Ghash.toNat_eq_xor` (theorem, [line 151](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L151))

```lean
theorem toNat_eq_xor (v : FastBF128Ghash) : v.toNat = v.lo.toNat ^^^ v.hi.toNat <<< 64
```

`BF128Ghash.Fast.FastBF128Ghash.toNat_reduce` (theorem, [line 155](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L155))

> `FastBF128Ghash.reduce` computes the GHASH reduction of the word given by its limbs.

```lean
theorem toNat_reduce (w0 w1 w2 w3 : UInt64) :
    (FastBF128Ghash.reduce w0 w1 w2 w3).toNat =
      ghashReduceNat (w0.toNat ^^^ w1.toNat <<< 64 ^^^ w2.toNat <<< 128 ^^^ w3.toNat <<< 192)
```

> ### Karatsuba

`BF128Ghash.Fast.carryLessMulNat_limbs` (theorem, [line 178](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L178))

> The carry-less product of two-limb operands, by limbs.

```lean
theorem carryLessMulNat_limbs {x0 x1 y0 y1 : ℕ} (hx0 : x0 < 2 ^ 64) :
    carryLessMulNat (x0 ^^^ x1 <<< 64) (y0 ^^^ y1 <<< 64) 128 =
      carryLessMulNat x0 y0 64 ^^^
        (carryLessMulNat x0 y1 64 ^^^ carryLessMulNat x1 y0 64) <<< 64 ^^^
          carryLessMulNat x1 y1 64 <<< 128
```

`BF128Ghash.Fast.carryLessMulNat_middle` (theorem, [line 195](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L195))

> The middle Karatsuba product, with the outer products cancelled.

```lean
theorem carryLessMulNat_middle (x0 x1 y0 y1 : ℕ) :
    carryLessMulNat (x0 ^^^ x1) (y0 ^^^ y1) 64 ^^^ carryLessMulNat x0 y0 64 ^^^
        carryLessMulNat x1 y1 64 =
      carryLessMulNat x0 y1 64 ^^^ carryLessMulNat x1 y0 64
```

> ### The product and the words

`BF128Ghash.Fast.FastBF128Ghash.toNat_mul` (theorem, [line 238](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L238))

> `FastBF128Ghash.mul` computes the GHASH reduction of the carry-less product.

```lean
theorem toNat_mul (a b : FastBF128Ghash) :
    (FastBF128Ghash.mul a b).toNat = ghashReduceNat (carryLessMulNat a.toNat b.toNat 128)
```

`BF128Ghash.Fast.FastBF128Ghash.toNat_lt` (theorem, [line 245](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L245))

```lean
theorem toNat_lt (v : FastBF128Ghash) : v.toNat < 2 ^ 128
```

`BF128Ghash.Fast.FastBF128Ghash.toNat_ofNat` (theorem, [line 251](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L251))

```lean
theorem toNat_ofNat (n : ℕ) : (ofNat n).toNat = n % 2 ^ 128
```

`BF128Ghash.Fast.FastBF128Ghash.ofNat_toNat` (theorem, [line 255](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L255))

```lean
theorem ofNat_toNat (v : FastBF128Ghash) : ofNat v.toNat = v
```

`BF128Ghash.Fast.FastBF128Ghash.toNat_injective` (theorem, [line 266](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L266))

```lean
theorem toNat_injective : Function.Injective FastBF128Ghash.toNat
```

`BF128Ghash.Fast.FastBF128Ghash.toNat_add` (theorem, [line 270](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean#L270))

> Addition is exclusive-or of the words.

```lean
theorem toNat_add (a b : FastBF128Ghash) : (add a b).toNat = a.toNat ^^^ b.toNat
```

## Depends on

- [Fast GHASH arithmetic: runtime definitions (zero-import)](defs.md)
- [Carry-less multiplication of natural numbers](../../common-2/carrylessnat.md)

## Proof depends on

- [Splitting a natural number at a bit](../../../../data/nat/bitsplit.md)
- [Correctness of the 64-bit carry-less word kernels](../../common-2/word.md)

## Sources

- [CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Kernel.lean)
- [Declaration ledger](../../../../../../sources/comppoly/CompPoly.Fields.Binary.BF128Ghash.Fast.Kernel.json)
