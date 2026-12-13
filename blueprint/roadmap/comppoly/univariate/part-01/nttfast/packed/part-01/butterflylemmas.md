---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.difValue, CompPoly.CPolynomial.NTTFast.Packed.getD_butterflyDIFInner, CompPoly.CPolynomial.NTTFast.Packed.getD_butterflyDIFInner_left, CompPoly.CPolynomial.NTTFast.Packed.getD_butterflyDIFInner_right, CompPoly.CPolynomial.NTTFast.Packed.getD_butterflyDIFInner_outside
statement: formalized
proof: formalized
---

# Coordinate semantics of disjoint DIF butterflies

`CompPoly.Univariate.NTTFast.Packed.ButterflyLemmas`, in [CompPoly/Univariate/NTTFast/Packed/ButterflyLemmas.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ButterflyLemmas.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.difValue` (definition, [line 17](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ButterflyLemmas.lean#L17))

> Coordinate formula for a consecutive range of independent DIF butterflies.

```lean
def difValue [Field R] (tw : Array R) (j i0 i1 count : Nat) (a : Array R) (k : Nat) : R
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_butterflyDIFInner` (theorem, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ButterflyLemmas.lean#L54))

> An ordinary DIF inner loop has the pointwise formula for disjoint butterfly pairs.

```lean
theorem getD_butterflyDIFInner [Field R] (tw : Array R) (limit j i0 i1 : Nat) (a : Array R)
    (hs : i1 + (limit - j) ≤ a.size) (hsep : i0 + (limit - j) ≤ i1) (k : Nat) :
    (Plan.butterflyDIFInner tw limit j i0 i1 a).getD k 0 =
      difValue tw j i0 i1 (limit - j) a k
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_butterflyDIFInner_left` (theorem, [line 71](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ButterflyLemmas.lean#L71))

> A completed lower-half butterfly coordinate is the sum of its original pair.

```lean
theorem getD_butterflyDIFInner_left [Field R] (tw : Array R) (limit j i0 i1 : Nat)
    (a : Array R) (hs : i1 + (limit - j) ≤ a.size)
    (hsep : i0 + (limit - j) ≤ i1) (k : Nat)
    (hk : i0 ≤ k ∧ k < i0 + (limit - j)) :
    (Plan.butterflyDIFInner tw limit j i0 i1 a).getD k 0 =
      a.getD k 0 + a.getD (i1 + (k - i0)) 0
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_butterflyDIFInner_right` (theorem, [line 81](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ButterflyLemmas.lean#L81))

> A completed upper-half coordinate is the twiddle-scaled difference of its pair.

```lean
theorem getD_butterflyDIFInner_right [Field R] (tw : Array R) (limit j i0 i1 : Nat)
    (a : Array R) (hs : i1 + (limit - j) ≤ a.size)
    (hsep : i0 + (limit - j) ≤ i1) (k : Nat)
    (hk : i1 ≤ k ∧ k < i1 + (limit - j)) :
    (Plan.butterflyDIFInner tw limit j i0 i1 a).getD k 0 =
      tw.getD (j + (k - i1)) 0 * (a.getD (i0 + (k - i1)) 0 - a.getD k 0)
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_butterflyDIFInner_outside` (theorem, [line 92](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ButterflyLemmas.lean#L92))

> All coordinates outside the completed pair ranges are unchanged.

```lean
theorem getD_butterflyDIFInner_outside [Field R] (tw : Array R) (limit j i0 i1 : Nat)
    (a : Array R) (hs : i1 + (limit - j) ≤ a.size)
    (hsep : i0 + (limit - j) ≤ i1) (k : Nat)
    (hk0 : ¬(i0 ≤ k ∧ k < i0 + (limit - j)))
    (hk1 : ¬(i1 ≤ k ∧ k < i1 + (limit - j))) :
    (Plan.butterflyDIFInner tw limit j i0 i1 a).getD k 0 = a.getD k 0
```

## Depends on

- [Planned NTTFast multiplication](../../plan.md)

## Proof depends on

- [Basic NTTFast correctness facts](../../correctness/basic.md)
- [Pointwise equations for packed-kernel array models](arraylemmas.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/ButterflyLemmas.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ButterflyLemmas.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.ButterflyLemmas.json)
