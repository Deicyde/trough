---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Native.fold_inner16_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.blocks16Loop_congr, CompPoly.CPolynomial.NTTFast.Packed.Native.blocks16Loop_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.blocks16Loop_encode_pass
statement: formalized
proof: formalized
---

# Packed radix-four pass refinement

`CompPoly.Univariate.NTTFast.Packed.PassRefinement`, in [CompPoly/Univariate/NTTFast/Packed/PassRefinement.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/PassRefinement.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.Native.fold_inner16_encode` (theorem, [line 23](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/PassRefinement.lean#L23))

> All vectorized blocks of one pass agree with the ordinary radix-four block loop.

```lean
theorem Native.fold_inner16_encode (th tl : Array (FastField p))
    (q blocks : Nat) (a : Array (FastField p))
    (ha : (encode a).size < USize.size)
    (hth : (encode th).size < USize.size) (htl : (encode tl).size < USize.size)
    (hthi : 2 * q ≤ th.size) (htli : q ≤ tl.size)
    (hbound : blocks * (4 * q) ≤ a.size) :
    (List.range blocks).foldl (fun acc block ↦
      Native.inner16 p (encode th) (encode tl) q 0 (block * (4 * q))
        (block * (4 * q) + q) (block * (4 * q) + 2 * q) (block * (4 * q) + 3 * q) acc)
      (encode a) =
      encode (Plan.butterflyDIFRadix4Blocks th tl (4 * q) q blocks 0 a)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.blocks16Loop_congr` (theorem, [line 52](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/PassRefinement.lean#L52))

> The checked block loop depends only on the buffer's value.

```lean
theorem Native.blocks16Loop_congr {th tl : ByteArray} {n : Nat} {q : USize} {count : Nat}
    {base : USize} {b b' : ByteArray} (h) (e : b = b') :
    Native.blocks16Loop p th tl n q count base b h =
      Native.blocks16Loop p th tl n q count base b' (e ▸ h)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.blocks16Loop_encode` (theorem, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/PassRefinement.lean#L60))

> The block loop checked once runs the ordinary radix-four blocks `block, …`.

```lean
theorem Native.blocks16Loop_encode (th tl : Array (FastField p)) (n : Nat) (q : USize)
    (hq : 16 * n = q.toNat) : ∀ (count block : Nat) (base : USize) (a : Array (FastField p)) (h),
    base.toNat = block * (4 * q.toNat) →
    Native.blocks16Loop p (encode th) (encode tl) n q count base (encode a) h =
      encode ((List.range' block count).foldl (fun acc blk ↦
        Plan.butterflyDIFRadix4Inner th tl q.toNat 0 (blk * (4 * q.toNat))
          (blk * (4 * q.toNat) + q.toNat) (blk * (4 * q.toNat) + 2 * q.toNat)
          (blk * (4 * q.toNat) + 3 * q.toNat) acc) a)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.blocks16Loop_encode_pass` (theorem, [line 97](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/PassRefinement.lean#L97))

> The block loop checked once runs a whole radix-four pass.

```lean
theorem Native.blocks16Loop_encode_pass (th tl : Array (FastField p)) (n : Nat) (q : USize)
    (hq : 16 * n = q.toNat) (blocks : Nat) (a : Array (FastField p)) (h) :
    Native.blocks16Loop p (encode th) (encode tl) n q blocks 0 (encode a) h =
      encode (Plan.butterflyDIFRadix4Blocks th tl (4 * q.toNat) q.toNat blocks 0 a)
```

## Depends on

- [Serialization of the 32-bit Montgomery carrier](../../../../../fields/montgomery/part-01/native32bytes.md)
- [Packed native-storage FFT kernels over 32-bit Montgomery fields](native.md)
- [Planned NTTFast multiplication](../../plan.md)

## Proof depends on

- [Radix-4 DIF NTTFast correctness](../../correctness/radix4dif.md)
- [Representation-preserving packed folds](../part-01/folds.md)
- [Packed scalar loop refinement](looprefinement.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/PassRefinement.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/PassRefinement.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.PassRefinement.json)
