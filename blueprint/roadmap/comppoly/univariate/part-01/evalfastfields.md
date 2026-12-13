---
catalog: module
lean: Goldilocks.Fast.evalStep, Goldilocks.Fast.evalLazyRange, Goldilocks.Fast.evalLazyRange_eq, Montgomery.Native32.Eval.step, Montgomery.Native32.Eval.step_nat, KoalaBear.Fast.evalStep, KoalaBear.Fast.evalLazyRange, KoalaBear.Fast.evalLazyRange_eq, BN254.Fast.evalProduct, BN254.Fast.evalStep, BN254.Fast.evalScalarLoop, BN254.Fast.evalScalarRange, BN254.Fast.evalLazyRange, BN254.Fast.evalLazyRange_eq
statement: formalized
proof: formalized
---

# Lazy arithmetic for parallel polynomial evaluation

`CompPoly.Univariate.EvalFastFields`, in [CompPoly/Univariate/EvalFastFields.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean), by Gregor Mitscha-Baude.

`Goldilocks.Fast.evalStep` (definition, [line 24](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L24))

> Multiply a redundant accumulator by the point and add a canonical coefficient.

```lean
def evalStep (x : Field) (a : Field) (acc : UInt64) : UInt64
```

`Goldilocks.Fast.evalLazyRange` (definition, [line 31](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L31))

> Normalize once, after evaluating the entire leaf.

```lean
def evalLazyRange (p : Array Field) (x : Field) (lo hi : Nat) : Field
```

`Goldilocks.Fast.evalLazyRange_eq` (theorem, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L46))

> Lazy leaves represent the same field value as canonical Horner evaluation.

```lean
theorem evalLazyRange_eq (p : Array Field) (x : Field) (lo hi : Nat) :
    evalLazyRange p x lo hi = CompPoly.CPolynomial.evalRange p x lo hi
```

`Montgomery.Native32.Eval.step` (definition, [line 71](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L71))

> Bounded redundant Montgomery multiply-add on native words.

```lean
def step (p twice : UInt64) (ni : UInt32) (x a acc : UInt32) : UInt32
```

`Montgomery.Native32.Eval.step_nat` (theorem, [line 79](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L79))

> The native multiply-add agrees with its natural-number formula.

```lean
theorem step_nat (p twice : UInt64) (ni x a acc : UInt32)
    (hp : 0 < p.toNat) (hsmall : p.toNat < 2^31)
    (htwice : twice.toNat = 2 * p.toNat) (hx : x.toNat < p.toNat) (ha : a.toNat < p.toNat) :
    let u := reduceNatQuotient (2^32) p.toNat ni.toNat (acc.toNat * x.toNat)
    (step p twice ni x a acc).toNat = if u + a.toNat < 2 * p.toNat then
      u + a.toNat else u + a.toNat - p.toNat
```

`KoalaBear.Fast.evalStep` (definition, [line 132](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L132))

> One Horner step with the accumulator below twice the modulus.

```lean
def evalStep (x a : Field) (acc : UInt32) : UInt32
```

`KoalaBear.Fast.evalLazyRange` (definition, [line 206](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L206))

> Lazy KoalaBear leaf: one range correction per step and one final normalization.

```lean
def evalLazyRange (p : Array Field) (x : Field) (lo hi : Nat) : Field
```

`KoalaBear.Fast.evalLazyRange_eq` (theorem, [line 214](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L214))

> Lazy evaluation agrees with canonical Horner evaluation.

```lean
theorem evalLazyRange_eq (p : Array Field) (x : Field) (lo hi : Nat) :
    evalLazyRange p x lo hi = CompPoly.CPolynomial.evalRange p x lo hi
```

`BN254.Fast.evalProduct` (definition, [line 235](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L235))

> Four Montgomery rounds without final normalization. The point stays canonical.

```lean
def evalProduct (x : ScalarField) (acc : Limbs4) : Limbs4
```

`BN254.Fast.evalStep` (definition, [line 241](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L241))

> The product is below `2p`; adding a canonical coefficient stays below `3p < 2^256`.

```lean
def evalStep (x a : ScalarField) (acc : Limbs4) : Limbs4
```

`BN254.Fast.evalScalarLoop` (definition, [line 355](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L355))

> Horner loop with machine-word indices and scalar accumulator arguments.
> Keep the modulus as parameters and this function out of line: embedding constant modulus
> limbs prevents clang from recognizing some widening products in the Montgomery reduction.

```lean
def evalScalarLoop (q : Limbs4) (ni : UInt64) (p : Array ScalarField) (x : ScalarField)
    (stop : USize)
    (i : USize) (hi : i.toNat ≤ p.size) (a0 a1 a2 a3 : UInt64) : Limbs4
```

`BN254.Fast.evalScalarRange` (definition, [line 381](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L381))

> Use native indices when the range fits a machine word.

```lean
def evalScalarRange (p : Array ScalarField) (x : ScalarField) (lo hi : Nat) : Limbs4
```

`BN254.Fast.evalLazyRange` (definition, [line 467](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L467))

> Normalize only at the leaf boundary, using at most two subtractions.

```lean
def evalLazyRange (p : Array ScalarField) (x : ScalarField) (lo hi : Nat) : ScalarField
```

`BN254.Fast.evalLazyRange_eq` (theorem, [line 476](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean#L476))

> Lazy evaluation agrees with canonical Horner evaluation.

```lean
theorem evalLazyRange_eq (p : Array ScalarField) (x : ScalarField) (lo hi : Nat) :
    evalLazyRange p x lo hi = CompPoly.CPolynomial.evalRange p x lo hi
```

## Depends on

- [Fast BN254 Scalar Field](../../fields/bn254/fast.md)
- [Fast Goldilocks Field](../../fields/goldilocks/fast.md)
- [Fast KoalaBear Field](../../fields/koalabear/fast.md)
- [Parallel evaluation at one point](evalfast.md)

## Sources

- [CompPoly/Univariate/EvalFastFields.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/EvalFastFields.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Univariate.EvalFastFields.json)
