---
catalog: module
lean: BF128Ghash.Fast.bmul64, BF128Ghash.Fast.swapBits, BF128Ghash.Fast.rev64, BF128Ghash.Fast.bmul64Hi, BF128Ghash.Fast.spread32, BF128Ghash.Fast.lowWord, BF128Ghash.Fast.holeMask, BF128Ghash.Fast.SwapMask, BF128Ghash.Fast.mul_mod_two_pow_eq_sum_clCount, BF128Ghash.Fast.holeMask_lt, BF128Ghash.Fast.testBit_holeMask, BF128Ghash.Fast.testBit_and_holeMask, BF128Ghash.Fast.and_holeMask_lt, BF128Ghash.Fast.xor_and_holeMask, BF128Ghash.Fast.clCount_eq_zero_of_mod, BF128Ghash.Fast.clCount_le_fifteen, BF128Ghash.Fast.testBit_mul_eq_testBit_carryLessMulNat, BF128Ghash.Fast.testBit_carryLessMulNat_holeMask_eq_false, BF128Ghash.Fast.testBit_mul_holeMask, BF128Ghash.Fast.toNat_hole0, BF128Ghash.Fast.toNat_hole1, BF128Ghash.Fast.toNat_hole2, BF128Ghash.Fast.toNat_hole3, BF128Ghash.Fast.toNat_bmul64, BF128Ghash.Fast.testBit_swapBits, BF128Ghash.Fast.testBit_swapHalves, BF128Ghash.Fast.testBit_rev64, BF128Ghash.Fast.rev64_xor, BF128Ghash.Fast.clCount_rev64, BF128Ghash.Fast.testBit_carryLessMulNat_of_le, BF128Ghash.Fast.toNat_bmul64Hi, BF128Ghash.Fast.lowWord_eq, BF128Ghash.Fast.testBit_spread32
statement: formalized
proof: formalized
---

# Deprecated names of the 64-bit carry-less kernels

`CompPoly.Fields.Binary.BF128Ghash.Fast.WordMul`, in [CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean), by Quang Dao.

> The 64-bit carry-less word kernels and their correctness proofs moved to the
> polynomial-free modules `CompPoly.Fields.Binary.Common.WordDefs` and
> `CompPoly.Fields.Binary.Common.Word`, in the namespace `BinaryField`, so that every binary
> field stored in machine words can share them. This module keeps the old
> `BF128Ghash.Fast` names as deprecated aliases. Import `CompPoly.Fields.Binary.Common.Word`
> and use the `BinaryField` names instead.

`BF128Ghash.Fast.bmul64` (alias, [line 25](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L25))

```lean
alias bmul64
```

`BF128Ghash.Fast.swapBits` (alias, [line 26](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L26))

```lean
alias swapBits
```

`BF128Ghash.Fast.rev64` (alias, [line 27](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L27))

```lean
alias rev64
```

`BF128Ghash.Fast.bmul64Hi` (alias, [line 28](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L28))

```lean
alias bmul64Hi
```

`BF128Ghash.Fast.spread32` (alias, [line 29](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L29))

```lean
alias spread32
```

`BF128Ghash.Fast.lowWord` (alias, [line 30](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L30))

```lean
alias lowWord
```

`BF128Ghash.Fast.holeMask` (alias, [line 31](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L31))

```lean
alias holeMask
```

`BF128Ghash.Fast.SwapMask` (alias, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L32))

```lean
alias SwapMask
```

`BF128Ghash.Fast.mul_mod_two_pow_eq_sum_clCount` (alias, [line 34](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L34))

```lean
alias mul_mod_two_pow_eq_sum_clCount
```

`BF128Ghash.Fast.holeMask_lt` (alias, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L36))

```lean
alias holeMask_lt
```

`BF128Ghash.Fast.testBit_holeMask` (alias, [line 37](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L37))

```lean
alias testBit_holeMask
```

`BF128Ghash.Fast.testBit_and_holeMask` (alias, [line 38](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L38))

```lean
alias testBit_and_holeMask
```

`BF128Ghash.Fast.and_holeMask_lt` (alias, [line 40](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L40))

```lean
alias and_holeMask_lt
```

`BF128Ghash.Fast.xor_and_holeMask` (alias, [line 41](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L41))

```lean
alias xor_and_holeMask
```

`BF128Ghash.Fast.clCount_eq_zero_of_mod` (alias, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L42))

```lean
alias clCount_eq_zero_of_mod
```

`BF128Ghash.Fast.clCount_le_fifteen` (alias, [line 44](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L44))

```lean
alias clCount_le_fifteen
```

`BF128Ghash.Fast.testBit_mul_eq_testBit_carryLessMulNat` (alias, [line 45](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L45))

```lean
alias testBit_mul_eq_testBit_carryLessMulNat
```

`BF128Ghash.Fast.testBit_carryLessMulNat_holeMask_eq_false` (alias, [line 47](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L47))

```lean
alias testBit_carryLessMulNat_holeMask_eq_false
```

`BF128Ghash.Fast.testBit_mul_holeMask` (alias, [line 49](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L49))

```lean
alias testBit_mul_holeMask
```

`BF128Ghash.Fast.toNat_hole0` (alias, [line 50](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L50))

```lean
alias toNat_hole0
```

`BF128Ghash.Fast.toNat_hole1` (alias, [line 51](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L51))

```lean
alias toNat_hole1
```

`BF128Ghash.Fast.toNat_hole2` (alias, [line 52](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L52))

```lean
alias toNat_hole2
```

`BF128Ghash.Fast.toNat_hole3` (alias, [line 53](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L53))

```lean
alias toNat_hole3
```

`BF128Ghash.Fast.toNat_bmul64` (alias, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L54))

```lean
alias toNat_bmul64
```

`BF128Ghash.Fast.testBit_swapBits` (alias, [line 55](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L55))

```lean
alias testBit_swapBits
```

`BF128Ghash.Fast.testBit_swapHalves` (alias, [line 56](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L56))

```lean
alias testBit_swapHalves
```

`BF128Ghash.Fast.testBit_rev64` (alias, [line 57](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L57))

```lean
alias testBit_rev64
```

`BF128Ghash.Fast.rev64_xor` (alias, [line 58](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L58))

```lean
alias rev64_xor
```

`BF128Ghash.Fast.clCount_rev64` (alias, [line 59](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L59))

```lean
alias clCount_rev64
```

`BF128Ghash.Fast.testBit_carryLessMulNat_of_le` (alias, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L60))

```lean
alias testBit_carryLessMulNat_of_le
```

`BF128Ghash.Fast.toNat_bmul64Hi` (alias, [line 62](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L62))

```lean
alias toNat_bmul64Hi
```

`BF128Ghash.Fast.lowWord_eq` (alias, [line 63](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L63))

```lean
alias lowWord_eq
```

`BF128Ghash.Fast.testBit_spread32` (alias, [line 64](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean#L64))

```lean
alias testBit_spread32
```

## Depends on

- [Correctness of the 64-bit carry-less word kernels](../../common-2/word.md)

## Sources

- [CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/WordMul.lean)
- [Declaration ledger](../../../../../../sources/comppoly/CompPoly.Fields.Binary.BF128Ghash.Fast.WordMul.json)
