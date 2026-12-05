---
catalog: module
lean: BinaryField.bmul64, BinaryField.swapBits, BinaryField.rev64, BinaryField.bmul64Hi, BinaryField.spread32, BinaryField.lowWord
statement: formalized
proof: formalized
---

# 64-bit carry-less word kernels: runtime definitions (zero-import)

`CompPoly.Fields.Binary.Common.WordDefs`, in [CompPoly/Fields/Binary/Common/WordDefs.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/WordDefs.lean), by Quang Dao.

> Carry-less arithmetic on `UInt64` words, shared by the binary fields that store their
> polynomial-basis coordinates in machine words. A word denotes a binary polynomial: bit `i` is
> the coefficient of `X^i`.
>
> `bmul64` returns the low 64 bits of a carry-less product from integer multiplications of
> operands with holes, the method of BearSSL's `ghash_ctmul64`. An operand masked to every fourth
> bit has room for the carries of a product, so the integer product of two masked operands holds
> the parity of each carry-less coefficient in the bits that the result mask keeps. The high 64
> bits of a product are the low bits of the product of the bit-reversed operands, reversed again
> and shifted right by one (`bmul64Hi`). The carry-less square of a word moves bit `i` to bit
> `2 i`, so `spread32` computes it without a multiplication, one 32-bit half at a time.
>
> `CompPoly.Fields.Binary.Common.Word` proves these kernels correct. This module has no
> imports, so a native executable can link the kernels without compiling Mathlib to C.
>
> ## Main definitions
>
> * `BinaryField.bmul64` — the low 64 bits of a carry-less product.
> * `BinaryField.rev64` — bit reversal of a word.
> * `BinaryField.bmul64Hi` — the high 64 bits of a carry-less product, from reversed operands.
> * `BinaryField.spread32` — the carry-less square of the low 32 bits of a word.
> * `BinaryField.lowWord` — the low 64 bits of a natural number.
>
> ## References
>
> * Pornin, T., BearSSL, `src/hash/ghash_ctmul64.c`. https://bearssl.org/

`BinaryField.bmul64` (definition, [line 70](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/WordDefs.lean#L70))

> The low 64 bits of the carry-less product of two words, from sixteen integer
> multiplications of operands masked to every fourth bit.

```lean
def bmul64 (x y : UInt64) : UInt64
```

`BinaryField.swapBits` (definition, [line 94](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/WordDefs.lean#L94))

> Exchange each bit selected by `m` with the bit `k` places above it. The result is a
> permutation of `x` only when every bit moves: each bit is either selected by `m` and moves
> up by `k`, or lies `k` places above a selected bit and moves down (`BinaryField.SwapMask`).
> Other masks lose bits; for example `swapBits 1 1 0 = 0`. Every mask in `rev64` has this
> property.

```lean
def swapBits (x k m : UInt64) : UInt64
```

`BinaryField.rev64` (definition, [line 98](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/WordDefs.lean#L98))

> Reverse the 64 bits of a word: bit `i` of the result is bit `63 - i` of `x`.

```lean
def rev64 (x : UInt64) : UInt64
```

`BinaryField.bmul64Hi` (definition, [line 108](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/WordDefs.lean#L108))

> The high 64 bits of the carry-less product of `x` and `y`, given their bit reversals
> `xr` and `yr`.

```lean
def bmul64Hi (xr yr : UInt64) : UInt64
```

`BinaryField.spread32` (definition, [line 114](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/WordDefs.lean#L114))

> Spread the low 32 bits of a word to the even positions: bit `i` moves to bit `2 i`, and
> the odd bits are zero. Each stage moves the upper half of every block up by half the block
> size.

```lean
def spread32 (x : UInt64) : UInt64
```

`BinaryField.lowWord` (definition, [line 128](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/WordDefs.lean#L128))

> The low 64 bits of `n`. When `n < 2 ^ 64` on a 64-bit platform it reads them through
> `Nat.toUSize`, and otherwise through `Nat.toUInt64`. The guard matters: without GMP, the
> runtime asserts that a large natural number passed to `Nat.toUSize` fits in a machine word.
> With GMP, `Nat.toUInt64` on a natural number in `[2 ^ 63, 2 ^ 64)` builds temporary big
> integers, while `Nat.toUSize` reads the word directly. `BinaryField.lowWord_eq` proves that
> `lowWord` equals `Nat.toUInt64`.

```lean
def lowWord (n : Nat) : UInt64
```

## Depends on

Its statements use no other CompPoly module's declarations.

## Sources

- [CompPoly/Fields/Binary/Common/WordDefs.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/Common/WordDefs.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Binary.Common.WordDefs.json)
