---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Expressions.leaf16Stages, CompPoly.CPolynomial.NTTFast.Packed.Expressions.leaf16Field_eq_stages, CompPoly.CPolynomial.NTTFast.Packed.Expressions.size_leaf16Stages
statement: formalized
proof: formalized
---

# Mathematical correctness of the fused final layers

`CompPoly.Univariate.NTTFast.Packed.KernelCorrectness`, in [CompPoly/Univariate/NTTFast/Packed/KernelCorrectness.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelCorrectness.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.leaf16Stages` (definition, [line 18](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelCorrectness.lean#L18))

> The four final DIF layers on one sixteen-coordinate block.

```lean
def leaf16Stages [Field R] (t3 t2 t1 : Array R) (a : Array R)
    (base : Nat) : Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.leaf16Field_eq_stages` (theorem, [line 25](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelCorrectness.lean#L25))

> The fused final-layer expression graph equals four ordinary DIF stages.

```lean
theorem leaf16Field_eq_stages [Field R] (t3 t2 t1 : Array R)
    (a : Array R) (i : USize) (hi : i.toNat + 16 ≤ a.size)
    (h3 : t3.getD 0 0 = 1) (h2 : t2.getD 0 0 = 1) (h1 : t1.getD 0 0 = 1) :
    leaf16Field t3 t2 t1 i a = leaf16Stages t3 t2 t1 a i.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.size_leaf16Stages` (theorem, [line 62](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelCorrectness.lean#L62))

> Local final layers preserve the working array's length.

```lean
theorem size_leaf16Stages [Field R] (t3 t2 t1 : Array R) (a : Array R)
    (base : Nat) : (leaf16Stages t3 t2 t1 a base).size = a.size
```

## Depends on

- [Field-level models of the packed scalar kernels (Expressions)](expressions.md)
- [Coordinate semantics of the four final DIF layers](../part-02/leaflayers.md)

## Proof depends on

- [Packed native-storage FFT kernels over 32-bit Montgomery fields](../part-02/native.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/KernelCorrectness.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelCorrectness.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.KernelCorrectness.json)
