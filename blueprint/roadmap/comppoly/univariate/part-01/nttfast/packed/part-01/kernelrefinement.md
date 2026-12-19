---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Native.step16_encode
statement: formalized
proof: formalized
---

# Refinement of packed arithmetic kernels to field-array kernels

`CompPoly.Univariate.NTTFast.Packed.KernelRefinement`, in [CompPoly/Univariate/NTTFast/Packed/KernelRefinement.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelRefinement.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.Native.step16_encode` (theorem, [line 23](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelRefinement.lean#L23))

> The vectorizable word kernel is exactly sixteen field butterflies.

```lean
theorem Native.step16_encode (th tl : Array (FastField p))
    (j j1 i0 i1 i2 i3 : USize) (a : Array (FastField p)) (h) :
    Native.step16 p (encode th) (encode tl) j j1 i0 i1 i2 i3 (encode a) h =
      encode (step16Field th tl j j1 i0 i1 i2 i3 a)
```

## Depends on

- [Serialization of the 32-bit Montgomery carrier](../../../../../fields/montgomery/part-01/native32bytes.md)
- [Field-level models of the packed scalar kernels (KernelModels)](kernelmodels.md)
- [Packed native-storage FFT kernels over 32-bit Montgomery fields](../part-02/native.md)

## Proof depends on

- [Packed Montgomery field arrays](fieldstorage.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/KernelRefinement.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelRefinement.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.KernelRefinement.json)
