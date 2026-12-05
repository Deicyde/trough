---
catalog: module
lean: BF64, BF64.toBitVec, BF64.ofBitVec, BF64.toBitVec_ofBitVec, BF64.ofBitVec_toBitVec, BF64.toBitVec_ofUInt64, BF64.toUInt64_ofBitVec, BF64.toBitVec_eq, BF64.toNat_toBitVec, BF64.toUInt64_injective, BF64.toBitVec_injective, BF64.ext, BF64.equivBitVec, BF64.toBitVec_zero, BF64.toBitVec_one, BF64.toUInt64_add, BF64.mul, BF64.mulFast, BF64.ofUInt64_mul, BF64.mul_eq_mulFast, BF64.toPolyBF64, BF64.toQuot, BF64.add_def, BF64.mul_def, BF64.toBitVec_mul, BF64.toUInt64_mul, BF64.toPolyBF64_zero, BF64.toQuot_zero, BF64.toPolyBF64_add, BF64.toQuot_add, BF64.toQuot_mul, BF64.toQuot_injective, BF64.toPolyBF64_one, BF64.toQuot_one, BF64.toQuot_inj, BF64.add_self, BF64.natCast, BF64.natCast_succ, BF64.npow, BF64.toQuot_npowGo, BF64.npowFast, BF64.npow_eq_npowFast, BF64.npow_def, BF64.toQuot_neg, BF64.toQuot_sub, BF64.npow_eq_npowRec, BF64.toQuot_npow, BF64.toQuot_natCast, BF64.powTwoPow, BF64.powTwoPowFast, BF64.ofUInt64_powTwoPow, BF64.powTwoPow_eq_powTwoPowFast, BF64.toQuot_powTwoPow, BF64.invItohTsujii, BF64.invFast, BF64.ofUInt64_inv, BF64.invItohTsujii_eq_invFast, BF64.toQuot_invItohTsujii, BF64.toQuot_eq_zero_iff, BF64.exists_pair_ne, BF64.equivFin, BF64.nat_card_bf64, BF64.card_bf64, BF64.toQuot_surjective, BF64.mul_invItohTsujii, BF64.exists_mul_inv, BF64.inv_def, BF64.div_def, BF64.inv_zero_bf64, BF64.isField_bf64, BF64.zpow_def
statement: formalized
proof: formalized
---

# The computable `GF(2^64)` carrier

`CompPoly.Fields.Binary.BF64.Impl`, in [CompPoly/Fields/Binary/BF64/Impl.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean), by Nicolas Schleicher.

> An element stores a `UInt64` word whose bit `i` is the coefficient of `x^i`. Addition is `xor`,
> multiplication is a carry-less product followed by `reduce`, and inversion is the
> Itoh-Tsujii addition chain. The carrier maps into `AdjoinRoot basePoly` through
> `BF64.toQuot`, so Mathlib's field theory applies while the operations stay executable.
> The nominal carrier separates this polynomial presentation from raw words and binary towers.
> `ofBitVec` and `toBitVec` expose its coordinates; field numerals use characteristic-two casts.
> Finiteness is supplied as a proposition, with cardinality stated using `Nat.card`. Enumeration
> is an explicit proof-side choice and is never constructed during native module startup.
>
> ## Main definitions
>
> * `BF64` — the nominal carrier with `Add`, `Mul`, `Inv`, `CommRing` and `Field`.
> * `BF64.ofBitVec`, `BF64.toBitVec` — explicit maps to and from its 64-bit coordinates.
> * `BF64.ofUInt64`, `BF64.toUInt64` — the constructor and the stored machine word.
> * `BF64.toQuot` — the bridge into `BF64Quot`.
> * `BF64.powTwoPow` — repeated squaring, `a ^ (2 ^ k)`.
> * `BF64.invItohTsujii` — inversion by the Itoh-Tsujii addition chain.
>
> ## Main statements
>
> * `BF64.toQuot_add`, `BF64.toQuot_mul` — the bridge is a ring homomorphism.
> * `BF64.toQuot_injective`, `BF64.toQuot_surjective` — it is a bijection.
> * `BF64.mul_invItohTsujii` — the addition chain really inverts.
> * `BF64.nat_card_bf64` — `Nat.card BF64 = 2 ^ 64`.
> * `BF64.mul_eq_mulFast`, `BF64.powTwoPow_eq_powTwoPowFast`, `BF64.invItohTsujii_eq_invFast`,
>   `BF64.npow_eq_npowFast` — the `@[csimp]` lemmas that route compiled code to the word kernel.
>
> ## Implementation notes
>
> The algebraic instances are written out field-by-field rather than obtained from
> `Function.Injective.commRing`. That transport takes the bridge map as *data*, which makes
> the whole structure noncomputable and shadows the computable `Mul` and `Pow`; because
> `CompPoly.Extension.Ext.mul` reaches through the base field's `Field` instance, a
> noncomputable base field would take the extension in `BF64/Ext3.lean` down with it too.
> The `#guard` checks in `tests/CompPolyTests/Fields/Binary/BF64.lean` run the compiled
> arithmetic and so fail the build if this ever regresses.
>
> `Pow` is `BF64.npow`, which is `npowBinRec`, binary exponentiation, matching
> `CompPoly.Extension.Ext.instPowNat`. The linear `npowRec` would need `2 ^ 64`
> multiplications for a full-order exponent and is unusable in the kernel. Integer powers use
> `zpowRec` over `BF64.npow` for the same reason.
>
> The operations above are the specification, stated on bit vectors. Compiled code runs the
> word kernel of `CompPoly.Fields.Binary.BF64.Fast.Defs` instead. Each `@[csimp]` lemma
> replaces a specification operation by its kernel version. Each one precedes the first
> definition or instance that calls the operation, so the instances, `Ext2`, `Ext3` and every
> caller compile to the kernel. `CompPoly.Fields.Binary.BF64.Fast.Kernel` proves the kernel
> correct on natural numbers, and `BF64.toNat_reduce` connects that statement to `reduce`.

`BF64` (structure, [line 70](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L70))

> An element of `GF(2)[X] / (X^64 + X^4 + X^3 + X + 1)`, stored in a polynomial basis.

```lean
structure BF64 where
  /-- Construct a field element from its polynomial-basis word. -/
  ofUInt64 ::
  /-- The polynomial-basis word: bit `i` is the coefficient of `X^i`. -/
  toUInt64 : UInt64
  deriving DecidableEq, BEq
```

`BF64.toBitVec` (definition, [line 80](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L80))

> The polynomial-basis coordinates: bit `i` is the coefficient of `X^i`.

```lean
def toBitVec (a : BF64) : BitVec 64
```

`BF64.ofBitVec` (definition, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L83))

> Construct a field element from its polynomial-basis bits.

```lean
def ofBitVec (a : BitVec 64) : BF64
```

`BF64.toBitVec_ofBitVec` (theorem, [line 86](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L86))

> Reading the coordinates of a constructed element recovers the input word.

```lean
theorem toBitVec_ofBitVec (a : BitVec 64) : (ofBitVec a).toBitVec = a
```

`BF64.ofBitVec_toBitVec` (theorem, [line 89](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L89))

> Reconstructing an element from its coordinates recovers that element.

```lean
theorem ofBitVec_toBitVec (a : BF64) : ofBitVec a.toBitVec = a
```

`BF64.toBitVec_ofUInt64` (theorem, [line 92](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L92))

> The coordinates of an element built from a word are the bits of that word.

```lean
theorem toBitVec_ofUInt64 (u : UInt64) : (ofUInt64 u).toBitVec = u.toBitVec
```

`BF64.toUInt64_ofBitVec` (theorem, [line 95](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L95))

> The word of an element built from its coordinates.

```lean
theorem toUInt64_ofBitVec (a : BitVec 64) :
    (ofBitVec a).toUInt64 = UInt64.ofBitVec a
```

`BF64.toBitVec_eq` (theorem, [line 99](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L99))

> The coordinates are the bits of the stored word.

```lean
theorem toBitVec_eq (a : BF64) : a.toBitVec = a.toUInt64.toBitVec
```

`BF64.toNat_toBitVec` (theorem, [line 102](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L102))

> The coordinates and the stored word denote the same natural number.

```lean
theorem toNat_toBitVec (a : BF64) : a.toBitVec.toNat = a.toUInt64.toNat
```

`BF64.toUInt64_injective` (theorem, [line 105](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L105))

> The stored word uniquely determines a field element.

```lean
theorem toUInt64_injective : Function.Injective toUInt64
```

`BF64.toBitVec_injective` (theorem, [line 113](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L113))

> Polynomial-basis bits uniquely determine a field element.

```lean
theorem toBitVec_injective : Function.Injective toBitVec
```

`BF64.ext` (theorem, [line 117](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L117))

> Elements with equal polynomial-basis coordinates are equal.

```lean
theorem ext {a b : BF64} (h : a.toBitVec = b.toBitVec) : a = b
```

`BF64.equivBitVec` (definition, [line 121](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L121))

> The equivalence between field elements and their polynomial-basis coordinates.

```lean
def equivBitVec : BF64 ≃ BitVec 64
```

`BF64.toBitVec_zero` (theorem, [line 140](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L140))

> Zero has every polynomial-basis coefficient equal to zero.

```lean
theorem toBitVec_zero : (0 : BF64).toBitVec = 0#64
```

`BF64.toBitVec_one` (theorem, [line 143](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L143))

> One has only its constant coefficient equal to one.

```lean
theorem toBitVec_one : (1 : BF64).toBitVec = 1#64
```

`BF64.toUInt64_add` (theorem, [line 154](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L154))

> The stored word of a sum is the exclusive-or of the stored words.

```lean
theorem toUInt64_add (a b : BF64) : (a + b).toUInt64 = a.toUInt64 ^^^ b.toUInt64
```

`BF64.mul` (definition, [line 157](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L157))

> Multiply by reducing the carry-less product of the polynomial-basis words.

```lean
def mul (a b : BF64) : BF64
```

`BF64.mulFast` (definition, [line 162](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L162))

> Multiplication on the word kernel `BF64.Fast.mul`. Compiled code runs this in place of
> `mul`.

```lean
def mulFast (a b : BF64) : BF64
```

`BF64.ofUInt64_mul` (theorem, [line 165](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L165))

> The word kernel multiplies as the specification does.

```lean
theorem ofUInt64_mul (u v : UInt64) :
    ofUInt64 (Fast.mul u v) = mul (ofUInt64 u) (ofUInt64 v)
```

`BF64.mul_eq_mulFast` (theorem, [line 172](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L172))

```lean
theorem mul_eq_mulFast : @mul = @mulFast
```

`BF64.toPolyBF64` (definition, [line 179](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L179))

> The polynomial denoted by a carrier value.

```lean
noncomputable def toPolyBF64 (a : BF64) : Polynomial (ZMod 2)
```

`BF64.toQuot` (definition, [line 183](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L183))

> The bridge into the quotient.

```lean
noncomputable def toQuot (a : BF64) : BF64Quot
```

> ## Equation lemmas for the operations

`BF64.add_def` (theorem, [line 189](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L189))

> Addition unfolds to `xor`.

```lean
theorem add_def (a b : BF64) : a + b = ofBitVec (a.toBitVec ^^^ b.toBitVec)
```

`BF64.mul_def` (theorem, [line 192](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L192))

> Multiplication uses the named executable product.

```lean
theorem mul_def (a b : BF64) : a * b = mul a b
```

`BF64.toBitVec_mul` (theorem, [line 195](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L195))

> The product word is the reduced carry-less product of the input words.

```lean
theorem toBitVec_mul (a b : BF64) :
    (a * b).toBitVec = reduce (carryLessMul (w := 128) a.toBitVec b.toBitVec)
```

`BF64.toUInt64_mul` (theorem, [line 199](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L199))

> The stored word of a product is the word kernel's product.

```lean
theorem toUInt64_mul (a b : BF64) : (a * b).toUInt64 = Fast.mul a.toUInt64 b.toUInt64
```

> ## The bridge is a ring homomorphism

`BF64.toPolyBF64_zero` (theorem, [line 204](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L204))

```lean
theorem toPolyBF64_zero : toPolyBF64 0 = 0
```

`BF64.toQuot_zero` (theorem, [line 208](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L208))

```lean
theorem toQuot_zero : toQuot 0 = 0
```

`BF64.toPolyBF64_add` (theorem, [line 211](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L211))

```lean
theorem toPolyBF64_add (a b : BF64) :
    toPolyBF64 (a + b) = toPolyBF64 a + toPolyBF64 b
```

`BF64.toQuot_add` (theorem, [line 216](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L216))

```lean
theorem toQuot_add (a b : BF64) : toQuot (a + b) = toQuot a + toQuot b
```

`BF64.toQuot_mul` (theorem, [line 220](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L220))

> Multiplication agrees with the quotient's, because `reduce` computes the remainder.

```lean
theorem toQuot_mul (a b : BF64) : toQuot (a * b) = toQuot a * toQuot b
```

`BF64.toQuot_injective` (theorem, [line 231](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L231))

> Distinct carrier values denote distinct quotient elements.
>
> A difference of two carrier values has degree below 64, while the modulus has degree
> exactly 64, so the modulus can divide it only when it is zero.

```lean
theorem toQuot_injective : Function.Injective toQuot
```

> ## Algebraic structure
>
> Every law is discharged by pushing through the injective `toQuot` into the quotient,
> where it holds because `BF64Quot` is a commutative ring. The instances are
> built field-by-field rather than by `Function.Injective.commRing`, because that transport
> takes `toQuot` as data and would make the operations noncomputable.

`BF64.toPolyBF64_one` (theorem, [line 257](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L257))

```lean
theorem toPolyBF64_one : toPolyBF64 1 = 1
```

`BF64.toQuot_one` (theorem, [line 260](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L260))

```lean
theorem toQuot_one : toQuot 1 = 1
```

`BF64.toQuot_inj` (theorem, [line 263](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L263))

```lean
theorem toQuot_inj {a b : BF64} : toQuot a = toQuot b ↔ a = b
```

`BF64.add_self` (theorem, [line 267](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L267))

> Addition is self-cancelling: the field has characteristic two.

```lean
theorem add_self (a : BF64) : a + a = 0
```

> ### Scalar and power operations
>
> Scalar multiples use the additive recursion. Natural casts use parity, and integer casts
> use the corresponding natural cast and negation. Raw polynomial-basis words enter through
> `ofBitVec`, independently of numeral casting.

`BF64.natCast` (definition, [line 282](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L282))

> Cast a natural number by its parity in characteristic two.

```lean
def natCast (n : ℕ) : BF64
```

`BF64.natCast_succ` (theorem, [line 287](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L287))

> Casting a successor adds the multiplicative unit.

```lean
theorem natCast_succ (n : ℕ) : natCast (n + 1) = natCast n + 1
```

`BF64.npow` (definition, [line 295](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L295))

> Binary exponentiation, `a ^ n`. Compiled code runs `npowFast` instead.

```lean
def npow (a : BF64) (n : ℕ) : BF64
```

`BF64.toQuot_npowGo` (theorem, [line 313](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L313))

> The word kernel's binary exponentiation computes `acc * base ^ n`.

```lean
theorem toQuot_npowGo (acc base : UInt64) (n : ℕ) :
    toQuot (ofUInt64 (Fast.npowGo acc base n)) =
      toQuot (ofUInt64 acc) * toQuot (ofUInt64 base) ^ n
```

`BF64.npowFast` (definition, [line 334](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L334))

> Binary exponentiation on the word kernel `BF64.Fast.npow`. Compiled code runs this in
> place of `npow`.

```lean
def npowFast (a : BF64) (n : ℕ) : BF64
```

`BF64.npow_eq_npowFast` (theorem, [line 336](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L336))

```lean
theorem npow_eq_npowFast : @npow = @npowFast
```

`BF64.npow_def` (theorem, [line 344](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L344))

```lean
theorem npow_def (a : BF64) (n : ℕ) : a ^ n = npowBinRec n a
```

> ### The commutative-ring structure
>
> Every law is discharged by pushing through the injective `toQuot` into `BF64Quot`,
> where it holds because the quotient is a commutative ring. The instances are written out
> field-by-field rather than via `Function.Injective.commRing`: that transport takes `toQuot`
> as *data*, which would make the whole structure noncomputable and shadow the computable
> operations. This mirrors `CompPoly.Extension.Ext.instCommRing`.

`BF64.toQuot_neg` (theorem, [line 355](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L355))

```lean
theorem toQuot_neg (a : BF64) : toQuot (-a) = -toQuot a
```

`BF64.toQuot_sub` (theorem, [line 359](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L359))

```lean
theorem toQuot_sub (a b : BF64) : toQuot (a - b) = toQuot a - toQuot b
```

`BF64.npow_eq_npowRec` (theorem, [line 387](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L387))

> `npowBinRec` agrees with the linear `npowRec`, so the power can be reasoned about by
> ordinary recursion on the exponent while still *evaluating* by binary exponentiation.
> Mathlib's `npowBinRec_succ` needs a `Semigroup`, which is not available until `mul_assoc`
> below, so associativity is supplied here from the quotient.

```lean
theorem npow_eq_npowRec (a : BF64) (n : ℕ) : a ^ n = npowRec n a
```

`BF64.toQuot_npow` (theorem, [line 389](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L389))

```lean
theorem toQuot_npow (a : BF64) (n : ℕ) : toQuot (a ^ n) = toQuot a ^ n
```

`BF64.toQuot_natCast` (theorem, [line 396](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L396))

```lean
theorem toQuot_natCast (n : ℕ) : toQuot (n : BF64) = (n : BF64Quot)
```

> ### Inversion by Itoh-Tsujii
>
> Inversion uses the Itoh-Tsujii addition chain: `a⁻¹ = a^(2^64 - 2) = (a^(2^63 - 1))^2`,
> with `a^(2^k - 1)` built along `1, 2, 3, 6, 7, 14, 15, 30, 31, 62, 63`. This is an
> explicit algorithm rather than an existence proof, so the resulting inverse evaluates.
> `BF128Ghash.inv_itoh_tsujii` is the analogous chain at degree 128.

`BF64.powTwoPow` (definition, [line 433](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L433))

> Repeated squaring: `a ^ (2 ^ k)`.

```lean
def powTwoPow (a : BF64) (k : ℕ) : BF64
```

`BF64.powTwoPowFast` (definition, [line 440](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L440))

> Repeated squaring on the word kernel `BF64.Fast.powTwoPow`. Compiled code runs this in
> place of `powTwoPow`.

```lean
def powTwoPowFast (a : BF64) (k : ℕ) : BF64
```

`BF64.ofUInt64_powTwoPow` (theorem, [line 443](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L443))

> The word kernel's repeated squaring agrees with the specification's.

```lean
theorem ofUInt64_powTwoPow (u : UInt64) (k : ℕ) :
    ofUInt64 (Fast.powTwoPow u k) = powTwoPow (ofUInt64 u) k
```

`BF64.powTwoPow_eq_powTwoPowFast` (theorem, [line 449](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L449))

```lean
theorem powTwoPow_eq_powTwoPowFast : @powTwoPow = @powTwoPowFast
```

`BF64.toQuot_powTwoPow` (theorem, [line 453](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L453))

```lean
theorem toQuot_powTwoPow (a : BF64) (k : ℕ) :
    toQuot (powTwoPow a k) = toQuot a ^ (2 ^ k)
```

`BF64.invItohTsujii` (definition, [line 462](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L462))

> The multiplicative inverse, by the Itoh-Tsujii addition chain, with `0⁻¹ = 0`.

```lean
def invItohTsujii (a : BF64) : BF64
```

`BF64.invFast` (definition, [line 479](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L479))

> Inversion on the word kernel `BF64.Fast.inv`. Compiled code runs this in place of
> `invItohTsujii`.

```lean
def invFast (a : BF64) : BF64
```

`BF64.ofUInt64_inv` (theorem, [line 482](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L482))

> The word kernel inverts as the specification does.

```lean
theorem ofUInt64_inv (u : UInt64) : ofUInt64 (Fast.inv u) = invItohTsujii (ofUInt64 u)
```

`BF64.invItohTsujii_eq_invFast` (theorem, [line 492](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L492))

```lean
theorem invItohTsujii_eq_invFast : @invItohTsujii = @invFast
```

`BF64.toQuot_invItohTsujii` (theorem, [line 522](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L522))

> The Itoh-Tsujii chain computes `a ^ (2 ^ 64 - 2)`.

```lean
theorem toQuot_invItohTsujii (a : BF64) (h : a ≠ 0) :
    toQuot (invItohTsujii a) = toQuot a ^ (2 ^ 64 - 2)
```

> ### The field structure
>
> `BF64Quot` is a field because `basePoly` is irreducible, and `toQuot` is an
> injective ring homomorphism onto it, so the carrier is a field too. Following
> `CompPoly.Extension.Ext.instField`, the structure is assembled field-by-field so that every
> operation stays computable.

`BF64.toQuot_eq_zero_iff` (theorem, [line 578](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L578))

```lean
theorem toQuot_eq_zero_iff {a : BF64} : toQuot a = 0 ↔ a = 0
```

`BF64.exists_pair_ne` (theorem, [line 582](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L582))

```lean
theorem exists_pair_ne : ∃ x y : BF64, x ≠ y
```

`BF64.equivFin` (definition, [line 586](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L586))

> The carrier is in bijection with `Fin (2 ^ 64)`, by its underlying representation.

```lean
def equivFin : BF64 ≃ Fin (2 ^ 64)
```

`BF64.nat_card_bf64` (theorem, [line 595](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L595))

> `BF64` has `2 ^ 64` elements, independently of an enumeration.

```lean
theorem nat_card_bf64 : Nat.card BF64 = 2 ^ 64
```

`BF64.card_bf64` (theorem, [line 601](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L601))

> Any enumeration of `BF64` has `2 ^ 64` elements.

```lean
theorem card_bf64 [Fintype BF64] : Fintype.card BF64 = 2 ^ 64
```

`BF64.toQuot_surjective` (theorem, [line 605](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L605))

> The bridge is surjective: it is injective between finite types of equal cardinality.

```lean
theorem toQuot_surjective : Function.Surjective toQuot
```

`BF64.mul_invItohTsujii` (theorem, [line 610](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L610))

> The Itoh-Tsujii inverse really is a multiplicative inverse.

```lean
theorem mul_invItohTsujii {a : BF64} (h : a ≠ 0) : a * invItohTsujii a = 1
```

`BF64.exists_mul_inv` (theorem, [line 621](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L621))

> Every nonzero carrier value has a multiplicative inverse.

```lean
theorem exists_mul_inv {a : BF64} (h : a ≠ 0) : ∃ b : BF64, a * b = 1
```

`BF64.inv_def` (theorem, [line 630](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L630))

> Inversion unfolds to the Itoh-Tsujii chain.

```lean
theorem inv_def (a : BF64) : a⁻¹ = invItohTsujii a
```

`BF64.div_def` (theorem, [line 633](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L633))

> Division unfolds to multiplication by the Itoh-Tsujii inverse.

```lean
theorem div_def (a b : BF64) : a / b = a * invItohTsujii b
```

`BF64.inv_zero_bf64` (theorem, [line 635](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L635))

```lean
theorem inv_zero_bf64 : (0 : BF64)⁻¹ = 0
```

`BF64.isField_bf64` (theorem, [line 639](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L639))

> `BF64` satisfies `IsField`, the bundled-data-free form of the field axioms.

```lean
theorem isField_bf64 : IsField BF64
```

`BF64.zpow_def` (theorem, [line 668](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean#L668))

> Integer powers use the binary exponentiation `npow`, so compiled code runs
> `BF64.Fast.npow` for them too.

```lean
theorem zpow_def (a : BF64) (n : ℤ) : a ^ n = zpowRec (fun n a ↦ npow a n) n a
```

## Depends on

- [Reducing a carry-less product modulo the `GF(2^64)` modulus](reduce.md)

## Sources

- [CompPoly/Fields/Binary/BF64/Impl.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Impl.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Binary.BF64.Impl.json)
