---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Native.inner_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.inner16Loop_congr, CompPoly.CPolynomial.NTTFast.Packed.Native.inner16Loop_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.inner16_encode
statement: formalized
proof: formalized
---

# Packed scalar loop refinement

`CompPoly.Univariate.NTTFast.Packed.LoopRefinement`, in [CompPoly/Univariate/NTTFast/Packed/LoopRefinement.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LoopRefinement.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.Native.inner_encode` (theorem, [line 25](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LoopRefinement.lean#L25))

> The packed scalar radix-four tail agrees with the ordinary field-array loop.

```lean
theorem Native.inner_encode (th tl : Array (FastField p)) (q j i0 i1 i2 i3 : Nat)
    (a : Array (FastField p))
    (ha : (encode a).size < USize.size)
    (hth : (encode th).size < USize.size) (htl : (encode tl).size < USize.size)
    (hthi : 2 * q ≤ th.size) (htli : q ≤ tl.size)
    (hi : i0 + (q - j) ≤ a.size ∧ i1 + (q - j) ≤ a.size ∧
      i2 + (q - j) ≤ a.size ∧ i3 + (q - j) ≤ a.size) :
    Native.inner p (encode th) (encode tl) q j i0 i1 i2 i3 (encode a) =
      encode (Plan.butterflyDIFRadix4Inner th tl q j i0 i1 i2 i3 a)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.inner16Loop_congr` (theorem, [line 49](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LoopRefinement.lean#L49))

> The hoisted batch loop depends only on the buffer's value.

```lean
theorem Native.inner16Loop_congr {th tl : ByteArray} {n : Nat} {j j1 i0 i1 i2 i3 : USize}
    {b b' : ByteArray} (h) (e : b = b') :
    Native.inner16Loop p th tl n j j1 i0 i1 i2 i3 b h =
      Native.inner16Loop p th tl n j j1 i0 i1 i2 i3 b' (e ▸ h)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.inner16Loop_encode` (theorem, [line 57](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LoopRefinement.lean#L57))

> The hoisted batch loop executes `16 * n` cells.

```lean
theorem Native.inner16Loop_encode (th tl : Array (FastField p)) (q : Nat) :
    ∀ (n : Nat) (j j1 i0 i1 i2 i3 : USize) (a : Array (FastField p)) (h),
    j1.toNat = j.toNat + q → i3.toNat + 16 * n ≤ a.size → i0.toNat + 16 * n ≤ i1.toNat →
    i1.toNat + 16 * n ≤ i2.toNat → i2.toNat + 16 * n ≤ i3.toNat →
    Native.inner16Loop p (encode th) (encode tl) n j j1 i0 i1 i2 i3 (encode a) h =
      encode (quadCells th tl q j.toNat i0.toNat i1.toNat i2.toNat i3.toNat a (16 * n))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.inner16_encode` (theorem, [line 86](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LoopRefinement.lean#L86))

> Batched dispatch and the scalar tail together execute the ordinary inner loop.

```lean
theorem Native.inner16_encode (th tl : Array (FastField p)) (q j i0 i1 i2 i3 : Nat)
    (a : Array (FastField p))
    (ha : (encode a).size < USize.size)
    (hth : (encode th).size < USize.size) (htl : (encode tl).size < USize.size)
    (hthi : 2 * q ≤ th.size) (htli : q ≤ tl.size)
    (hs : i3 + (q - j) ≤ a.size) (h01 : i0 + (q - j) ≤ i1)
    (h12 : i1 + (q - j) ≤ i2) (h23 : i2 + (q - j) ≤ i3) :
    Native.inner16 p (encode th) (encode tl) q j i0 i1 i2 i3 (encode a) =
      encode (Plan.butterflyDIFRadix4Inner th tl q j i0 i1 i2 i3 a)
```

## Depends on

- [Serialization of the 32-bit Montgomery carrier](../../../../../fields/montgomery/part-01/native32bytes.md)
- [Packed native-storage FFT kernels over 32-bit Montgomery fields](native.md)
- [Explicit-length batches of independent radix-four cells](quadcells.md)

## Proof depends on

- [Mathematical refinement of sixteen-lane butterfly batches](../part-01/batchcorrectness.md)
- [Refinement of packed arithmetic kernels to field-array kernels](../part-01/kernelrefinement.md)
- [Specialization of abstract kernel expression graphs](kernelspecialization.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/LoopRefinement.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LoopRefinement.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.LoopRefinement.json)
