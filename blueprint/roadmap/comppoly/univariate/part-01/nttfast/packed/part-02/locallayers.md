---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.localLayer, CompPoly.CPolynomial.NTTFast.Packed.localLayer_comm, CompPoly.CPolynomial.NTTFast.Packed.layer16_8_eq_localLayer, CompPoly.CPolynomial.NTTFast.Packed.layer16_4_eq_localLayer, CompPoly.CPolynomial.NTTFast.Packed.layer16_2_eq_localLayer, CompPoly.CPolynomial.NTTFast.Packed.layer16_1_eq_localLayer, CompPoly.CPolynomial.NTTFast.Packed.foldl_range_groups, CompPoly.CPolynomial.NTTFast.Packed.fold_localLayer, CompPoly.CPolynomial.NTTFast.Packed.fold_leaf16Stages, CompPoly.CPolynomial.NTTFast.Packed.fold_leaf16Stages_eq_radix4
statement: formalized
proof: formalized
---

# Local layer independence and global stage fusion

`CompPoly.Univariate.NTTFast.Packed.LocalLayers`, in [CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.localLayer` (definition, [line 17](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean#L17))

> A consecutive group of ordinary radix-two butterfly blocks, at an explicit offset.

```lean
def localLayer [Field R] (tw : Array R) (half blocks base : Nat) (a : Array R) : Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.localLayer_comm` (theorem, [line 23](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean#L23))

> Nonoverlapping local layers can be scheduled in either order.

```lean
theorem localLayer_comm [Field R] (ta tb : Array R) (ha na ba hb nb bb : Nat)
    (hha : 0 < ha) (hhb : 0 < hb) (hsep : bb + nb * (2 * hb) ≤ ba) (a : Array R) :
    localLayer ta ha na ba (localLayer tb hb nb bb a) =
      localLayer tb hb nb bb (localLayer ta ha na ba a)
```

`CompPoly.CPolynomial.NTTFast.Packed.layer16_8_eq_localLayer` (theorem, [line 38](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean#L38))

> The unrolled half-width-eight leaf layer is one ordinary offset block.

```lean
theorem layer16_8_eq_localLayer [Field R] (tw : Array R) (a : Array R) (base : Nat) :
    layer16_8 tw a base = localLayer tw 8 1 base a
```

`CompPoly.CPolynomial.NTTFast.Packed.layer16_4_eq_localLayer` (theorem, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean#L42))

> The unrolled half-width-four leaf layer is two ordinary offset blocks.

```lean
theorem layer16_4_eq_localLayer [Field R] (tw : Array R) (a : Array R) (base : Nat) :
    layer16_4 tw a base = localLayer tw 4 2 base a
```

`CompPoly.CPolynomial.NTTFast.Packed.layer16_2_eq_localLayer` (theorem, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean#L46))

> The unrolled half-width-two leaf layer is four ordinary offset blocks.

```lean
theorem layer16_2_eq_localLayer [Field R] (tw : Array R) (a : Array R) (base : Nat) :
    layer16_2 tw a base = localLayer tw 2 4 base a
```

`CompPoly.CPolynomial.NTTFast.Packed.layer16_1_eq_localLayer` (theorem, [line 50](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean#L50))

> The unrolled half-width-one leaf layer is eight ordinary offset blocks.

```lean
theorem layer16_1_eq_localLayer [Field R] (tw : Array R) (a : Array R) (base : Nat) :
    layer16_1 tw a base = localLayer tw 1 8 base a
```

`CompPoly.CPolynomial.NTTFast.Packed.foldl_range_groups` (theorem, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean#L54))

> Consecutive groups of indexed operations traverse the same full interval.

```lean
theorem foldl_range_groups (f : α → Nat → α) (count blocks : Nat) (a : α) :
    (List.range blocks).foldl (fun b block ↦
      (List.range count).foldl (fun c k ↦ f c (count * block + k)) b) a =
      (List.range (count * blocks)).foldl f a
```

`CompPoly.CPolynomial.NTTFast.Packed.fold_localLayer` (theorem, [line 68](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean#L68))

> Traversing local layers in consecutive sixteen-coordinate blocks is one global stage.

```lean
theorem fold_localLayer [Field R] (tw : Array R) (half count blocks : Nat)
    (hw : count * (2 * half) = 16) (a : Array R) :
    (List.range blocks).foldl (fun b block ↦ localLayer tw half count (block * 16) b) a =
      Plan.butterflyDIFBlocks tw (2 * half) half (count * blocks) 0 a
```

`CompPoly.CPolynomial.NTTFast.Packed.fold_leaf16Stages` (theorem, [line 84](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean#L84))

> Interleaving all four local final layers is equivalent to four whole-array stages.

```lean
theorem fold_leaf16Stages [Field R] (t3 t2 t1 : Array R) (blocks : Nat) (a : Array R) :
    (List.range blocks).foldl (fun b block ↦
      Expressions.leaf16Stages t3 t2 t1 b (block * 16)) a =
      Plan.butterflyDIFBlocks #[1] 2 1 (8 * blocks) 0
        (Plan.butterflyDIFBlocks t1 4 2 (4 * blocks) 0
          (Plan.butterflyDIFBlocks t2 8 4 (2 * blocks) 0
            (Plan.butterflyDIFBlocks t3 16 8 blocks 0 a)))
```

`CompPoly.CPolynomial.NTTFast.Packed.fold_leaf16Stages_eq_radix4` (theorem, [line 102](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean#L102))

> Fusing the final sixteen-coordinate blocks is exactly two ordinary radix-four passes.

```lean
theorem fold_leaf16Stages_eq_radix4 [Field R] (t3 t2 t1 : Array R) (blocks : Nat)
    (a : Array R) (hs : blocks * 16 ≤ a.size) :
    (List.range blocks).foldl (fun b block ↦
      Expressions.leaf16Stages t3 t2 t1 b (block * 16)) a =
      Plan.butterflyDIFRadix4Blocks t1 #[1] 4 1 (4 * blocks) 0
        (Plan.butterflyDIFRadix4Blocks t3 t2 16 4 blocks 0 a)
```

## Depends on

- [Mathematical correctness of the fused final layers](../part-01/kernelcorrectness.md)

## Proof depends on

- [Radix-4 DIF NTTFast correctness](../../correctness/radix4dif.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/LocalLayers.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.LocalLayers.json)
