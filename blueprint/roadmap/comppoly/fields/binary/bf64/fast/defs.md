---
catalog: module
lean: BF64.Fast.foldLo, BF64.Fast.foldHi, BF64.Fast.reduce, BF64.Fast.mul, BF64.Fast.square, BF64.Fast.powTwoPow, BF64.Fast.inv, BF64.Fast.npowGo, BF64.Fast.npow
statement: formalized
proof: formalized
---

# Fast `GF(2^64)` arithmetic: runtime definitions (zero-import)

`CompPoly.Fields.Binary.BF64.Fast.Defs`, in [CompPoly/Fields/Binary/BF64/Fast/Defs.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Defs.lean), by Quang Dao.

> The runtime kernel behind `BF64`. An element of `GF(2)[X] / (X^64 + X^4 + X^3 + X + 1)` is a
> `UInt64` word whose bit `i` is the coefficient of `X^i`.
>
> A product comes from the word kernels of `CompPoly.Fields.Binary.Common.WordDefs`:
> `BinaryField.bmul64` gives the low 64 bits of the carry-less product, and
> `BinaryField.bmul64Hi` of the bit-reversed operands gives the high 64 bits. `reduce` folds the
> high word `hi` twice with `X^64 = X^4 + X^3 + X + 1`. The first fold adds
> `foldLo hi = hi + hi X + hi X^3 + hi X^4` truncated to 64 bits, and leaves the four bits
> `foldHi hi` that this product carries above bit 63. The second fold adds `foldLo (foldHi hi)`,
> which fits in 64 bits. Squaring needs no multiplication: `BinaryField.spread32` spreads each
> 32-bit half of the word into one word of the carry-less square.
>
> `CompPoly.Fields.Binary.BF64.Fast.Kernel` proves the kernel correct, and
> `CompPoly.Fields.Binary.BF64.Impl` routes the compiled `BF64` operations through it with
> `@[csimp]` lemmas. This module imports only the zero-import
> `CompPoly.Fields.Binary.Common.WordDefs`, so a native executable can link the kernel without
> compiling Mathlib to C.

`BF64.Fast.foldLo` (definition, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Defs.lean#L39))

> The low 64 bits of the product of `h` with `X^4 + X^3 + X + 1`.

```lean
def foldLo (h : UInt64) : UInt64
```

`BF64.Fast.foldHi` (definition, [line 43](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Defs.lean#L43))

> The bits of the product of `h` with `X^4 + X^3 + X + 1` above bit 63, shifted down by 64.
> The result is below `2 ^ 4`.

```lean
def foldHi (h : UInt64) : UInt64
```

`BF64.Fast.reduce` (definition, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Defs.lean#L46))

> Reduce the 128-bit carry-less product `lo + hi X^64` modulo `X^64 + X^4 + X^3 + X + 1`.

```lean
def reduce (lo hi : UInt64) : UInt64
```

`BF64.Fast.mul` (definition, [line 49](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Defs.lean#L49))

> Multiplication: the low and high words of the carry-less product, then `reduce`.

```lean
def mul (a b : UInt64) : UInt64
```

`BF64.Fast.square` (definition, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Defs.lean#L54))

> Squaring: spread each 32-bit half of the word into one word of the carry-less square,
> then `reduce`.

```lean
def square (a : UInt64) : UInt64
```

`BF64.Fast.powTwoPow` (definition, [line 57](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Defs.lean#L57))

> `a ^ (2 ^ k)`, by repeated squaring.

```lean
def powTwoPow (a : UInt64) : Nat → UInt64
```

`BF64.Fast.inv` (definition, [line 63](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Defs.lean#L63))

> Inversion by the Itoh–Tsujii addition chain of `BF64.invItohTsujii`. Zero maps to zero,
> and a nonzero `a` maps to `a ^ (2 ^ 64 - 2)`.

```lean
def inv (a : UInt64) : UInt64
```

`BF64.Fast.npowGo` (definition, [line 79](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Defs.lean#L79))

> `acc * base ^ n`, by binary exponentiation from the low bit of `n`.

```lean
def npowGo (acc base : UInt64) (n : Nat) : UInt64
```

`BF64.Fast.npow` (definition, [line 87](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Defs.lean#L87))

> `a ^ n`, by binary exponentiation.

```lean
def npow (a : UInt64) (n : Nat) : UInt64
```

## Depends on

- [64-bit carry-less word kernels: runtime definitions (zero-import)](../../common-2/worddefs.md)

## Sources

- [CompPoly/Fields/Binary/BF64/Fast/Defs.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Fast/Defs.lean)
- [Declaration ledger](../../../../../../sources/comppoly/CompPoly.Fields.Binary.BF64.Fast.Defs.json)
