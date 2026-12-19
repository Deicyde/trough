---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.tabulateGo, CompPoly.CPolynomial.NTTFast.Packed.tabulate, CompPoly.CPolynomial.NTTFast.Packed.tabulate_eq, CompPoly.CPolynomial.NTTFast.Packed.splice, CompPoly.CPolynomial.NTTFast.Packed.size_splice, CompPoly.CPolynomial.NTTFast.Packed.size_splice16, CompPoly.CPolynomial.NTTFast.Packed.extract_extract_tail, CompPoly.CPolynomial.NTTFast.Packed.splice_cursor, CompPoly.CPolynomial.NTTFast.Packed.getD_splice, CompPoly.CPolynomial.NTTFast.Packed.splice_singleton
statement: formalized
proof: formalized
---

# Array builders and slices used by the packed kernels and their refinements

`CompPoly.Univariate.NTTFast.Packed.Arrays`, in [CompPoly/Univariate/NTTFast/Packed/Arrays.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arrays.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.tabulateGo` (definition, [line 19](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arrays.lean#L19))

> Specializable array builder: callbacks stay inside the worker's scalar loop.

```lean
def tabulateGo {n : Nat} (f : Fin n → α) (acc : Array α) :
    (i : Nat) → i ≤ n → Array α
```

`CompPoly.CPolynomial.NTTFast.Packed.tabulate` (definition, [line 26](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arrays.lean#L26))

> Construct an array without a generic callback in its element loop.

```lean
def tabulate {n : Nat} (f : Fin n → α) : Array α
```

`CompPoly.CPolynomial.NTTFast.Packed.tabulate_eq` (theorem, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arrays.lean#L36))

> The specialized builder has exactly the standard array semantics.

```lean
theorem tabulate_eq {n : Nat} (f : Fin n → α) : tabulate f = Array.ofFn f
```

`CompPoly.CPolynomial.NTTFast.Packed.splice` (definition, [line 40](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arrays.lean#L40))

> Replace consecutive entries by a complete array segment.

```lean
def splice (a : Array α) (index : Nat) (values : Array α) : Array α
```

`CompPoly.CPolynomial.NTTFast.Packed.size_splice` (theorem, [line 44](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arrays.lean#L44))

> An in-bounds splice preserves the array size.

```lean
theorem size_splice (a : Array α) (i : Nat) (values : Array α)
    (h : i + values.size ≤ a.size) : (splice a i values).size = a.size
```

`CompPoly.CPolynomial.NTTFast.Packed.size_splice16` (theorem, [line 52](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arrays.lean#L52))

> Every in-bounds sixteen-entry batch preserves the working array's size.

```lean
theorem size_splice16 (a : Array α) (i : Nat)
    (x0 x1 x2 x3 x4 x5 x6 x7 x8 x9 x10 x11 x12 x13 x14 x15 : α) (hi : i + 16 ≤ a.size) :
    (splice a i #[x0, x1, x2, x3, x4, x5, x6, x7, x8, x9, x10, x11, x12, x13, x14, x15]).size =
      a.size
```

`CompPoly.CPolynomial.NTTFast.Packed.extract_extract_tail` (theorem, [line 61](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arrays.lean#L61))

> Dropping a prefix of a tail drops the combined prefix.

```lean
theorem extract_extract_tail (Z : Array α) (a b : Nat) :
    (Z.extract a Z.size).extract b (Z.extract a Z.size).size = Z.extract (a + b) Z.size
```

`CompPoly.CPolynomial.NTTFast.Packed.splice_cursor` (theorem, [line 68](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arrays.lean#L68))

> Splicing a batch at the end of a written prefix moves it into the prefix.

```lean
theorem splice_cursor (l Z V : Array α) (hZ : V.size ≤ Z.size) :
    splice (l ++ Z) l.size V = l ++ V ++ Z.extract V.size Z.size
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_splice` (theorem, [line 89](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arrays.lean#L89))

> A splice changes exactly the entries in its range.

```lean
theorem getD_splice (a : Array α) (i : Nat) (values : Array α)
    (h : i + values.size ≤ a.size) (k : Nat) (d : α) :
    (splice a i values).getD k d =
      if k < i then a.getD k d else
      if k < i + values.size then values.getD (k - i) d else a.getD k d
```

`CompPoly.CPolynomial.NTTFast.Packed.splice_singleton` (theorem, [line 113](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arrays.lean#L113))

> A single-entry splice is the usual bounded array update.

```lean
theorem splice_singleton (a : Array α) (i : Nat) (x : α) (hi : i < a.size) :
    splice a i #[x] = a.setIfInBounds i x
```

## Depends on

Its statements use no other CompPoly module's declarations.

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Arrays.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Arrays.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Arrays.json)
