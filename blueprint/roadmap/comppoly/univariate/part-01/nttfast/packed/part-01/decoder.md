---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.decodedFields, CompPoly.CPolynomial.NTTFast.Packed.Native.reverse_index, CompPoly.CPolynomial.NTTFast.Packed.Native.decode_encode
statement: formalized
proof: formalized
---

# Natural-order reads of a bit-reversed transform

`CompPoly.Univariate.NTTFast.Packed.Decoder`, in [CompPoly/Univariate/NTTFast/Packed/Decoder.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Decoder.lean), by Gregor Mitscha-Baude.

> `decodedFields` reads a bit-reversed array in natural order, optionally scaled; `Native.decode`
> computes it from packed words, for leaves too small for the fused final layers.

`CompPoly.CPolynomial.NTTFast.Packed.decodedFields` (definition, [line 27](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Decoder.lean#L27))

> The natural-order read of a bit-reversed array, optionally scaled.

```lean
def decodedFields (logN : Nat) (a : Array (FastField p))
    (factor : FastField p) (inverse : Bool) : Array (FastField p)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.reverse_index` (theorem, [line 35](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Decoder.lean#L35))

> The thirty-two-bit index calculation agrees with bit reversal on every bounded transform
> index.

```lean
theorem Native.reverse_index (logN i : Nat) (hlog : logN ≤ 32) (hi : i < 2 ^ logN) :
    (reverse32 i.toUInt32 >>> (32 - logN).toUInt32).toNat =
      NTT.Transform.bitRevNat logN i
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.decode_encode` (theorem, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Decoder.lean#L46))

> Ordinary packed output conversion computes exactly reversed indexing and optional scaling.

```lean
theorem Native.decode_encode (logN : Nat) (a : Array (FastField p))
    (factor : FastField p) (inverse : Bool) (hlog : logN ≤ 32)
    (hs : a.size = 2 ^ logN) (hu : (encode a).size < USize.size) :
    Native.decode p logN (encode a) factor.val inverse = decodedFields logN a factor inverse
```

## Depends on

- [Serialization of the 32-bit Montgomery carrier](../../../../../fields/montgomery/part-01/native32bytes.md)
- [Packed native-storage FFT kernels over 32-bit Montgomery fields](../part-02/native.md)

## Proof depends on

- [Packed Montgomery field arrays](fieldstorage.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Decoder.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Decoder.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Decoder.json)
