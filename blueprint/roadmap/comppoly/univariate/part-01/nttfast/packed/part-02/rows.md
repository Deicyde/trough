---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.lit16, CompPoly.CPolynomial.NTTFast.Packed.size_lit16, CompPoly.CPolynomial.NTTFast.Packed.getD_lit16, CompPoly.CPolynomial.NTTFast.Packed.rows, CompPoly.CPolynomial.NTTFast.Packed.size_rows, CompPoly.CPolynomial.NTTFast.Packed.getD_append_eq, CompPoly.CPolynomial.NTTFast.Packed.getD_rows, CompPoly.CPolynomial.NTTFast.Packed.rows_add, CompPoly.CPolynomial.NTTFast.Packed.rows_congr, CompPoly.CPolynomial.NTTFast.Packed.getD_map_range, CompPoly.CPolynomial.NTTFast.Packed.Native.emptyWithCapacity_eq_encodeWords
statement: formalized
proof: formalized
---

# Sixteen-word rows

`CompPoly.Univariate.NTTFast.Packed.Rows`, in [CompPoly/Univariate/NTTFast/Packed/Rows.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean), by Gregor Mitscha-Baude.

> The packed loops append sixteen words at a time. Their results are stated as `rows`, a
> concatenation of sixteen-entry literals with a single indexing lemma.

`CompPoly.CPolynomial.NTTFast.Packed.lit16` (definition, [line 22](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean#L22))

> Sixteen values of a function as an array literal.

```lean
def lit16 (g : Nat → α) : Array α
```

`CompPoly.CPolynomial.NTTFast.Packed.size_lit16` (theorem, [line 25](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean#L25))

```lean
theorem size_lit16 (g : Nat → α) : (lit16 g).size = 16
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_lit16` (theorem, [line 27](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean#L27))

```lean
theorem getD_lit16 (g : Nat → α) (c : Nat) (hc : c < 16) (d : α) :
    (lit16 g).getD c d = g c
```

`CompPoly.CPolynomial.NTTFast.Packed.rows` (definition, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean#L32))

> Concatenated sixteen-entry rows; row `j` holds `g j 0, …, g j 15`.

```lean
def rows (g : Nat → Nat → α) : Nat → Array α
```

`CompPoly.CPolynomial.NTTFast.Packed.size_rows` (theorem, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean#L36))

```lean
theorem size_rows (g : Nat → Nat → α) (k : Nat) : (rows g k).size = 16 * k
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_append_eq` (theorem, [line 43](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean#L43))

```lean
theorem getD_append_eq (a b : Array α) (i : Nat) (d : α) :
    (a ++ b).getD i d = if i < a.size then a.getD i d else b.getD (i - a.size) d
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_rows` (theorem, [line 50](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean#L50))

```lean
theorem getD_rows (g : Nat → Nat → α) (k i : Nat) (hi : i < 16 * k) (d : α) :
    (rows g k).getD i d = g (i / 16) (i % 16)
```

`CompPoly.CPolynomial.NTTFast.Packed.rows_add` (theorem, [line 64](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean#L64))

```lean
theorem rows_add (g : Nat → Nat → α) (a b : Nat) :
    rows g (a + b) = rows g a ++ rows (fun j ↦ g (a + j)) b
```

`CompPoly.CPolynomial.NTTFast.Packed.rows_congr` (theorem, [line 71](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean#L71))

```lean
theorem rows_congr (g g' : Nat → Nat → α) (k : Nat) (h : ∀ j c, c < 16 → g j c = g' j c) :
    rows g k = rows g' k
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_map_range` (theorem, [line 82](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean#L82))

```lean
theorem getD_map_range (F : Nat → α) (n k : Nat) (hk : k < n) (d : α) :
    ((Array.range n).map F).getD k d = F k
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.emptyWithCapacity_eq_encodeWords` (theorem, [line 88](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean#L88))

> Pack an empty array, whatever capacity was reserved.

```lean
theorem Native.emptyWithCapacity_eq_encodeWords (k : Nat) :
    ByteArray.emptyWithCapacity k = encode (#[] : Array UInt32)
```

## Depends on

- [Packed arrays of fixed-width elements](../../../../../data/bytearray/packed.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Rows.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Rows.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Rows.json)
