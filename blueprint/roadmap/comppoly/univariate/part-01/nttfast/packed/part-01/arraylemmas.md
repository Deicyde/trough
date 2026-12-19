---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.getD_ofFn_bounded, CompPoly.CPolynomial.NTTFast.Packed.getD_setIfInBounds, CompPoly.CPolynomial.NTTFast.Packed.getD_extract, CompPoly.CPolynomial.NTTFast.Packed.array_eq_of_getD, CompPoly.CPolynomial.NTTFast.Packed.getD_toArray, CompPoly.CPolynomial.NTTFast.Packed.size_literal16
statement: formalized
proof: formalized
---

# Pointwise equations for packed-kernel array models

`CompPoly.Univariate.NTTFast.Packed.ArrayLemmas`, in [CompPoly/Univariate/NTTFast/Packed/ArrayLemmas.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/ArrayLemmas.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.getD_ofFn_bounded` (theorem, [line 16](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/ArrayLemmas.lean#L16))

> Reading an in-bounds tabulated coordinate returns its defining value.

```lean
theorem getD_ofFn_bounded (f : Fin n → α) (i : Nat) (hi : i < n) (d : α) :
    (Array.ofFn f).getD i d = f ⟨i, hi⟩
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_setIfInBounds` (theorem, [line 22](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/ArrayLemmas.lean#L22))

> A bounded update changes one coordinate, including when the queried coordinate is absent.

```lean
theorem getD_setIfInBounds (a : Array α) (i k : Nat) (x d : α) (hi : i < a.size) :
    (a.setIfInBounds i x).getD k d = if k = i then x else a.getD k d
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_extract` (theorem, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/ArrayLemmas.lean#L32))

> Reading within an extracted segment reads the corresponding original coordinate.

```lean
theorem getD_extract (a : Array α) (first count k : Nat) (d : α)
    (hs : first + count ≤ a.size) (hk : k < count) :
    (a.extract first (first + count)).getD k d = a.getD (first + k) d
```

`CompPoly.CPolynomial.NTTFast.Packed.array_eq_of_getD` (theorem, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/ArrayLemmas.lean#L39))

> Equal-length arrays are equal when all coordinates with the same default agree.

```lean
theorem array_eq_of_getD (a b : Array α) (d : α) (hs : a.size = b.size)
    (h : ∀ k, a.getD k d = b.getD k d) : a = b
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_toArray` (theorem, [line 48](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/ArrayLemmas.lean#L48))

> Reading a literal list-backed array uses ordinary list indexing.

```lean
theorem getD_toArray (xs : List α) (k : Nat) (d : α) :
    xs.toArray.getD k d = xs[k]?.getD d
```

`CompPoly.CPolynomial.NTTFast.Packed.size_literal16` (theorem, [line 53](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/ArrayLemmas.lean#L53))

> A sixteen-entry literal has sixteen coordinates, independently of its values.

```lean
theorem size_literal16 (x0 x1 x2 x3 x4 x5 x6 x7 x8 x9 x10 x11 x12 x13 x14 x15 : α) :
    (#[x0, x1, x2, x3, x4, x5, x6, x7, x8, x9, x10, x11, x12, x13, x14, x15]).size = 16
```

## Depends on

Its statements use no other CompPoly module's declarations.

## Sources

- [CompPoly/Univariate/NTTFast/Packed/ArrayLemmas.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/ArrayLemmas.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.ArrayLemmas.json)
