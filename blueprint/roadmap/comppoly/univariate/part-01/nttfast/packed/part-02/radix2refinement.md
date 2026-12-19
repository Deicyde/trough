---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.butterflyDIFInner_succ, CompPoly.CPolynomial.NTTFast.Packed.butterflyDIFInner_split, CompPoly.CPolynomial.NTTFast.Packed.pair16Field, CompPoly.CPolynomial.NTTFast.Packed.Native.pair16_encode, CompPoly.CPolynomial.NTTFast.Packed.pair16Field_eq, CompPoly.CPolynomial.NTTFast.Packed.Native.pair16Loop_congr, CompPoly.CPolynomial.NTTFast.Packed.Native.pair16Loop_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.pairInner_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.pairs_encode
statement: formalized
proof: formalized
---

# Refinement of the packed radix-two loop

`CompPoly.Univariate.NTTFast.Packed.Radix2Refinement`, in [CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean), by Gregor Mitscha-Baude.

> `Native.pairs` runs `Plan.butterflyDIFInner` on packed words: sixteen-butterfly batches with
> `pair16`, then the scalar `pairInner`.

`CompPoly.CPolynomial.NTTFast.Packed.butterflyDIFInner_succ` (theorem, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean#L32))

> One step of the inner DIF loop.

```lean
theorem butterflyDIFInner_succ [Field R] (tw : Array R) (limit j i0 i1 : Nat) (a : Array R)
    (h : j < limit) :
    Plan.butterflyDIFInner tw limit j i0 i1 a =
      Plan.butterflyDIFInner tw limit (j + 1) (i0 + 1) (i1 + 1)
        ((a.set! i0 (a.getD i0 0 + a.getD i1 0)).set! i1
          (tw.getD j 0 * (a.getD i0 0 - a.getD i1 0)))
```

`CompPoly.CPolynomial.NTTFast.Packed.butterflyDIFInner_split` (theorem, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean#L42))

> An inner DIF loop runs its first `k` butterflies, then the rest.

```lean
theorem butterflyDIFInner_split [Field R] (tw : Array R) (limit : Nat) :
    ∀ (k j i0 i1 : Nat) (a : Array R), j + k ≤ limit →
      Plan.butterflyDIFInner tw limit j i0 i1 a =
        Plan.butterflyDIFInner tw limit (j + k) (i0 + k) (i1 + k)
          (Plan.butterflyDIFInner tw (j + k) j i0 i1 a)
```

`CompPoly.CPolynomial.NTTFast.Packed.pair16Field` (definition, [line 63](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean#L63))

> The field-array semantics of sixteen radix-two butterflies.

```lean
def pair16Field (w : Array F) (j i0 i1 : Nat) (a : Array F) : Array F
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pair16_encode` (theorem, [line 68](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean#L68))

> The radix-two word kernel is its field-array semantics.

```lean
theorem Native.pair16_encode (w a : Array F) (j i0 i1 : USize) (h) :
    Native.pair16 p (encode w) j i0 i1 (encode a) h =
      encode (pair16Field w j.toNat i0.toNat i1.toNat a)
```

`CompPoly.CPolynomial.NTTFast.Packed.pair16Field_eq` (theorem, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean#L83))

> Sixteen disjoint radix-two butterflies are sixteen steps of the inner DIF loop.

```lean
theorem pair16Field_eq (w a : Array F) (j i0 i1 : Nat) (h01 : i0 + 16 ≤ i1)
    (hs : i1 + 16 ≤ a.size) :
    pair16Field w j i0 i1 a = Plan.butterflyDIFInner w (j + 16) j i0 i1 a
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pair16Loop_congr` (theorem, [line 119](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean#L119))

> The hoisted batch loop depends only on the buffer's value.

```lean
theorem Native.pair16Loop_congr {w : ByteArray} {n : Nat} {j i0 i1 : USize} {b b' : ByteArray}
    (h) (e : b = b') :
    Native.pair16Loop p w n j i0 i1 b h = Native.pair16Loop p w n j i0 i1 b' (e ▸ h)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pair16Loop_encode` (theorem, [line 126](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean#L126))

> The batch loop runs `16 * n` butterflies of the inner DIF loop.

```lean
theorem Native.pair16Loop_encode (w : Array F) :
    ∀ (n : Nat) (j i0 i1 : USize) (a : Array F) (h), i0.toNat + 16 * n ≤ i1.toNat →
      i1.toNat + 16 * n ≤ a.size →
      Native.pair16Loop p (encode w) n j i0 i1 (encode a) h =
        encode (Plan.butterflyDIFInner w (j.toNat + 16 * n) j.toNat i0.toNat i1.toNat a)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pairInner_encode` (theorem, [line 151](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean#L151))

> The scalar radix-two loop agrees with the ordinary inner DIF loop.

```lean
theorem Native.pairInner_encode (w a : Array F) (q j i0 i1 : Nat)
    (ha : (encode a).size < USize.size) (hw : (encode w).size < USize.size) (hwi : q ≤ w.size)
    (hi : i0 + (q - j) ≤ a.size ∧ i1 + (q - j) ≤ a.size) :
    Native.pairInner p (encode w) q j i0 i1 (encode a) =
      encode (Plan.butterflyDIFInner w q j i0 i1 a)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pairs_encode` (theorem, [line 171](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean#L171))

> The packed radix-two loop agrees with the ordinary inner DIF loop.

```lean
theorem Native.pairs_encode (w a : Array F) (q j i0 i1 : Nat)
    (ha : (encode a).size < USize.size) (hw : (encode w).size < USize.size) (hwi : q ≤ w.size)
    (hj : j ≤ q) (hs : i1 + (q - j) ≤ a.size) (h01 : i0 + (q - j) ≤ i1) :
    Native.pairs p (encode w) q j i0 i1 (encode a) =
      encode (Plan.butterflyDIFInner w q j i0 i1 a)
```

## Depends on

- [Serialization of the 32-bit Montgomery carrier](../../../../../fields/montgomery/part-01/native32bytes.md)
- [Packed native-storage FFT kernels over 32-bit Montgomery fields](native.md)
- [Sixteen-word rows](rows.md)
- [Planned NTTFast multiplication](../../plan.md)

## Proof depends on

- [Coordinate semantics of disjoint DIF butterflies](../part-01/butterflylemmas.md)
- [Packed Montgomery field arrays](../part-01/fieldstorage.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix2Refinement.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Radix2Refinement.json)
