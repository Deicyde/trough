---
catalog: module
lean: BF128Ghash.Fast.FastBF128Ghash, BF128Ghash.Fast.FastBF128Ghash.zero, BF128Ghash.Fast.FastBF128Ghash.one, BF128Ghash.Fast.FastBF128Ghash.add, BF128Ghash.Fast.FastBF128Ghash.reduce, BF128Ghash.Fast.FastBF128Ghash.mul, BF128Ghash.Fast.FastBF128Ghash.square, BF128Ghash.Fast.FastBF128Ghash.powTwoPow, BF128Ghash.Fast.FastBF128Ghash.inv, BF128Ghash.Fast.FastBF128Ghash.npowGo, BF128Ghash.Fast.FastBF128Ghash.npow, BF128Ghash.Fast.FastBF128Ghash.ofNat, BF128Ghash.Fast.FastBF128Ghash.toNat
statement: formalized
proof: formalized
---

# Fast GHASH arithmetic: runtime definitions (zero-import)

`CompPoly.Fields.Binary.BF128Ghash.Fast.Defs`, in [CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean), by Quang Dao.

> The runtime definitions of the two-limb GHASH carrier `FastBF128Ghash`. An element of
> `GF(2)[X] / (X^128 + X^7 + X^2 + X + 1)` is stored in the polynomial basis of
> `ConcreteBF128Ghash`, split into two `UInt64` limbs: bit `i` of `lo` is the coefficient of
> `X^i`, and bit `i` of `hi` is the coefficient of `X^(64 + i)`.
>
> Multiplication is Karatsuba over the limbs. Each 64-by-64 carry-less product comes from the
> word kernels `BinaryField.bmul64` (low half) and `BinaryField.bmul64Hi` (high half) of
> `CompPoly.Fields.Binary.Common.WordDefs`. A product is reduced by folding its two high limbs
> with `X^128 = X^7 + X^2 + X + 1`. Squaring needs no multiplication: `BinaryField.spread32`
> spreads each 32-bit quarter of the limbs into one limb of the carry-less square, and `reduce`
> folds the result.
>
> `CompPoly.Fields.Binary.Common.Word` proves the word kernels correct, and
> `CompPoly.Fields.Binary.BF128Ghash.Fast.Kernel` proves that `mul` reduces the carry-less
> product. `CompPoly.Fields.Binary.BF128Ghash.Fast.Square` proves that `square` agrees with the
> carry-less square. `CompPoly.Fields.Binary.BF128Ghash.Arithmetic` proves that `mul` and `inv`
> agree with the specification (`ofFast_mul` and `ofFast_inv`), and
> `CompPoly.Fields.Binary.BF128Ghash.Fast.Basic` builds the field structure. This module imports
> only the zero-import `CompPoly.Fields.Binary.Common.WordDefs`, so a native executable can link
> the kernel without compiling Mathlib to C.
>
> ## References
>
> * Pornin, T., BearSSL, `src/hash/ghash_ctmul64.c`. https://bearssl.org/

> ## The two-limb carrier

`BF128Ghash.Fast.FastBF128Ghash` (structure, [line 82](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L82))

> An element of `GF(2)[X] / (X^128 + X^7 + X^2 + X + 1)` in the polynomial basis, as two
> limbs: `lo` holds the coefficients of `X^0` to `X^63`, and `hi` those of `X^64` to
> `X^127`.

```lean
structure FastBF128Ghash where
  /-- The coefficients of `X^0` to `X^63`. -/
  lo : UInt64
  /-- The coefficients of `X^64` to `X^127`. -/
  hi : UInt64
  deriving DecidableEq, Inhabited, Repr
```

`BF128Ghash.Fast.FastBF128Ghash.zero` (definition, [line 94](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L94))

> Zero.

```lean
def zero : FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.one` (definition, [line 97](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L97))

> One.

```lean
def one : FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.add` (definition, [line 100](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L100))

> Addition is limbwise exclusive-or.

```lean
def add (a b : FastBF128Ghash) : FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.reduce` (definition, [line 105](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L105))

> Reduce the 256-bit carry-less product `w0 + w1 X^64 + w2 X^128 + w3 X^192` modulo
> `X^128 + X^7 + X^2 + X + 1`. The limb `w3` folds into `w1` and `w2` through
> `X^192 = (X^7 + X^2 + X + 1) X^64`, and then `w2` folds into `w0` and `w1`.

```lean
def reduce (w0 w1 w2 w3 : UInt64) : FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.mul` (definition, [line 113](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L113))

> Multiplication: Karatsuba over the limbs, with each 64-by-64 product from `bmul64` and
> `bmul64Hi`, then `reduce`.

```lean
def mul (a b : FastBF128Ghash) : FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.square` (definition, [line 136](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L136))

> Squaring: spread each 32-bit quarter of the limbs into one limb of the carry-less square,
> then `reduce`.

```lean
def square (a : FastBF128Ghash) : FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.powTwoPow` (definition, [line 140](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L140))

> `a ^ (2 ^ k)`, by repeated squaring.

```lean
def powTwoPow (a : FastBF128Ghash) : Nat → FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.inv` (definition, [line 146](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L146))

> Inversion by the Itoh–Tsujii addition chain of `BF128Ghash.invItohTsujii`.
> Zero maps to zero, and a nonzero `a` maps to `a ^ (2 ^ 128 - 2)`.

```lean
def inv (a : FastBF128Ghash) : FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.npowGo` (definition, [line 164](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L164))

> `acc * base ^ n`, by binary exponentiation from the low bit of `n`.

```lean
def npowGo (acc base : FastBF128Ghash) (n : Nat) : FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.npow` (definition, [line 172](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L172))

> `a ^ n`, by binary exponentiation.

```lean
def npow (a : FastBF128Ghash) (n : Nat) : FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.ofNat` (definition, [line 175](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L175))

> Truncating constructor from `Nat`, low limb first.

```lean
def ofNat (n : Nat) : FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.toNat` (definition, [line 178](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean#L178))

> The polynomial-basis word of an element, as a natural number.

```lean
def toNat (v : FastBF128Ghash) : Nat
```

## Depends on

- [64-bit carry-less word kernels: runtime definitions (zero-import)](../../common-2/worddefs.md)

## Sources

- [CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Defs.lean)
- [Declaration ledger](../../../../../../sources/comppoly/CompPoly.Fields.Binary.BF128Ghash.Fast.Defs.json)
