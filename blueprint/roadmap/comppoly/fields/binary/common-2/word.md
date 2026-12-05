---
catalog: module
lean: BinaryField.mul_mod_two_pow_eq_sum_clCount, BinaryField.holeMask, BinaryField.holeMask_lt, BinaryField.testBit_holeMask, BinaryField.testBit_and_holeMask, BinaryField.and_holeMask_lt, BinaryField.xor_and_holeMask, BinaryField.clCount_eq_zero_of_mod, BinaryField.clCount_le_fifteen, BinaryField.testBit_mul_eq_testBit_carryLessMulNat, BinaryField.testBit_carryLessMulNat_holeMask_eq_false, BinaryField.testBit_mul_holeMask, BinaryField.toNat_hole0, BinaryField.toNat_hole1, BinaryField.toNat_hole2, BinaryField.toNat_hole3, BinaryField.toNat_bmul64, BinaryField.SwapMask, BinaryField.testBit_swapBits, BinaryField.testBit_swapHalves, BinaryField.testBit_rev64, BinaryField.rev64_xor, BinaryField.clCount_rev64, BinaryField.testBit_carryLessMulNat_of_le, BinaryField.toNat_bmul64Hi, BinaryField.lowWord_eq, BinaryField.testBit_spread32, BinaryField.testBit_spread32'
statement: formalized
proof: formalized
---

# Correctness of the 64-bit carry-less word kernels

`CompPoly.Fields.Binary.Common.Word`, in [CompPoly/Fields/Binary/Common/Word.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean), by Quang Dao.

> This module proves that the word kernels of `CompPoly.Fields.Binary.Common.WordDefs` compute
> carry-less products, stated with `BinaryField.carryLessMulNat`:
>
> * `toNat_bmul64`: `bmul64 x y` is the low 64 bits of the carry-less product of `x` and `y`.
> * `testBit_rev64`: `rev64` reverses the 64 bits of a word.
> * `toNat_bmul64Hi`: `bmul64Hi (rev64 x) (rev64 y)` is the high 64 bits of the product.
> * `testBit_spread32`: `spread32` moves bit `i` of the low half of a word to bit `2 i`.
> * `lowWord_eq`: `lowWord n` is `n.toUInt64` on every platform.
>
> The proof of `toNat_bmul64` reads the integer product of two operands masked to every
> fourth bit as a sum of carry-less coefficient counts times powers of two
> (`mul_mod_two_pow_eq_sum_clCount`). A count is at most 15 below bit 60, and only every
> fourth count is nonzero, so the counts below a kept bit never carry into it
> (`testBit_sum_of_sparse`).
>
> For `spread32`, a bit map records, for each bit of a word, which bit of the input it holds,
> if any. Each stage `(y ||| y <<< k) &&& m` acts on bit maps by `spreadMap`, provided that the
> two bits it combines are never both selected (`SpreadOk`). `decide` checks these conditions
> and the final bit map for all 64 positions. The bit maps and the lemmas about single stages
> are private to this module.
>
> The module imports no polynomial ring, so executable field arithmetic can import it.

> ### Binary expansions

`BinaryField.mul_mod_two_pow_eq_sum_clCount` (theorem, [line 66](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L66))

> The integer product of the low `n` bits of `a` with `b` is the sum of the carry-less
> coefficient counts times powers of two.

```lean
theorem mul_mod_two_pow_eq_sum_clCount {a b m L : ℕ} (hb : b < 2 ^ m) :
    ∀ n, n + m ≤ L →
      a % 2 ^ n * b = ∑ l ∈ Finset.range L, clCount a b n l * 2 ^ l
```

> ### Reading a bit of a sparse sum

> ### Operands with holes

`BinaryField.holeMask` (definition, [line 148](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L148))

> The mask of the bits of a 64-bit word at positions congruent to `i` modulo 4.

```lean
def holeMask (i : ℕ) : ℕ
```

`BinaryField.holeMask_lt` (theorem, [line 150](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L150))

```lean
theorem holeMask_lt (i : ℕ) (hi : i < 4) : holeMask i < 2 ^ 64
```

`BinaryField.testBit_holeMask` (theorem, [line 157](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L157))

```lean
theorem testBit_holeMask (i p : ℕ) (hi : i < 4) :
    (holeMask i).testBit p = decide (p < 64 ∧ p % 4 = i)
```

`BinaryField.testBit_and_holeMask` (theorem, [line 165](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L165))

```lean
theorem testBit_and_holeMask (X i p : ℕ) (hi : i < 4) (h : (X &&& holeMask i).testBit p) :
    p % 4 = i
```

`BinaryField.and_holeMask_lt` (theorem, [line 171](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L171))

```lean
theorem and_holeMask_lt (X i : ℕ) (hi : i < 4) : X &&& holeMask i < 2 ^ 64
```

`BinaryField.xor_and_holeMask` (theorem, [line 175](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L175))

> A 64-bit word is the exclusive-or of its four masked residue classes.

```lean
theorem xor_and_holeMask {X : ℕ} (hX : X < 2 ^ 64) :
    (X &&& holeMask 0) ^^^ (X &&& holeMask 1) ^^^ (X &&& holeMask 2) ^^^ (X &&& holeMask 3) =
      X
```

`BinaryField.clCount_eq_zero_of_mod` (theorem, [line 191](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L191))

> The carry-less coefficient count of operands confined to residue classes `i` and `j`
> vanishes off the class `i + j`.

```lean
theorem clCount_eq_zero_of_mod {a b i j n l : ℕ} (ha : ∀ p, a.testBit p = true → p % 4 = i)
    (hb : ∀ q, b.testBit q = true → q % 4 = j) (hl : l % 4 ≠ (i + j) % 4) :
    clCount a b n l = 0
```

`BinaryField.clCount_le_fifteen` (theorem, [line 208](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L208))

> Below bit 60, a coefficient count with one operand confined to a residue class is at
> most 15.

```lean
theorem clCount_le_fifteen {a b i l : ℕ} (hi : i < 4)
    (ha : ∀ p, a.testBit p = true → p % 4 = i) (hl : l ≤ 59) : clCount a b 64 l ≤ 15
```

`BinaryField.testBit_mul_eq_testBit_carryLessMulNat` (theorem, [line 218](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L218))

> On a bit in the residue class `i + j`, the integer product of operands confined to the
> residue classes `i` and `j` agrees with their carry-less product.

```lean
theorem testBit_mul_eq_testBit_carryLessMulNat {a b i j k : ℕ} (hi : i < 4)
    (ha : ∀ p, a.testBit p = true → p % 4 = i) (hb : ∀ q, b.testBit q = true → q % 4 = j)
    (ha' : a < 2 ^ 64) (hb' : b < 2 ^ 64) (hk : k < 64) (hkr : k % 4 = (i + j) % 4) :
    (a * b).testBit k = (carryLessMulNat a b 64).testBit k
```

`BinaryField.testBit_carryLessMulNat_holeMask_eq_false` (theorem, [line 236](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L236))

> The carry-less product of masked operands has no bits off the residue class of the
> sum of the masks.

```lean
theorem testBit_carryLessMulNat_holeMask_eq_false (X Y n k i j : ℕ) (hi : i < 4) (hj : j < 4)
    (h : (i + j) % 4 ≠ k % 4) :
    (carryLessMulNat (X &&& holeMask i) (Y &&& holeMask j) n).testBit k = false
```

`BinaryField.testBit_mul_holeMask` (theorem, [line 243](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L243))

```lean
theorem testBit_mul_holeMask (X Y k i j : ℕ) (hi : i < 4) (hj : j < 4) (hk : k < 64)
    (h : (i + j) % 4 = k % 4) :
    ((X &&& holeMask i) * (Y &&& holeMask j)).testBit k =
      (carryLessMulNat (X &&& holeMask i) (Y &&& holeMask j) 64).testBit k
```

> ### `bmul64`

`BinaryField.toNat_hole0` (theorem, [line 256](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L256))

```lean
theorem toNat_hole0 : (0x1111111111111111 : UInt64).toNat = holeMask 0
```

`BinaryField.toNat_hole1` (theorem, [line 257](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L257))

```lean
theorem toNat_hole1 : (0x2222222222222222 : UInt64).toNat = holeMask 1
```

`BinaryField.toNat_hole2` (theorem, [line 258](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L258))

```lean
theorem toNat_hole2 : (0x4444444444444444 : UInt64).toNat = holeMask 2
```

`BinaryField.toNat_hole3` (theorem, [line 259](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L259))

```lean
theorem toNat_hole3 : (0x8888888888888888 : UInt64).toNat = holeMask 3
```

`BinaryField.toNat_bmul64` (theorem, [line 262](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L262))

> `bmul64 x y` is the low 64 bits of the carry-less product of `x` and `y`.

```lean
theorem toNat_bmul64 (x y : UInt64) :
    (bmul64 x y).toNat = carryLessMulNat x.toNat y.toNat 64 % 2 ^ 64
```

> ### `rev64`

`BinaryField.SwapMask` (definition, [line 290](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L290))

> The conditions under which `swapBits · k m` moves bit `n ^^^ k` of a word to bit `n`,
> for every `n < 64`: a bit of `m` marks the lower bit of a swapped pair.

```lean
def SwapMask (k m : ℕ) : Prop
```

`BinaryField.testBit_swapBits` (theorem, [line 300](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L300))

> One stage of a bit-reversal network: bit `n` of `swapBits x k m` is bit `n ^^^ k` of `x`.

```lean
theorem testBit_swapBits (x k m : UInt64) (hk : k.toNat < 64) (hm : SwapMask k.toNat m.toNat)
    {n : ℕ} (hn : n < 64) :
    (swapBits x k m).toNat.testBit n = x.toNat.testBit (n ^^^ k.toNat)
```

`BinaryField.testBit_swapHalves` (theorem, [line 323](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L323))

> The last stage of `rev64` exchanges the two 32-bit halves.

```lean
theorem testBit_swapHalves (x : UInt64) {n : ℕ} (hn : n < 64) :
    ((x >>> 32) ||| (x <<< 32)).toNat.testBit n = x.toNat.testBit (n ^^^ 32)
```

`BinaryField.testBit_rev64` (theorem, [line 342](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L342))

> `rev64` reverses the bits of a word.

```lean
theorem testBit_rev64 (x : UInt64) {n : ℕ} (hn : n < 64) :
    (rev64 x).toNat.testBit n = x.toNat.testBit (63 - n)
```

`BinaryField.rev64_xor` (theorem, [line 362](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L362))

> `rev64` is linear over exclusive-or.

```lean
theorem rev64_xor (x y : UInt64) : rev64 (x ^^^ y) = rev64 x ^^^ rev64 y
```

> ### `bmul64Hi`

`BinaryField.clCount_rev64` (theorem, [line 373](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L373))

> The coefficient counts of the reversed words are the reflected counts.

```lean
theorem clCount_rev64 (x y : UInt64) {k : ℕ} (hk : k < 64) :
    clCount (rev64 x).toNat (rev64 y).toNat 64 k = clCount x.toNat y.toNat 64 (126 - k)
```

`BinaryField.testBit_carryLessMulNat_of_le` (theorem, [line 387](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L387))

> A product of 64-bit operands has no bit at or above 127.

```lean
theorem testBit_carryLessMulNat_of_le {a b k : ℕ} (hb : b < 2 ^ 64) (hk : 127 ≤ k) :
    (carryLessMulNat a b 64).testBit k = false
```

`BinaryField.toNat_bmul64Hi` (theorem, [line 397](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L397))

> `bmul64Hi (rev64 x) (rev64 y)` is the high 64 bits of the carry-less product of `x` and
> `y`.

```lean
theorem toNat_bmul64Hi (x y : UInt64) :
    (bmul64Hi (rev64 x) (rev64 y)).toNat = carryLessMulNat x.toNat y.toNat 64 >>> 64
```

> ### Reading the low word of a natural number

`BinaryField.lowWord_eq` (theorem, [line 413](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L413))

> `lowWord` agrees with `Nat.toUInt64`, whatever the platform's word size.

```lean
theorem lowWord_eq (n : ℕ) : lowWord n = n.toUInt64
```

> ### Bit maps

> ### `spread32`

`BinaryField.testBit_spread32` (theorem, [line 502](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L502))

> `spread32` moves bit `i` of the low half to bit `2 i` and clears the odd bits.

```lean
theorem testBit_spread32 (x : UInt64) {n : ℕ} (hn : n < 64) :
    (spread32 x).toNat.testBit n = (decide (n % 2 = 0) && x.toNat.testBit (n / 2))
```

`BinaryField.testBit_spread32'` (theorem, [line 520](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean#L520))

> `spread32` on all bit positions.

```lean
theorem testBit_spread32' (x : UInt64) (n : ℕ) :
    (spread32 x).toNat.testBit n =
      (decide (n < 64) && decide (n % 2 = 0) && x.toNat.testBit (n / 2))
```

## Depends on

- [Carry-less multiplication of natural numbers](carrylessnat.md)
- [64-bit carry-less word kernels: runtime definitions (zero-import)](worddefs.md)

## Sources

- [CompPoly/Fields/Binary/Common/Word.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/Word.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Binary.Common.Word.json)
