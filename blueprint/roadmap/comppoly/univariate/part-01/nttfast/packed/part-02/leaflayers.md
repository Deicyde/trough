---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.layer16Value, CompPoly.CPolynomial.NTTFast.Packed.layer16_8, CompPoly.CPolynomial.NTTFast.Packed.size_layer16_8, CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_8, CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_8_zero, CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_8_outside, CompPoly.CPolynomial.NTTFast.Packed.layer16_4, CompPoly.CPolynomial.NTTFast.Packed.size_layer16_4, CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_4, CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_4_zero, CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_4_outside, CompPoly.CPolynomial.NTTFast.Packed.layer16_2, CompPoly.CPolynomial.NTTFast.Packed.size_layer16_2, CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_2, CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_2_zero, CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_2_outside, CompPoly.CPolynomial.NTTFast.Packed.layer16_1, CompPoly.CPolynomial.NTTFast.Packed.size_layer16_1, CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_1, CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_1_zero, CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_1_outside
statement: formalized
proof: formalized
---

# Coordinate semantics of the four final DIF layers

`CompPoly.Univariate.NTTFast.Packed.LeafLayers`, in [CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.layer16Value` (definition, [line 19](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L19))

> A single radix-two layer inside a sixteen-coordinate block.

```lean
def layer16Value [Field R] (tw : Array R) (half : Nat)
    (a : Array R) (base offset : Nat) : R
```

`CompPoly.CPolynomial.NTTFast.Packed.layer16_8` (definition, [line 27](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L27))

> The layer with butterfly half-width 8 on one sixteen-coordinate block.

```lean
def layer16_8 [Field R] (tw : Array R) (a : Array R)
    (base : Nat) : Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.size_layer16_8` (theorem, [line 33](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L33))

> One complete local layer preserves the array size.

```lean
theorem size_layer16_8 [Field R] (tw : Array R) (a : Array R) (base : Nat) :
    (layer16_8 tw a base).size = a.size
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_8` (theorem, [line 41](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L41))

> The local layer has the ordinary pairwise butterfly formula.

```lean
theorem getD_layer16_8 [Field R] (tw : Array R) (a : Array R)
    (base : Nat) (hs : base + 16 ≤ a.size) (offset : Nat) (ho : offset < 16) :
    (layer16_8 tw a base).getD (base + offset) 0 = layer16Value tw 8 a base offset
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_8_zero` (theorem, [line 55](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L55))

> The first coordinate uses offset zero, even when simplification has removed `+ 0`.

```lean
theorem getD_layer16_8_zero [Field R] (tw : Array R) (a : Array R)
    (base : Nat) (hs : base + 16 ≤ a.size) :
    (layer16_8 tw a base).getD base 0 = layer16Value tw 8 a base 0
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_8_outside` (theorem, [line 61](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L61))

> Coordinates outside the block are unchanged by the local layer.

```lean
theorem getD_layer16_8_outside [Field R] (tw : Array R) (a : Array R)
    (base : Nat) (hs : base + 16 ≤ a.size) (k : Nat)
    (hk : ¬(base ≤ k ∧ k < base + 16)) :
    (layer16_8 tw a base).getD k 0 = a.getD k 0
```

`CompPoly.CPolynomial.NTTFast.Packed.layer16_4` (definition, [line 72](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L72))

> The layer with butterfly half-width 4 on one sixteen-coordinate block.

```lean
def layer16_4 [Field R] (tw : Array R) (a : Array R)
    (base : Nat) : Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.size_layer16_4` (theorem, [line 79](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L79))

> One complete local layer preserves the array size.

```lean
theorem size_layer16_4 [Field R] (tw : Array R) (a : Array R) (base : Nat) :
    (layer16_4 tw a base).size = a.size
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_4` (theorem, [line 87](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L87))

> The local layer has the ordinary pairwise butterfly formula.

```lean
theorem getD_layer16_4 [Field R] (tw : Array R) (a : Array R)
    (base : Nat) (hs : base + 16 ≤ a.size) (offset : Nat) (ho : offset < 16) :
    (layer16_4 tw a base).getD (base + offset) 0 = layer16Value tw 4 a base offset
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_4_zero` (theorem, [line 101](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L101))

> The first coordinate uses offset zero, even when simplification has removed `+ 0`.

```lean
theorem getD_layer16_4_zero [Field R] (tw : Array R) (a : Array R)
    (base : Nat) (hs : base + 16 ≤ a.size) :
    (layer16_4 tw a base).getD base 0 = layer16Value tw 4 a base 0
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_4_outside` (theorem, [line 107](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L107))

> Coordinates outside the block are unchanged by the local layer.

```lean
theorem getD_layer16_4_outside [Field R] (tw : Array R) (a : Array R)
    (base : Nat) (hs : base + 16 ≤ a.size) (k : Nat)
    (hk : ¬(base ≤ k ∧ k < base + 16)) :
    (layer16_4 tw a base).getD k 0 = a.getD k 0
```

`CompPoly.CPolynomial.NTTFast.Packed.layer16_2` (definition, [line 118](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L118))

> The layer with butterfly half-width 2 on one sixteen-coordinate block.

```lean
def layer16_2 [Field R] (tw : Array R) (a : Array R)
    (base : Nat) : Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.size_layer16_2` (theorem, [line 127](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L127))

> One complete local layer preserves the array size.

```lean
theorem size_layer16_2 [Field R] (tw : Array R) (a : Array R) (base : Nat) :
    (layer16_2 tw a base).size = a.size
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_2` (theorem, [line 135](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L135))

> The local layer has the ordinary pairwise butterfly formula.

```lean
theorem getD_layer16_2 [Field R] (tw : Array R) (a : Array R)
    (base : Nat) (hs : base + 16 ≤ a.size) (offset : Nat) (ho : offset < 16) :
    (layer16_2 tw a base).getD (base + offset) 0 = layer16Value tw 2 a base offset
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_2_zero` (theorem, [line 149](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L149))

> The first coordinate uses offset zero, even when simplification has removed `+ 0`.

```lean
theorem getD_layer16_2_zero [Field R] (tw : Array R) (a : Array R)
    (base : Nat) (hs : base + 16 ≤ a.size) :
    (layer16_2 tw a base).getD base 0 = layer16Value tw 2 a base 0
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_2_outside` (theorem, [line 155](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L155))

> Coordinates outside the block are unchanged by the local layer.

```lean
theorem getD_layer16_2_outside [Field R] (tw : Array R) (a : Array R)
    (base : Nat) (hs : base + 16 ≤ a.size) (k : Nat)
    (hk : ¬(base ≤ k ∧ k < base + 16)) :
    (layer16_2 tw a base).getD k 0 = a.getD k 0
```

`CompPoly.CPolynomial.NTTFast.Packed.layer16_1` (definition, [line 166](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L166))

> The layer with butterfly half-width 1 on one sixteen-coordinate block.

```lean
def layer16_1 [Field R] (tw : Array R) (a : Array R)
    (base : Nat) : Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.size_layer16_1` (theorem, [line 179](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L179))

> One complete local layer preserves the array size.

```lean
theorem size_layer16_1 [Field R] (tw : Array R) (a : Array R) (base : Nat) :
    (layer16_1 tw a base).size = a.size
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_1` (theorem, [line 187](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L187))

> The local layer has the ordinary pairwise butterfly formula.

```lean
theorem getD_layer16_1 [Field R] (tw : Array R) (a : Array R)
    (base : Nat) (hs : base + 16 ≤ a.size) (offset : Nat) (ho : offset < 16) :
    (layer16_1 tw a base).getD (base + offset) 0 = layer16Value tw 1 a base offset
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_1_zero` (theorem, [line 201](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L201))

> The first coordinate uses offset zero, even when simplification has removed `+ 0`.

```lean
theorem getD_layer16_1_zero [Field R] (tw : Array R) (a : Array R)
    (base : Nat) (hs : base + 16 ≤ a.size) :
    (layer16_1 tw a base).getD base 0 = layer16Value tw 1 a base 0
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_layer16_1_outside` (theorem, [line 207](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean#L207))

> Coordinates outside the block are unchanged by the local layer.

```lean
theorem getD_layer16_1_outside [Field R] (tw : Array R) (a : Array R)
    (base : Nat) (hs : base + 16 ≤ a.size) (k : Nat)
    (hk : ¬(base ≤ k ∧ k < base + 16)) :
    (layer16_1 tw a base).getD k 0 = a.getD k 0
```

## Depends on

- [Planned NTTFast multiplication](../../plan.md)

## Proof depends on

- [Coordinate semantics of disjoint DIF butterflies](../part-01/butterflylemmas.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/LeafLayers.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.LeafLayers.json)
