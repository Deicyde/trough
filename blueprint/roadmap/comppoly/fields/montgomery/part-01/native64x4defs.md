---
catalog: module
lean: Montgomery.Native64x4.mulHi, Montgomery.Native64x4.adc, Montgomery.Native64x4.sbb, Montgomery.Native64x4.mac, Montgomery.Native64x4.montM, Montgomery.Native64x4.Limbs4, Montgomery.Native64x4.Limbs4.zero, Montgomery.Native64x4.Limbs4.one, Montgomery.Native64x4.Limbs4.ofNat, Montgomery.Native64x4.Limbs4.toNat, Montgomery.Native64x4.addLimbs, Montgomery.Native64x4.subLimbs, Montgomery.Native64x4.condSub, Montgomery.Native64x4.add, Montgomery.Native64x4.sub, Montgomery.Native64x4.neg, Montgomery.Native64x4.State5, Montgomery.Native64x4.State6, Montgomery.Native64x4.State5.zero, Montgomery.Native64x4.State5.toLimbs4, Montgomery.Native64x4.State5.toNat, Montgomery.Native64x4.State6.toNat, Montgomery.Native64x4.mulAccum, Montgomery.Native64x4.mulReduce, Montgomery.Native64x4.mulRound, Montgomery.Native64x4.condSubWide, Montgomery.Native64x4.mulUnreduced, Montgomery.Native64x4.mul, Montgomery.Native64x4.macWords, Montgomery.Native64x4.squareCached, Montgomery.Native64x4.square, Montgomery.Native64x4.Scalar.add, Montgomery.Native64x4.Scalar.sub, Montgomery.Native64x4.Scalar.mul, Montgomery.Native64x4.Scalar.square
statement: formalized
proof: formalized
---

# Four-limb Montgomery arithmetic: runtime definitions (zero-import)

`CompPoly.Fields.Montgomery.Native64x4Defs`, in [CompPoly/Fields/Montgomery/Native64x4Defs.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean), by Georgios Raikos, Gregor Mitscha-Baude.

> The runtime definitions of the four-limb Montgomery arithmetic over 64-bit limbs; all
> correctness statements live in `CompPoly.Fields.Montgomery.Native64x4`, which imports this
> one.  Products widen through `mulHi` (four 32-bit partial products) and every word helper
> returns a pair the caller destructures, so nothing is boxed.
>
> This module deliberately has **zero imports**, for `precompileModules` consumers.

> ## Word helpers

`Montgomery.Native64x4.mulHi` (definition, [line 27](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L27))

> High word of the 64-bit product `a * b`, from four 32-bit partial products.

```lean
def mulHi (a b : UInt64) : UInt64
```

`Montgomery.Native64x4.adc` (definition, [line 40](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L40))

> Add-with-carry: the low word and the carry-out of `x + y + c`, for `c ≤ 1`.
> The two overflow flags cannot both be set; OR exposes the one-bit carry to code generation.

```lean
def adc (x y c : UInt64) : UInt64 × UInt64
```

`Montgomery.Native64x4.sbb` (definition, [line 47](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L47))

> Subtract-with-borrow: the low word and the borrow-out of `x - y - b`, for `b ≤ 1`.
> The two borrow flags cannot both be set; OR exposes the one-bit borrow to code generation.

```lean
def sbb (x y b : UInt64) : UInt64 × UInt64
```

`Montgomery.Native64x4.mac` (definition, [line 52](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L52))

> Multiply-accumulate: the low and high words of `t + a * b + c`.

```lean
def mac (t a b c : UInt64) : UInt64 × UInt64
```

`Montgomery.Native64x4.montM` (definition, [line 58](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L58))

> The Montgomery multiplier of a limb: `(s * negInv) mod 2 ^ 64`.

```lean
def montM (s negInv : UInt64) : UInt64
```

> ## Four-limb values

`Montgomery.Native64x4.Limbs4` (structure, [line 63](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L63))

> A 256-bit value as four little-endian 64-bit limbs.

```lean
structure Limbs4 where
  /-- Limb of weight `2 ^ 0`. -/
  l0 : UInt64
  /-- Limb of weight `2 ^ 64`. -/
  l1 : UInt64
  /-- Limb of weight `2 ^ 128`. -/
  l2 : UInt64
  /-- Limb of weight `2 ^ 192`. -/
  l3 : UInt64
deriving DecidableEq, Repr, Inhabited
```

`Montgomery.Native64x4.Limbs4.zero` (definition, [line 77](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L77))

> The zero value.

```lean
def zero : Limbs4
```

`Montgomery.Native64x4.Limbs4.one` (definition, [line 80](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L80))

> The value one.

```lean
def one : Limbs4
```

`Montgomery.Native64x4.Limbs4.ofNat` (definition, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L83))

> Split a natural number into four 64-bit limbs, discarding bits above `2 ^ 256`.

```lean
def ofNat (n : Nat) : Limbs4
```

`Montgomery.Native64x4.Limbs4.toNat` (definition, [line 87](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L87))

> The natural number represented by the limbs: `∑ lᵢ * 2 ^ (64 * i)`.

```lean
def toNat (x : Limbs4) : Nat
```

> ## Limbwise addition and subtraction
>
> Chains return flat words and a `Limbs4` is built only inside a branch: one bound before the
> branch is allocated whether or not that side runs.

`Montgomery.Native64x4.addLimbs` (definition, [line 98](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L98))

> Limbwise add-with-carry: the four sum limbs and the carry out of the top limb.

```lean
def addLimbs (a b : Limbs4) : UInt64 × UInt64 × UInt64 × UInt64 × UInt64
```

`Montgomery.Native64x4.subLimbs` (definition, [line 107](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L107))

> Limbwise subtract-with-borrow: the four difference limbs and the borrow out of the top
> limb.

```lean
def subLimbs (a b : Limbs4) : UInt64 × UInt64 × UInt64 × UInt64 × UInt64
```

> ## Conditional subtraction and field operations

`Montgomery.Native64x4.condSub` (definition, [line 117](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L117))

> Subtract the modulus once if the value is at least the modulus.

```lean
def condSub (q t : Limbs4) : Limbs4
```

`Montgomery.Native64x4.add` (definition, [line 124](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L124))

> Modular addition; a carry out of the top limb forces the (wrapping, exact) subtraction
> of the modulus. For canonical inputs and a modulus below `2 ^ 255`, the top carry is
> impossible, so the spare-bit branch omits its test.

```lean
def add (q a b : Limbs4) : Limbs4
```

`Montgomery.Native64x4.sub` (definition, [line 133](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L133))

> Modular subtraction: on a borrow, the modulus is added back.

```lean
def sub (q a b : Limbs4) : Limbs4
```

`Montgomery.Native64x4.neg` (definition, [line 141](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L141))

> Modular negation.

```lean
def neg (q a : Limbs4) : Limbs4
```

> ## CIOS multiplication

`Montgomery.Native64x4.State5` (structure, [line 146](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L146))

> The CIOS accumulator between rounds: four limbs plus one head limb.

```lean
structure State5 where
  /-- Limb of weight `2 ^ 0`. -/
  t0 : UInt64
  /-- Limb of weight `2 ^ 64`. -/
  t1 : UInt64
  /-- Limb of weight `2 ^ 128`. -/
  t2 : UInt64
  /-- Limb of weight `2 ^ 192`. -/
  t3 : UInt64
  /-- Head limb of weight `2 ^ 256`. -/
  t4 : UInt64
deriving DecidableEq, Repr, Inhabited
```

`Montgomery.Native64x4.State6` (structure, [line 160](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L160))

> The CIOS accumulator after the multiply half of a round: five limbs plus a carry limb.

```lean
structure State6 where
  /-- Limb of weight `2 ^ 0`. -/
  t0 : UInt64
  /-- Limb of weight `2 ^ 64`. -/
  t1 : UInt64
  /-- Limb of weight `2 ^ 128`. -/
  t2 : UInt64
  /-- Limb of weight `2 ^ 192`. -/
  t3 : UInt64
  /-- Limb of weight `2 ^ 256`. -/
  t4 : UInt64
  /-- Carry limb of weight `2 ^ 320`. -/
  t5 : UInt64
deriving DecidableEq, Repr, Inhabited
```

`Montgomery.Native64x4.State5.zero` (definition, [line 178](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L178))

> The zero accumulator.

```lean
def zero : State5
```

`Montgomery.Native64x4.State5.toLimbs4` (definition, [line 181](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L181))

> The four low limbs of the accumulator.

```lean
def toLimbs4 (t : State5) : Limbs4
```

`Montgomery.Native64x4.State5.toNat` (definition, [line 184](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L184))

> The natural number represented by the accumulator.

```lean
def toNat (t : State5) : Nat
```

`Montgomery.Native64x4.State6.toNat` (definition, [line 191](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L191))

> The natural number represented by the accumulator.

```lean
def toNat (t : State6) : Nat
```

`Montgomery.Native64x4.mulAccum` (definition, [line 198](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L198))

> The multiply half of a CIOS round, `t + a * bi`, keeping the carry out of the head limb.

```lean
def mulAccum (a : Limbs4) (bi : UInt64) (t : State5) : State6
```

`Montgomery.Native64x4.mulReduce` (definition, [line 208](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L208))

> The reduce half of a CIOS round: add `montM s.t0 negInv * q`, which cancels the low limb,
> and drop that limb; `negInv` must be `-q⁻¹ mod 2 ^ 64`.

```lean
def mulReduce (q : Limbs4) (negInv : UInt64) (s : State6) : State5
```

`Montgomery.Native64x4.mulRound` (definition, [line 219](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L219))

> One CIOS outer round: accumulate `a * bi` into the accumulator, then reduce away one
> limb.

```lean
def mulRound (q : Limbs4) (negInv : UInt64) (a : Limbs4) (bi : UInt64)
    (t : State5) : State5
```

`Montgomery.Native64x4.condSubWide` (definition, [line 225](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L225))

> `condSub` for an accumulator below `2 * q`; a set head limb forces the (wrapping, exact)
> subtraction of the modulus, and never happens for a modulus below `2 ^ 255`.

```lean
def condSubWide (q : Limbs4) (t : State5) : Limbs4
```

`Montgomery.Native64x4.mulUnreduced` (definition, [line 231](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L231))

> Four CIOS Montgomery rounds, retaining the carry limb and omitting normalization.

```lean
def mulUnreduced (q : Limbs4) (negInv : UInt64) (a b : Limbs4) : State5
```

`Montgomery.Native64x4.mul` (definition, [line 239](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L239))

> CIOS Montgomery multiplication followed by one conditional subtraction.

```lean
def mul (q : Limbs4) (negInv : UInt64) (a b : Limbs4) : Limbs4
```

`Montgomery.Native64x4.macWords` (definition, [line 243](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L243))

> Accumulate a precomputed low/high product, preserving the full carry word.

```lean
def macWords (t lo hi c : UInt64) : UInt64 × UInt64
```

`Montgomery.Native64x4.squareCached` (definition, [line 249](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L249))

> Montgomery square sharing the ten distinct limb products across CIOS rounds.

```lean
def squareCached (q : Limbs4) (negInv : UInt64) (a : Limbs4) : Limbs4
```

`Montgomery.Native64x4.square` (definition, [line 298](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L298))

> Montgomery squaring.

```lean
def square (q : Limbs4) (negInv : UInt64) (a : Limbs4) : Limbs4
```

> ## Scalar inputs for inlined hot loops

`Montgomery.Native64x4.Scalar.add` (definition, [line 308](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L308))

> Scalar-limb add. Inline the call and immediately destructure the result to eliminate
> intermediate limb objects. Inputs and output use Montgomery residues with the same
> preconditions as `Native64x4.add`.

```lean
def add (q0 q1 q2 q3 : UInt64)
    (a0 a1 a2 a3 b0 b1 b2 b3 : UInt64) :
    UInt64 × UInt64 × UInt64 × UInt64
```

`Montgomery.Native64x4.Scalar.sub` (definition, [line 317](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L317))

> Scalar-limb sub. Inline the call and immediately destructure the result to eliminate
> intermediate limb objects. Inputs and output use Montgomery residues with the same
> preconditions as `Native64x4.sub`.

```lean
def sub (q0 q1 q2 q3 : UInt64)
    (a0 a1 a2 a3 b0 b1 b2 b3 : UInt64) :
    UInt64 × UInt64 × UInt64 × UInt64
```

`Montgomery.Native64x4.Scalar.mul` (definition, [line 326](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L326))

> Scalar-limb mul. Inline the call and immediately destructure the result to eliminate
> intermediate limb objects. Inputs and output use Montgomery residues with the same
> preconditions as `Native64x4.mul`.

```lean
def mul (q0 q1 q2 q3 : UInt64) (negInv : UInt64)
    (a0 a1 a2 a3 b0 b1 b2 b3 : UInt64) :
    UInt64 × UInt64 × UInt64 × UInt64
```

`Montgomery.Native64x4.Scalar.square` (definition, [line 335](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean#L335))

> Scalar-limb square. Inline the call and immediately destructure the result to eliminate
> intermediate limb objects. Inputs and output use Montgomery residues with the same
> preconditions as `Native64x4.square`.

```lean
def square (q0 q1 q2 q3 : UInt64) (negInv : UInt64)
    (a0 a1 a2 a3 : UInt64) :
    UInt64 × UInt64 × UInt64 × UInt64
```

## Depends on

Its statements use no other CompPoly module's declarations.

## Sources

- [CompPoly/Fields/Montgomery/Native64x4Defs.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Montgomery/Native64x4Defs.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Montgomery.Native64x4Defs.json)
