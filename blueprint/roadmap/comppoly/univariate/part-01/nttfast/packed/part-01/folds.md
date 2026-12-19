---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.getD_map_encode, CompPoly.CPolynomial.NTTFast.Packed.foldl_encode, CompPoly.CPolynomial.NTTFast.Packed.foldl_invariant
statement: formalized
proof: formalized
---

# Representation-preserving packed folds

`CompPoly.Univariate.NTTFast.Packed.Folds`, in [CompPoly/Univariate/NTTFast/Packed/Folds.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Folds.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.getD_map_encode` (theorem, [line 21](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Folds.lean#L21))

> Reading a packed twiddle table agrees with packing the corresponding field table entry.

```lean
theorem getD_map_encode (tw : Array (Array (FastField p))) (stage : Nat) :
    (tw.map encode).getD stage ByteArray.empty = encode (tw.getD stage #[])
```

`CompPoly.CPolynomial.NTTFast.Packed.foldl_encode` (theorem, [line 29](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Folds.lean#L29))

> A fold transports through packing while its field-array invariant is preserved.

```lean
theorem foldl_encode (xs : List Nat)
    (inv : Array (FastField p) → Prop)
    (raw : ByteArray → Nat → ByteArray)
    (field : Array (FastField p) → Nat → Array (FastField p))
    (hf : ∀ i ∈ xs, ∀ a, inv a → raw (encode a) i = encode (field a i))
    (hp : ∀ i ∈ xs, ∀ a, inv a → inv (field a i))
    (a : Array (FastField p)) (ha : inv a) :
    xs.foldl raw (encode a) = encode (xs.foldl field a)
```

`CompPoly.CPolynomial.NTTFast.Packed.foldl_invariant` (theorem, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Folds.lean#L46))

> A sequential fold preserves any invariant maintained by each visited step.

```lean
theorem foldl_invariant (xs : List ι) (p : α → Prop) (f : α → ι → α)
    (hf : ∀ i ∈ xs, ∀ a, p a → p (f a i)) (a : α) (ha : p a) :
    p (xs.foldl f a)
```

## Depends on

- [Serialization of the 32-bit Montgomery carrier](../../../../../fields/montgomery/part-01/native32bytes.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Folds.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Folds.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Folds.json)
