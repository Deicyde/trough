---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Expressions.getD_step16Field, CompPoly.CPolynomial.NTTFast.Packed.Expressions.step16Field_eq_quadCells
statement: formalized
proof: formalized
---

# Mathematical refinement of sixteen-lane butterfly batches

`CompPoly.Univariate.NTTFast.Packed.BatchCorrectness`, in [CompPoly/Univariate/NTTFast/Packed/BatchCorrectness.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/BatchCorrectness.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.getD_step16Field` (theorem, [line 20](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/BatchCorrectness.lean#L20))

> The batched field kernel executes sixteen independent radix-four cells.

```lean
theorem getD_step16Field [Field R] (th tl : Array R) (q : Nat)
    (j j1 i0 i1 i2 i3 : USize) (a : Array R)
    (hj1 : j1.toNat = j.toNat + q) (hs : i3.toNat + 16 ≤ a.size)
    (h01 : i0.toNat + 16 ≤ i1.toNat) (h12 : i1.toNat + 16 ≤ i2.toNat)
    (h23 : i2.toNat + 16 ≤ i3.toNat) (k : Nat) :
    (step16Field th tl j j1 i0 i1 i2 i3 a).getD k 0 =
      quadValue th tl q j.toNat i0.toNat i1.toNat i2.toNat i3.toNat 16 a k
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.step16Field_eq_quadCells` (theorem, [line 80](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/BatchCorrectness.lean#L80))

> The batched expression graph equals the explicit-length scalar batch.

```lean
theorem step16Field_eq_quadCells [Field R] (th tl : Array R) (q : Nat)
    (j j1 i0 i1 i2 i3 : USize) (a : Array R)
    (hj1 : j1.toNat = j.toNat + q) (hs : i3.toNat + 16 ≤ a.size)
    (h01 : i0.toNat + 16 ≤ i1.toNat) (h12 : i1.toNat + 16 ≤ i2.toNat)
    (h23 : i2.toNat + 16 ≤ i3.toNat) :
    step16Field th tl j j1 i0 i1 i2 i3 a =
      quadCells th tl q j.toNat i0.toNat i1.toNat i2.toNat i3.toNat a 16
```

## Depends on

- [Field-level models of the packed scalar kernels (Expressions)](expressions.md)
- [Explicit-length batches of independent radix-four cells](../part-02/quadcells.md)

## Proof depends on

- [Packed native-storage FFT kernels over 32-bit Montgomery fields](../part-02/native.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/BatchCorrectness.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/BatchCorrectness.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.BatchCorrectness.json)
