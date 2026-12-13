---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.splice8, CompPoly.CPolynomial.NTTFast.Packed.size_splice8, CompPoly.CPolynomial.NTTFast.Packed.getD_splice8_in, CompPoly.CPolynomial.NTTFast.Packed.getD_splice8_out, CompPoly.CPolynomial.NTTFast.Packed.size_literal8, CompPoly.CPolynomial.NTTFast.Packed.splice8_eq_splice, CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage8Field, CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage4Field, CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage2Field, CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage1Field, CompPoly.CPolynomial.NTTFast.Packed.Expressions.size_leafStage8Field, CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage8Field_eq, CompPoly.CPolynomial.NTTFast.Packed.Expressions.size_leafStage4Field, CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage4Field_eq, CompPoly.CPolynomial.NTTFast.Packed.Expressions.size_leafStage2Field, CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage2Field_eq, CompPoly.CPolynomial.NTTFast.Packed.Expressions.size_leafStage1Field, CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage1Field_eq
statement: formalized
proof: formalized
---

# The final DIF layers one at a time

`CompPoly.Univariate.NTTFast.Packed.LeafStages`, in [CompPoly/Univariate/NTTFast/Packed/LeafStages.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean), by Gregor Mitscha-Baude.

> The stage kernels run each of the four final DIF layers over all sixteen-word blocks of a leaf
> before the next, each block stored as two halves of eight words. Each stage's field model, a
> block's two halves spliced in by `splice8`, is the layer (`leafStage8Field_eq` and its siblings).

`CompPoly.CPolynomial.NTTFast.Packed.splice8` (definition, [line 26](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L26))

> Entries `i, …, i + 7` replaced by `v0, …, v7` where they exist: an eight-entry splice that keeps
> the size.

```lean
def splice8 (a : Array α) (i : Nat) (v0 v1 v2 v3 v4 v5 v6 v7 : α) : Array α
```

`CompPoly.CPolynomial.NTTFast.Packed.size_splice8` (theorem, [line 31](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L31))

```lean
theorem size_splice8 (a : Array α) (i : Nat) (v0 v1 v2 v3 v4 v5 v6 v7 : α) :
    (splice8 a i v0 v1 v2 v3 v4 v5 v6 v7).size = a.size
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_splice8_in` (theorem, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L36))

> Inside its range, an in-bounds `splice8` reads its values.

```lean
theorem getD_splice8_in (a : Array α) (i : Nat) (v0 v1 v2 v3 v4 v5 v6 v7 : α)
    (h : i + 8 ≤ a.size) (k : Nat) (d : α) (hk : i ≤ k ∧ k < i + 8) :
    (splice8 a i v0 v1 v2 v3 v4 v5 v6 v7).getD k d =
      #[v0, v1, v2, v3, v4, v5, v6, v7].getD (k - i) d
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_splice8_out` (theorem, [line 49](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L49))

> Outside its range, `splice8` keeps the entries.

```lean
theorem getD_splice8_out (a : Array α) (i : Nat) (v0 v1 v2 v3 v4 v5 v6 v7 : α) (k : Nat) (d : α)
    (hk : k < i ∨ i + 8 ≤ k) :
    (splice8 a i v0 v1 v2 v3 v4 v5 v6 v7).getD k d = a.getD k d
```

`CompPoly.CPolynomial.NTTFast.Packed.size_literal8` (theorem, [line 56](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L56))

> An eight-entry literal has eight entries.

```lean
theorem size_literal8 (v0 v1 v2 v3 v4 v5 v6 v7 : α) :
    (#[v0, v1, v2, v3, v4, v5, v6, v7]).size = 8
```

`CompPoly.CPolynomial.NTTFast.Packed.splice8_eq_splice` (theorem, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L60))

> In bounds, `splice8` is the splice of its eight values.

```lean
theorem splice8_eq_splice (a : Array α) (i : Nat) (v0 v1 v2 v3 v4 v5 v6 v7 : α)
    (h : i + 8 ≤ a.size) :
    splice8 a i v0 v1 v2 v3 v4 v5 v6 v7 = splice a i #[v0, v1, v2, v3, v4, v5, v6, v7]
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage8Field` (definition, [line 76](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L76))

> The first of the four final DIF layers on the sixteen-coordinate block at `base`, as the stage
> kernel computes it.

```lean
def leafStage8Field [Zero R] [Add R] [Sub R] [Mul R] (t : Array R) (base : Nat) (b : Array R) :
    Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage4Field` (definition, [line 81](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L81))

> The second of the four final DIF layers on the block at `base`.

```lean
def leafStage4Field [Zero R] [Add R] [Sub R] [Mul R] (t : Array R) (base : Nat) (b : Array R) :
    Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage2Field` (definition, [line 86](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L86))

> The third of the four final DIF layers on the block at `base`.

```lean
def leafStage2Field [Zero R] [Add R] [Sub R] [Mul R] (t : Array R) (base : Nat) (b : Array R) :
    Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage1Field` (definition, [line 91](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L91))

> The last DIF layer on the block at `base`.

```lean
def leafStage1Field [Zero R] [Add R] [Sub R] (base : Nat) (b : Array R) : Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.size_leafStage8Field` (theorem, [line 94](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L94))

```lean
theorem size_leafStage8Field [Zero R] [Add R] [Sub R] [Mul R] (t b : Array R)
    (base : Nat) : (leafStage8Field t base b).size = b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage8Field_eq` (theorem, [line 100](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L100))

> The first stage's model is the first of the four final layers.

```lean
theorem leafStage8Field_eq [Field R] (t b : Array R) (base : Nat) (hs : base + 16 ≤ b.size) :
    leafStage8Field t base b = layer16_8 t b base
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.size_leafStage4Field` (theorem, [line 118](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L118))

```lean
theorem size_leafStage4Field [Zero R] [Add R] [Sub R] [Mul R] (t b : Array R)
    (base : Nat) : (leafStage4Field t base b).size = b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage4Field_eq` (theorem, [line 124](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L124))

> The second stage's model is the second of the four final layers.

```lean
theorem leafStage4Field_eq [Field R] (t b : Array R) (base : Nat) (hs : base + 16 ≤ b.size) :
    leafStage4Field t base b = layer16_4 t b base
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.size_leafStage2Field` (theorem, [line 142](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L142))

```lean
theorem size_leafStage2Field [Zero R] [Add R] [Sub R] [Mul R] (t b : Array R)
    (base : Nat) : (leafStage2Field t base b).size = b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage2Field_eq` (theorem, [line 148](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L148))

> The third stage's model is the third of the four final layers.

```lean
theorem leafStage2Field_eq [Field R] (t b : Array R) (base : Nat) (hs : base + 16 ≤ b.size) :
    leafStage2Field t base b = layer16_2 t b base
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.size_leafStage1Field` (theorem, [line 166](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L166))

```lean
theorem size_leafStage1Field [Zero R] [Add R] [Sub R] (b : Array R)
    (base : Nat) : (leafStage1Field base b).size = b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.leafStage1Field_eq` (theorem, [line 172](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean#L172))

> The last stage's model is the last of the four final layers.

```lean
theorem leafStage1Field_eq [Field R] (b : Array R) (base : Nat) (hs : base + 16 ≤ b.size) :
    leafStage1Field base b = layer16_1 #[1] b base
```

## Depends on

- [Field-level models of the packed scalar kernels (Expressions)](../part-01/expressions.md)
- [Coordinate semantics of the four final DIF layers](leaflayers.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/LeafStages.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafStages.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.LeafStages.json)
