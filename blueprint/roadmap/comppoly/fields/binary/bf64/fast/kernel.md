---
catalog: module
lean: BF64.Fast.bf64FoldNat, BF64.Fast.bf64ReduceNat, BF64.Fast.bf64FoldNat_lt, BF64.Fast.bf64FoldNat_mod_two_pow_64, BF64.Fast.bf64FoldNat_shiftRight_64, BF64.Fast.carryLessMulNat_0x1B, BF64.Fast.toNat_foldLo, BF64.Fast.toNat_foldHi, BF64.Fast.toNat_reduce, BF64.Fast.toNat_mul, BF64.Fast.spread_halves, BF64.Fast.toNat_square, BF64.Fast.square_eq_mul
statement: formalized
proof: formalized
---

# Correctness of the fast `GF(2^64)` kernel

`CompPoly.Fields.Binary.BF64.Fast.Kernel`, in [CompPoly/Fields/Binary/BF64/Fast/Kernel.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean), by Quang Dao.

> This module states the reduction modulo `X^64 + X^4 + X^3 + X + 1` on natural numbers
> (`bf64ReduceNat`) and proves that the word kernel of `CompPoly.Fields.Binary.BF64.Fast.Defs`
> computes it:
>
> * `BF64.Fast.toNat_reduce`: `reduce lo hi` reduces the 128-bit word `lo + hi X^64`.
> * `BF64.Fast.toNat_mul`: `mul a b` reduces the carry-less product of `a` and `b`.
> * `BF64.Fast.toNat_square`: `square a` reduces the carry-less square of `a`, so
>   `BF64.Fast.square_eq_mul` holds.
>
> `bf64ReduceNat` folds the high half twice by `X^4 + X^3 + X + 1`, as `BF64.reduce` does on bit
> vectors. The proofs use only exclusive-or and shift identities, so the module imports no
> polynomial ring.

> ### The reduction on natural numbers

`BF64.Fast.bf64FoldNat` (definition, [line 38](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L38))

> Multiplication of a binary polynomial by `X^4 + X^3 + X + 1`.

```lean
def bf64FoldNat (h : ℕ) : ℕ
```

`BF64.Fast.bf64ReduceNat` (definition, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L42))

> The reduction of a 128-bit word modulo `X^64 + X^4 + X^3 + X + 1`: fold the bits above 64
> by `X^64 = X^4 + X^3 + X + 1` twice, then keep the low 64 bits.

```lean
def bf64ReduceNat (W : ℕ) : ℕ
```

`BF64.Fast.bf64FoldNat_lt` (theorem, [line 50](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L50))

```lean
theorem bf64FoldNat_lt {a m : ℕ} (ha : a < 2 ^ m) : bf64FoldNat a < 2 ^ (m + 4)
```

`BF64.Fast.bf64FoldNat_mod_two_pow_64` (theorem, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L60))

> The low 64 bits of the fold of a word.

```lean
theorem bf64FoldNat_mod_two_pow_64 (a : ℕ) (ha : a < 2 ^ 64) :
    bf64FoldNat a % 2 ^ 64 = a ^^^ a <<< 1 % 2 ^ 64 ^^^ a <<< 3 % 2 ^ 64 ^^^ a <<< 4 % 2 ^ 64
```

`BF64.Fast.bf64FoldNat_shiftRight_64` (theorem, [line 65](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L65))

> The bits of the fold of a word above bit 64.

```lean
theorem bf64FoldNat_shiftRight_64 (a : ℕ) (ha : a < 2 ^ 64) :
    bf64FoldNat a >>> 64 = a >>> 63 ^^^ a >>> 61 ^^^ a >>> 60
```

`BF64.Fast.carryLessMulNat_0x1B` (theorem, [line 73](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L73))

> A product with `X^4 + X^3 + X + 1`, written as `0x1B`, is a fold.

```lean
theorem carryLessMulNat_0x1B {h : ℕ} (hh : h < 2 ^ 64) :
    carryLessMulNat h 0x1B 64 = bf64FoldNat h
```

> ### The reduction kernel

`BF64.Fast.toNat_foldLo` (theorem, [line 82](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L82))

> `foldLo` is the low 64 bits of the fold.

```lean
theorem toNat_foldLo (w : UInt64) : (foldLo w).toNat = bf64FoldNat w.toNat % 2 ^ 64
```

`BF64.Fast.toNat_foldHi` (theorem, [line 90](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L90))

> `foldHi` is the part of the fold above bit 64.

```lean
theorem toNat_foldHi (w : UInt64) : (foldHi w).toNat = bf64FoldNat w.toNat >>> 64
```

`BF64.Fast.toNat_reduce` (theorem, [line 98](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L98))

> `reduce` computes the reduction of the 128-bit word given by its two words.

```lean
theorem toNat_reduce (lo hi : UInt64) :
    (reduce lo hi).toNat = bf64ReduceNat (lo.toNat ^^^ hi.toNat <<< 64)
```

> ### Multiplication and squaring

`BF64.Fast.toNat_mul` (theorem, [line 119](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L119))

> `mul` computes the reduction of the carry-less product.

```lean
theorem toNat_mul (a b : UInt64) :
    (mul a b).toNat = bf64ReduceNat (carryLessMulNat a.toNat b.toNat 64)
```

`BF64.Fast.spread_halves` (theorem, [line 130](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L130))

> The two spread halves of a word are its carry-less square.

```lean
theorem spread_halves (a : UInt64) :
    (spread32 a).toNat ^^^ (spread32 (a >>> 32)).toNat <<< 64 =
      carryLessMulNat a.toNat a.toNat 64
```

`BF64.Fast.toNat_square` (theorem, [line 146](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L146))

> `square` computes the reduction of the carry-less square.

```lean
theorem toNat_square (a : UInt64) :
    (square a).toNat = bf64ReduceNat (carryLessMulNat a.toNat a.toNat 64)
```

`BF64.Fast.square_eq_mul` (theorem, [line 151](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean#L151))

> Squaring agrees with multiplication.

```lean
theorem square_eq_mul (a : UInt64) : square a = mul a a
```

## Depends on

- [Fast `GF(2^64)` arithmetic: runtime definitions (zero-import)](defs.md)
- [Carry-less multiplication of natural numbers](../../common-2/carrylessnat.md)

## Proof depends on

- [Splitting a natural number at a bit](../../../../data/nat/bitsplit.md)
- [Correctness of the 64-bit carry-less word kernels](../../common-2/word.md)

## Sources

- [CompPoly/Fields/Binary/BF64/Fast/Kernel.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Kernel.lean)
- [Declaration ledger](../../../../../../sources/comppoly/CompPoly.Fields.Binary.BF64.Fast.Kernel.json)
