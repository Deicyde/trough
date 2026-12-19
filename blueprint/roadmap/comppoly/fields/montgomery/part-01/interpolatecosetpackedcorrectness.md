---
catalog: module
lean: Montgomery.Native32.Ext4.add_c0, Montgomery.Native32.Ext4.add_c1, Montgomery.Native32.Ext4.add_c2, Montgomery.Native32.Ext4.add_c3, Montgomery.Native32.Ext4.sub_c0, Montgomery.Native32.Ext4.sub_c1, Montgomery.Native32.Ext4.sub_c2, Montgomery.Native32.Ext4.sub_c3, Montgomery.Native32.Ext4.ofBase_c0, Montgomery.Native32.Ext4.ofBase_c1, Montgomery.Native32.Ext4.ofBase_c2, Montgomery.Native32.Ext4.ofBase_c3, Montgomery.Native32.Ext4.smul_c0, Montgomery.Native32.Ext4.smul_c1, Montgomery.Native32.Ext4.smul_c2, Montgomery.Native32.Ext4.smul_c3, Montgomery.Native32.Ext4.norm_sub_ofBase, Montgomery.Native32.Ext4.smul_inv_sub_ofBase, Montgomery.Native32.Quad.add_s0, Montgomery.Native32.Quad.add_s1, Montgomery.Native32.Quad.add_s2, Montgomery.Native32.Quad.add_s3, Montgomery.Native32.Quad.zero_s0, Montgomery.Native32.Quad.zero_s1, Montgomery.Native32.Quad.zero_s2, Montgomery.Native32.Quad.zero_s3, Montgomery.Native32.Quad.toSpec_combine, Montgomery.Native32.Quad.toSpec_combine_add, Montgomery.Native32.Quad.toSpec_combine_zero, Montgomery.Native32.InterpolatePacked.readUOffset_eq, Montgomery.Native32.InterpolatePacked.row, Montgomery.Native32.InterpolatePacked.setRow, Montgomery.Native32.InterpolatePacked.size_setRow, Montgomery.Native32.InterpolatePacked.getD_setRow, Montgomery.Native32.InterpolatePacked.row_setRow_ne, Montgomery.Native32.InterpolatePacked.row_setRow, Montgomery.Native32.InterpolatePacked.storeRow, Montgomery.Native32.InterpolatePacked.nodeAt, Montgomery.Native32.InterpolatePacked.rowNorm, Montgomery.Native32.InterpolatePacked.normPrefix, Montgomery.Native32.InterpolatePacked.usize_add_one_of, Montgomery.Native32.InterpolatePacked.forward_spec, Montgomery.Native32.InterpolatePacked.readField_pack, Montgomery.Native32.InterpolatePacked.inv_mul_prefix, Montgomery.Native32.InterpolatePacked.backward_spec, Montgomery.Native32.InterpolatePacked.dotTerm, Montgomery.Native32.InterpolatePacked.dot1_spec, Montgomery.Native32.InterpolatePacked.Dot1Fits, Montgomery.Native32.InterpolatePacked.dot4_fits, Montgomery.Native32.InterpolatePacked.dot4_fits0, Montgomery.Native32.InterpolatePacked.dot4_eq, Montgomery.Native32.InterpolatePacked.WeightsAt, Montgomery.Native32.InterpolatePacked.colBlock, Montgomery.Native32.InterpolatePacked.toSpec_combine_dot1, Montgomery.Native32.InterpolatePacked.blockFits_index, Montgomery.Native32.InterpolatePacked.sumAt, Montgomery.Native32.InterpolatePacked.sumAt_modify, Montgomery.Native32.InterpolatePacked.toUSize_add_numeral, Montgomery.Native32.InterpolatePacked.addColumn_spec, Montgomery.Native32.InterpolatePacked.addColumns4_spec, Montgomery.Native32.InterpolatePacked.columns1_spec, Montgomery.Native32.InterpolatePacked.columns4_spec, Montgomery.Native32.InterpolatePacked.nodeAt_eq, Montgomery.Native32.InterpolatePacked.nodeAt_succ, Montgomery.Native32.InterpolatePacked.normPrefix_succ, Montgomery.Native32.InterpolatePacked.rowNorm_ne_zero, Montgomery.Native32.InterpolatePacked.specWeight, Montgomery.Native32.InterpolatePacked.toSpec_weight, Montgomery.Native32.InterpolatePacked.rowTerm, Montgomery.Native32.InterpolatePacked.weightsAt_passes, Montgomery.Native32.InterpolatePacked.blocks_spec, Montgomery.Native32.InterpolatePacked.sumAt_replicate_zero, Montgomery.Native32.InterpolatePacked.leaf_spec, Montgomery.Native32.InterpolatePacked.sumAt_join, Montgomery.Native32.InterpolatePacked.tree_spec, Montgomery.Native32.getD_decodeWords, Montgomery.Native32.interpolateCosetPacked_eq, Montgomery.Native32.size_columns1, Montgomery.Native32.size_columns4, Montgomery.Native32.size_blocks, Montgomery.Native32.size_tree, Montgomery.Native32.size_interpolateCosetPacked, Montgomery.Native32.toSpec_interpolateCosetPacked
statement: formalized
proof: formalized
---

# Correctness of coset interpolation over packed words

`CompPoly.Fields.Montgomery.InterpolateCosetPackedCorrectness`, in [CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean), by Gregor Mitscha-Baude.

> `interpolateCosetPacked_eq` proves `interpolateCosetPacked` equal to `interpolateCoset` on the
> decoded words, for every point off the coset.

`Montgomery.Native32.Ext4.add_c0` (theorem, [line 25](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L25))

```lean
theorem add_c0 (a b : Ext4 p) : (a + b).c0 = a.c0 + b.c0
```

`Montgomery.Native32.Ext4.add_c1` (theorem, [line 26](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L26))

```lean
theorem add_c1 (a b : Ext4 p) : (a + b).c1 = a.c1 + b.c1
```

`Montgomery.Native32.Ext4.add_c2` (theorem, [line 27](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L27))

```lean
theorem add_c2 (a b : Ext4 p) : (a + b).c2 = a.c2 + b.c2
```

`Montgomery.Native32.Ext4.add_c3` (theorem, [line 28](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L28))

```lean
theorem add_c3 (a b : Ext4 p) : (a + b).c3 = a.c3 + b.c3
```

`Montgomery.Native32.Ext4.sub_c0` (theorem, [line 29](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L29))

```lean
theorem sub_c0 (a b : Ext4 p) : (a - b).c0 = a.c0 - b.c0
```

`Montgomery.Native32.Ext4.sub_c1` (theorem, [line 30](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L30))

```lean
theorem sub_c1 (a b : Ext4 p) : (a - b).c1 = a.c1 - b.c1
```

`Montgomery.Native32.Ext4.sub_c2` (theorem, [line 31](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L31))

```lean
theorem sub_c2 (a b : Ext4 p) : (a - b).c2 = a.c2 - b.c2
```

`Montgomery.Native32.Ext4.sub_c3` (theorem, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L32))

```lean
theorem sub_c3 (a b : Ext4 p) : (a - b).c3 = a.c3 - b.c3
```

`Montgomery.Native32.Ext4.ofBase_c0` (theorem, [line 33](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L33))

```lean
theorem ofBase_c0 (x : FastField p) : (ofBase x).c0 = x
```

`Montgomery.Native32.Ext4.ofBase_c1` (theorem, [line 34](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L34))

```lean
theorem ofBase_c1 (x : FastField p) : (ofBase x).c1 = 0
```

`Montgomery.Native32.Ext4.ofBase_c2` (theorem, [line 35](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L35))

```lean
theorem ofBase_c2 (x : FastField p) : (ofBase x).c2 = 0
```

`Montgomery.Native32.Ext4.ofBase_c3` (theorem, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L36))

```lean
theorem ofBase_c3 (x : FastField p) : (ofBase x).c3 = 0
```

`Montgomery.Native32.Ext4.smul_c0` (theorem, [line 37](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L37))

```lean
theorem smul_c0 (x : FastField p) (a : Ext4 p) : (smul x a).c0 = x * a.c0
```

`Montgomery.Native32.Ext4.smul_c1` (theorem, [line 38](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L38))

```lean
theorem smul_c1 (x : FastField p) (a : Ext4 p) : (smul x a).c1 = x * a.c1
```

`Montgomery.Native32.Ext4.smul_c2` (theorem, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L39))

```lean
theorem smul_c2 (x : FastField p) (a : Ext4 p) : (smul x a).c2 = x * a.c2
```

`Montgomery.Native32.Ext4.smul_c3` (theorem, [line 40](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L40))

```lean
theorem smul_c3 (x : FastField p) (a : Ext4 p) : (smul x a).c3 = x * a.c3
```

`Montgomery.Native32.Ext4.norm_sub_ofBase` (theorem, [line 45](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L45))

> The norm of `z - x` in terms of `t = z₀ - x`.

```lean
theorem norm_sub_ofBase (z : Ext4 p) (x : FastField p) :
    norm (z - ofBase x) =
      normAt (normK0 z) (normK1 z) (z.c2 + z.c2) (z.c0 - x) ((z.c0 - x) * (z.c0 - x))
```

`Montgomery.Native32.Ext4.smul_inv_sub_ofBase` (theorem, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L54))

> **The weight of a node.** `x / (z - x)` is `u b₀ + u t b₁ + u t² b₂ + u t³` for `t = z₀ - x`
> and `u = x / N`, `N` the norm of `z - x`.

```lean
theorem smul_inv_sub_ofBase (z : Ext4 p) (x : FastField p) :
    smul x (z - ofBase x)⁻¹ =
      let t := z.c0 - x
      let u := x * (normAt (normK0 z) (normK1 z) (z.c2 + z.c2) t (t * t))⁻¹
      smul u (adj0 z) + smul (u * t) (adj1 z) + smul (u * (t * t)) (adj2 z) +
        ofBase (u * t * (t * t))
```

`Montgomery.Native32.Quad.add_s0` (theorem, [line 80](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L80))

```lean
theorem add_s0 (a b : Quad p) : (a + b).s0 = a.s0 + b.s0
```

`Montgomery.Native32.Quad.add_s1` (theorem, [line 81](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L81))

```lean
theorem add_s1 (a b : Quad p) : (a + b).s1 = a.s1 + b.s1
```

`Montgomery.Native32.Quad.add_s2` (theorem, [line 82](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L82))

```lean
theorem add_s2 (a b : Quad p) : (a + b).s2 = a.s2 + b.s2
```

`Montgomery.Native32.Quad.add_s3` (theorem, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L83))

```lean
theorem add_s3 (a b : Quad p) : (a + b).s3 = a.s3 + b.s3
```

`Montgomery.Native32.Quad.zero_s0` (theorem, [line 84](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L84))

```lean
theorem zero_s0 : (0 : Quad p).s0 = 0
```

`Montgomery.Native32.Quad.zero_s1` (theorem, [line 85](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L85))

```lean
theorem zero_s1 : (0 : Quad p).s1 = 0
```

`Montgomery.Native32.Quad.zero_s2` (theorem, [line 86](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L86))

```lean
theorem zero_s2 : (0 : Quad p).s2 = 0
```

`Montgomery.Native32.Quad.zero_s3` (theorem, [line 87](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L87))

```lean
theorem zero_s3 : (0 : Quad p).s3 = 0
```

`Montgomery.Native32.Quad.toSpec_combine` (theorem, [line 90](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L90))

> A column sum in the spec field: `s₀ b₀ + s₁ b₁ + s₂ b₂ + s₃`.

```lean
theorem toSpec_combine [Binomial4 p] (z : Ext4 p) (q : Quad p) :
    Ext4.toSpec (q.combine z) =
      q.s0 • Ext4.toSpec (Ext4.adj0 z) + q.s1 • Ext4.toSpec (Ext4.adj1 z) +
        q.s2 • Ext4.toSpec (Ext4.adj2 z) + q.s3 • 1
```

`Montgomery.Native32.Quad.toSpec_combine_add` (theorem, [line 97](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L97))

```lean
theorem toSpec_combine_add [Binomial4 p] (z : Ext4 p) (a b : Quad p) :
    Ext4.toSpec ((a + b).combine z) = Ext4.toSpec (a.combine z) + Ext4.toSpec (b.combine z)
```

`Montgomery.Native32.Quad.toSpec_combine_zero` (theorem, [line 102](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L102))

```lean
theorem toSpec_combine_zero [Binomial4 p] (z : Ext4 p) :
    Ext4.toSpec ((0 : Quad p).combine z) = 0
```

> ### Words in byte arrays

`Montgomery.Native32.InterpolatePacked.readUOffset_eq` (theorem, [line 113](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L113))

> An unchecked read is the word at its index.

```lean
theorem readUOffset_eq (b : ByteArray) (i o : USize) (h) :
    Native.readUOffset b i o h = b.getUInt32LE! (4 * (i.toNat + o.toNat))
```

`Montgomery.Native32.InterpolatePacked.row` (definition, [line 119](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L119))

> Word `4 r + k` of a word array: coordinate `k` of row `r`.

```lean
def row (W : Array UInt32) (r k : ℕ) : UInt32
```

`Montgomery.Native32.InterpolatePacked.setRow` (definition, [line 122](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L122))

> Overwrite row `j` of a word array.

```lean
def setRow (W : Array UInt32) (j : ℕ) (v0 v1 v2 v3 : UInt32) : Array UInt32
```

`Montgomery.Native32.InterpolatePacked.size_setRow` (theorem, [line 127](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L127))

```lean
theorem size_setRow (W : Array UInt32) (j : ℕ) (v0 v1 v2 v3 : UInt32) (hj : 4 * j + 4 ≤ W.size) :
    (setRow W j v0 v1 v2 v3).size = W.size
```

`Montgomery.Native32.InterpolatePacked.getD_setRow` (theorem, [line 134](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L134))

```lean
theorem getD_setRow (W : Array UInt32) (j : ℕ) (v0 v1 v2 v3 : UInt32) (hj : 4 * j + 4 ≤ W.size)
    (m : ℕ) :
    (setRow W j v0 v1 v2 v3).getD m 0 =
      if m < 4 * j then W.getD m 0
      else if m < 4 * j + 4 then #[v0, v1, v2, v3].getD (m - 4 * j) 0 else W.getD m 0
```

`Montgomery.Native32.InterpolatePacked.row_setRow_ne` (theorem, [line 157](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L157))

```lean
theorem row_setRow_ne (W : Array UInt32) (j : ℕ) (v0 v1 v2 v3 : UInt32) (hj : 4 * j + 4 ≤ W.size)
    (r k : ℕ) (hk : k < 4) (hr : r ≠ j) : row (setRow W j v0 v1 v2 v3) r k = row W r k
```

`Montgomery.Native32.InterpolatePacked.row_setRow` (theorem, [line 162](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L162))

```lean
theorem row_setRow (W : Array UInt32) (j : ℕ) (v0 v1 v2 v3 : UInt32) (hj : 4 * j + 4 ≤ W.size) :
    row (setRow W j v0 v1 v2 v3) j 0 = v0 ∧ row (setRow W j v0 v1 v2 v3) j 1 = v1 ∧
      row (setRow W j v0 v1 v2 v3) j 2 = v2 ∧ row (setRow W j v0 v1 v2 v3) j 3 = v3
```

`Montgomery.Native32.InterpolatePacked.storeRow` (theorem, [line 173](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L173))

> Storing four words at row `j` of a packed array.

```lean
theorem storeRow (W : Array UInt32) (j : USize) (hj : 4 * j.toNat + 4 ≤ W.size)
    (hs : 4 * W.size < USize.size) (v0 v1 v2 v3 : UInt32) :
    Native.storeWords (PackedRepr.encode W) (16 * j) 4 v0 v1 v2 v3 0 0 0 0 0 0 0 0 0 0 0 0 =
      PackedRepr.encode (setRow W j.toNat v0 v1 v2 v3)
```

> ### The forward pass

`Montgomery.Native32.InterpolatePacked.nodeAt` (definition, [line 188](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L188))

> The nodes `x, x ω, x ω², …` as the passes compute them.

```lean
def nodeAt (ω x : FastField p) : ℕ → FastField p
```

`Montgomery.Native32.InterpolatePacked.rowNorm` (definition, [line 193](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L193))

> The norm of `z - x`, with `z`'s constants.

```lean
def rowNorm [Binomial4 p] (z0 k0 k1 z2x2 x : FastField p) : FastField p
```

`Montgomery.Native32.InterpolatePacked.normPrefix` (definition, [line 197](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L197))

> `acc` times the norms of the first `r` nodes.

```lean
def normPrefix [Binomial4 p] (ω z0 k0 k1 z2x2 : FastField p) (x acc : FastField p) : ℕ → FastField p
```

`Montgomery.Native32.InterpolatePacked.usize_add_one_of` (theorem, [line 201](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L201))

```lean
theorem usize_add_one_of (i : USize) (n : ℕ) (h : i.toNat + 1 ≤ n) (hn : n < USize.size) :
    (i + 1).toNat = i.toNat + 1
```

`Montgomery.Native32.InterpolatePacked.forward_spec` (theorem, [line 207](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L207))

> The forward pass stores each row's node, `t²`, norm and norm prefix, and returns the product
> of all norms and the next node.

```lean
theorem forward_spec [Binomial4 p] (ω z0 k0 k1 z2x2 : FastField p) (n : ℕ) (i : USize)
    (x acc : FastField p)
    (W : Array UInt32) (hW : 4 * (i.toNat + n) ≤ W.size) (hs : 4 * W.size < USize.size) :
    ∃ W', forward ω z0 k0 k1 z2x2 n i x acc (PackedRepr.encode W) =
        (PackedRepr.encode W', normPrefix ω z0 k0 k1 z2x2 x acc n, nodeAt ω x n) ∧
      W'.size = W.size ∧
      (∀ r k, k < 4 → (r < i.toNat ∨ i.toNat + n ≤ r) → row W' r k = row W r k) ∧
      ∀ r < n, row W' (i.toNat + r) 0 = (nodeAt ω x r).val ∧
        row W' (i.toNat + r) 1 = ((z0 - nodeAt ω x r) * (z0 - nodeAt ω x r)).val ∧
        row W' (i.toNat + r) 2 = (rowNorm z0 k0 k1 z2x2 (nodeAt ω x r)).val ∧
        row W' (i.toNat + r) 3 = (normPrefix ω z0 k0 k1 z2x2 x acc r).val
```

> ### The backward pass

`Montgomery.Native32.InterpolatePacked.readField_pack` (theorem, [line 246](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L246))

```lean
theorem readField_pack (W : Array UInt32) (i o : USize) (h) :
    readField p (PackedRepr.encode W) i o h = wordField p (W.getD (i.toNat + o.toNat) 0)
```

`Montgomery.Native32.InterpolatePacked.inv_mul_prefix` (theorem, [line 251](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L251))

> Peeling one norm off the inverse of a prefix product.

```lean
theorem inv_mul_prefix (a m : FastField p) (ha : a ≠ 0) (hm : m ≠ 0) :
    (a * m)⁻¹ * a = m⁻¹ ∧ (a * m)⁻¹ * m = a⁻¹
```

`Montgomery.Native32.InterpolatePacked.backward_spec` (theorem, [line 258](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L258))

> The backward pass turns rows `i - n, …, i - 1` of node, `t²`, norm and prefix product into
> the weights `u, u t, u t², u t³` for `u = x / N`, given that `inv` inverts the prefix product
> before row `i`.

```lean
theorem backward_spec (z0 : FastField p) (X T2 Nn Pp : ℕ → FastField p) (n : ℕ) (i : USize)
    (inv : FastField p)
    (W : Array UInt32) (h) (hW : 4 * i.toNat ≤ W.size)
    (hrows : ∀ r < i.toNat, row W r 0 = (X r).val ∧ row W r 1 = (T2 r).val ∧
      row W r 2 = (Nn r).val ∧ row W r 3 = (Pp r).val)
    (hP : ∀ r < i.toNat, Pp (r + 1) = Pp r * Nn r) (hN : ∀ r < i.toNat, Nn r ≠ 0)
    (hPne : ∀ r < i.toNat, Pp r ≠ 0) (hinv : inv = (Pp i.toNat)⁻¹) :
    ∃ W', backward z0 n i inv (PackedRepr.encode W) h = PackedRepr.encode W' ∧ W'.size = W.size ∧
      (∀ r k, k < 4 → (r + n < i.toNat ∨ i.toNat ≤ r) → row W' r k = row W r k) ∧
      ∀ r < i.toNat, i.toNat ≤ r + n →
        row W' r 0 = (X r * (Nn r)⁻¹).val ∧
        row W' r 1 = (X r * (Nn r)⁻¹ * (z0 - X r)).val ∧
        row W' r 2 = (X r * (Nn r)⁻¹ * T2 r).val ∧
        row W' r 3 = (X r * (Nn r)⁻¹ * (z0 - X r) * T2 r).val
```

> ### Column sums

`Montgomery.Native32.InterpolatePacked.dotTerm` (definition, [line 341](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L341))

> Term `r` of a column sum: the residue of evaluation word `e + r · width` times coordinate `k`
> of row `r`'s weights.

```lean
def dotTerm (p : ℕ) [Mont32Field p] (evals buf : ByteArray) (e width w r k : ℕ) : FastField p
```

`Montgomery.Native32.InterpolatePacked.dot1_spec` (theorem, [line 345](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L345))

```lean
theorem dot1_spec (evals buf : ByteArray) (width : USize) (n : ℕ) (e w : USize)
    (a0 a1 a2 a3 : Acc p) (h) :
    FastField.toField (dot1 p evals buf width n e w a0 a1 a2 a3 h).s0 =
        a0.value + ∑ r ∈ Finset.range n,
          FastField.toField (dotTerm p evals buf e.toNat width.toNat w.toNat r 0) ∧
      FastField.toField (dot1 p evals buf width n e w a0 a1 a2 a3 h).s1 =
        a1.value + ∑ r ∈ Finset.range n,
          FastField.toField (dotTerm p evals buf e.toNat width.toNat w.toNat r 1) ∧
      FastField.toField (dot1 p evals buf width n e w a0 a1 a2 a3 h).s2 =
        a2.value + ∑ r ∈ Finset.range n,
          FastField.toField (dotTerm p evals buf e.toNat width.toNat w.toNat r 2) ∧
      FastField.toField (dot1 p evals buf width n e w a0 a1 a2 a3 h).s3 =
        a3.value + ∑ r ∈ Finset.range n,
          FastField.toField (dotTerm p evals buf e.toNat width.toNat w.toNat r 3)
```

`Montgomery.Native32.InterpolatePacked.Dot1Fits` (abbreviation, [line 390](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L390))

> `dot1`'s range condition.

```lean
abbrev Dot1Fits (evals buf : ByteArray) (width : USize) (n : ℕ) (e w : USize) : Prop
```

`Montgomery.Native32.InterpolatePacked.dot4_fits` (theorem, [line 394](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L394))

```lean
theorem dot4_fits {evals buf : ByteArray} {width : USize} {n : ℕ} {e w : USize}
    (h : (∀ r < n, 4 * (e.toNat + r * width.toNat + 3) + 3 < evals.size) ∧
      evals.size < USize.size ∧ 4 * (w.toNat + 4 * n) ≤ buf.size ∧ buf.size < USize.size)
    (c : ℕ) (hc : c < 4) : Dot1Fits evals buf width n (e + OfNat.ofNat c) w
```

`Montgomery.Native32.InterpolatePacked.dot4_fits0` (theorem, [line 405](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L405))

```lean
theorem dot4_fits0 {evals buf : ByteArray} {width : USize} {n : ℕ} {e w : USize}
    (h : (∀ r < n, 4 * (e.toNat + r * width.toNat + 3) + 3 < evals.size) ∧
      evals.size < USize.size ∧ 4 * (w.toNat + 4 * n) ≤ buf.size ∧ buf.size < USize.size) :
    Dot1Fits evals buf width n e w
```

`Montgomery.Native32.InterpolatePacked.dot4_eq` (theorem, [line 412](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L412))

> Four adjacent columns at once are four single columns.

```lean
theorem dot4_eq (evals buf : ByteArray) (width : USize) (n : ℕ) (e w : USize)
    (a0 a1 a2 a3 b0 b1 b2 b3 c0 c1 c2 c3 d0 d1 d2 d3 : Acc p) (h) :
    dot4 p evals buf width n e w a0 a1 a2 a3 b0 b1 b2 b3 c0 c1 c2 c3 d0 d1 d2 d3 h =
      (dot1 p evals buf width n e w a0 a1 a2 a3 (dot4_fits0 h),
        dot1 p evals buf width n (e + 1) w b0 b1 b2 b3 (dot4_fits h 1 (by decide)),
        dot1 p evals buf width n (e + 2) w c0 c1 c2 c3 (dot4_fits h 2 (by decide)),
        dot1 p evals buf width n (e + 3) w d0 d1 d2 d3 (dot4_fits h 3 (by decide)))
```

`Montgomery.Native32.InterpolatePacked.WeightsAt` (definition, [line 437](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L437))

> Rows `0, …, b - 1` of `buf` hold weights whose column sums are `wt r`.

```lean
def WeightsAt [Binomial4 p] (buf : ByteArray) (z : Ext4 p) (wt : ℕ → Ext4.Spec p) (b : ℕ) : Prop
```

`Montgomery.Native32.InterpolatePacked.colBlock` (definition, [line 444](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L444))

> The block's sum of column `c`.

```lean
def colBlock [Binomial4 p] (evals : ByteArray) (width row b c : ℕ) (wt : ℕ → Ext4.Spec p) :
    Ext4.Spec p
```

`Montgomery.Native32.InterpolatePacked.toSpec_combine_dot1` (theorem, [line 450](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L450))

> A column's sums give the column's block sum.

```lean
theorem toSpec_combine_dot1 [Binomial4 p] (evals buf : ByteArray) (z : Ext4 p)
    (wt : ℕ → Ext4.Spec p)
    (width row b c : ℕ) (hw : WeightsAt buf z wt b)
    (hi : b = 0 ∨ width.toUSize.toNat = width ∧ (row * width + c).toUSize.toNat = row * width + c)
    (h) :
    Ext4.toSpec ((dot1 p evals buf width.toUSize b (row * width + c).toUSize 0 LazyAcc.zero
      LazyAcc.zero LazyAcc.zero LazyAcc.zero h).combine z) = colBlock evals width row b c wt
```

`Montgomery.Native32.InterpolatePacked.blockFits_index` (theorem, [line 477](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L477))

```lean
theorem blockFits_index {evals buf : ByteArray} {width row b : ℕ}
    (h : BlockFits evals buf width row b) (c : ℕ) (hc : c < width) :
    b = 0 ∨ width.toUSize.toNat = width ∧ (row * width + c).toUSize.toNat = row * width + c
```

`Montgomery.Native32.InterpolatePacked.sumAt` (definition, [line 491](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L491))

> The spec value of column `c` of a sums array.

```lean
def sumAt [Binomial4 p] (z : Ext4 p) (sums : Array (Quad p)) (c : ℕ) : Ext4.Spec p
```

`Montgomery.Native32.InterpolatePacked.sumAt_modify` (theorem, [line 494](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L494))

```lean
theorem sumAt_modify [Binomial4 p] (z : Ext4 p) (sums : Array (Quad p)) (c : ℕ)
    (hc : c < sums.size) (q : Quad p)
    (c' : ℕ) :
    sumAt z (sums.modify c (· + q)) c' =
      sumAt z sums c' + if c = c' then Ext4.toSpec (q.combine z) else 0
```

`Montgomery.Native32.InterpolatePacked.toUSize_add_numeral` (theorem, [line 506](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L506))

```lean
theorem toUSize_add_numeral (a j : ℕ) : a.toUSize + (OfNat.ofNat j : USize) = (a + j).toUSize
```

`Montgomery.Native32.InterpolatePacked.addColumn_spec` (theorem, [line 509](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L509))

```lean
theorem addColumn_spec [Binomial4 p] (evals buf : ByteArray) (z : Ext4 p) (wt : ℕ → Ext4.Spec p)
    (width row b : ℕ) (hfit : BlockFits evals buf width row b) (hw : WeightsAt buf z wt b)
    (c : ℕ) (hc : c + 1 ≤ width) (sums : Array (Quad p)) :
    (addColumn p evals buf width row b hfit c hc sums).size = sums.size ∧
      ∀ c', c < sums.size → sumAt z (addColumn p evals buf width row b hfit c hc sums) c' =
        sumAt z sums c' + if c = c' then colBlock evals width row b c wt else 0
```

`Montgomery.Native32.InterpolatePacked.addColumns4_spec` (theorem, [line 519](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L519))

```lean
theorem addColumns4_spec [Binomial4 p] (evals buf : ByteArray) (z : Ext4 p) (wt : ℕ → Ext4.Spec p)
    (width row b : ℕ) (hfit : BlockFits evals buf width row b) (hw : WeightsAt buf z wt b)
    (c : ℕ) (hc : c + 4 ≤ width) (sums : Array (Quad p)) (hcs : c + 4 ≤ sums.size) :
    (addColumns4 p evals buf width row b hfit c hc sums).size = sums.size ∧
      ∀ c', sumAt z (addColumns4 p evals buf width row b hfit c hc sums) c' =
        sumAt z sums c' + if c ≤ c' ∧ c' < c + 4 then colBlock evals width row b c' wt else 0
```

`Montgomery.Native32.InterpolatePacked.columns1_spec` (theorem, [line 553](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L553))

```lean
theorem columns1_spec [Binomial4 p] (evals buf : ByteArray) (z : Ext4 p) (wt : ℕ → Ext4.Spec p)
    (width row b : ℕ) (hfit : BlockFits evals buf width row b) (hw : WeightsAt buf z wt b)
    (k c : ℕ) (hc : c + k ≤ width) (sums : Array (Quad p)) (hs : sums.size = width) :
    (columns1 p evals buf width row b hfit k c hc sums).size = width ∧
      ∀ c', sumAt z (columns1 p evals buf width row b hfit k c hc sums) c' =
        sumAt z sums c' + if c ≤ c' ∧ c' < c + k then colBlock evals width row b c' wt else 0
```

`Montgomery.Native32.InterpolatePacked.columns4_spec` (theorem, [line 580](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L580))

```lean
theorem columns4_spec [Binomial4 p] (evals buf : ByteArray) (z : Ext4 p) (wt : ℕ → Ext4.Spec p)
    (width row b : ℕ) (hfit : BlockFits evals buf width row b) (hw : WeightsAt buf z wt b)
    (g c : ℕ) (hc : c + 4 * g ≤ width) (sums : Array (Quad p)) (hs : sums.size = width) :
    (columns4 p evals buf width row b hfit g c hc sums).size = width ∧
      ∀ c', sumAt z (columns4 p evals buf width row b hfit g c hc sums) c' =
        sumAt z sums c' +
          if c ≤ c' ∧ c' < c + 4 * g then colBlock evals width row b c' wt else 0
```

> ### Blocks

`Montgomery.Native32.InterpolatePacked.nodeAt_eq` (theorem, [line 607](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L607))

```lean
theorem nodeAt_eq (ω x : FastField p) (r : ℕ) : nodeAt ω x r = x * ω ^ r
```

`Montgomery.Native32.InterpolatePacked.nodeAt_succ` (theorem, [line 612](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L612))

```lean
theorem nodeAt_succ (ω x : FastField p) (r : ℕ) : nodeAt ω x (r + 1) = nodeAt ω x r * ω
```

`Montgomery.Native32.InterpolatePacked.normPrefix_succ` (theorem, [line 617](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L617))

```lean
theorem normPrefix_succ [Binomial4 p] (ω z0 k0 k1 z2x2 x acc : FastField p) (r : ℕ) :
    normPrefix ω z0 k0 k1 z2x2 x acc (r + 1) =
      normPrefix ω z0 k0 k1 z2x2 x acc r * rowNorm z0 k0 k1 z2x2 (nodeAt ω x r)
```

`Montgomery.Native32.InterpolatePacked.rowNorm_ne_zero` (theorem, [line 625](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L625))

> Off the coset, the norm of `z - x` is a unit.

```lean
theorem rowNorm_ne_zero [Binomial4 p] (z : Ext4 p) (x : FastField p)
    (hz : Ext4.toSpec z ≠ Ext.ofBase x) :
    rowNorm z.c0 (Ext4.normK0 z) (Ext4.normK1 z) (z.c2 + z.c2) x ≠ 0
```

`Montgomery.Native32.InterpolatePacked.specWeight` (definition, [line 632](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L632))

> The weight `x / (z - x)` in the spec field.

```lean
def specWeight [Binomial4 p] (z : Ext4 p) (x : FastField p) : Ext4.Spec p
```

`Montgomery.Native32.InterpolatePacked.toSpec_weight` (theorem, [line 635](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L635))

```lean
theorem toSpec_weight [Binomial4 p] (z : Ext4 p) (x : FastField p) :
    Ext4.toSpec (Ext4.smul x (z - Ext4.ofBase x)⁻¹) = specWeight z x
```

`Montgomery.Native32.InterpolatePacked.rowTerm` (definition, [line 641](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L641))

> Term `R` of column `c`: the residue of its word times the weight of node `s ω^R`.

```lean
def rowTerm [Binomial4 p] (evals : ByteArray) (width : ℕ) (ω s : FastField p) (z : Ext4 p)
    (R c : ℕ) :
    Ext4.Spec p
```

`Montgomery.Native32.InterpolatePacked.weightsAt_passes` (theorem, [line 647](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L647))

> The weights a block's two passes leave in its buffer.

```lean
theorem weightsAt_passes [Binomial4 p] (z : Ext4 p) (ω x : FastField p) (b : ℕ) (W2 : Array UInt32)
    (hrows : ∀ r < b,
      row W2 r 0 = (nodeAt ω x r * (rowNorm z.c0 (Ext4.normK0 z) (Ext4.normK1 z) (z.c2 + z.c2)
        (nodeAt ω x r))⁻¹).val ∧
      row W2 r 1 = (nodeAt ω x r * (rowNorm z.c0 (Ext4.normK0 z) (Ext4.normK1 z) (z.c2 + z.c2)
        (nodeAt ω x r))⁻¹ * (z.c0 - nodeAt ω x r)).val ∧
      row W2 r 2 = (nodeAt ω x r * (rowNorm z.c0 (Ext4.normK0 z) (Ext4.normK1 z) (z.c2 + z.c2)
        (nodeAt ω x r))⁻¹ * ((z.c0 - nodeAt ω x r) * (z.c0 - nodeAt ω x r))).val ∧
      row W2 r 3 = (nodeAt ω x r * (rowNorm z.c0 (Ext4.normK0 z) (Ext4.normK1 z) (z.c2 + z.c2)
        (nodeAt ω x r))⁻¹ * (z.c0 - nodeAt ω x r) *
          ((z.c0 - nodeAt ω x r) * (z.c0 - nodeAt ω x r))).val) :
    WeightsAt (PackedRepr.encode W2) z
      (fun r ↦ specWeight z (nodeAt ω x r)) b
```

`Montgomery.Native32.InterpolatePacked.blocks_spec` (theorem, [line 670](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L670))

```lean
theorem blocks_spec [Binomial4 p] (evals : ByteArray) (ω s : FastField p) (z : Ext4 p)
    (width hi k row : ℕ) (x : FastField p)
    (W : Array UInt32) (sums : Array (Quad p)) (h) (hW : W.size = 4 * blockRows)
    (hx : x = s * ω ^ row)
    (hs : sums.size = width)
    (hz : ∀ R, row ≤ R → R < hi →
      Ext4.toSpec z ≠ Ext.ofBase (s * ω ^ R)) :
    (blocks evals ω z.c0 (Ext4.normK0 z) (Ext4.normK1 z) (z.c2 + z.c2) width hi k row x
        (PackedRepr.encode W) sums h).size = width ∧
      ∀ c < width, sumAt z (blocks evals ω z.c0 (Ext4.normK0 z) (Ext4.normK1 z) (z.c2 + z.c2)
          width hi k row x (PackedRepr.encode W) sums h) c =
        sumAt z sums c + ∑ R ∈ Finset.Ico row (min hi (row + k * blockRows)),
          rowTerm evals width ω s z R c
```

> ### Leaves and tasks

`Montgomery.Native32.InterpolatePacked.sumAt_replicate_zero` (theorem, [line 768](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L768))

```lean
theorem sumAt_replicate_zero [Binomial4 p] (z : Ext4 p) (width c : ℕ) :
    sumAt z (Array.replicate width 0) c = 0
```

`Montgomery.Native32.InterpolatePacked.leaf_spec` (theorem, [line 773](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L773))

```lean
theorem leaf_spec [Binomial4 p] (evals : ByteArray) (ω s : FastField p) (z : Ext4 p)
    (width lo hi : ℕ) (h)
    (hz : ∀ R, lo ≤ R → R < hi →
      Ext4.toSpec z ≠ Ext.ofBase (s * ω ^ R)) :
    (leaf evals ω s z width lo hi h).size = width ∧
      ∀ c < width, sumAt z (leaf evals ω s z width lo hi h) c =
        ∑ R ∈ Finset.Ico lo hi, rowTerm evals width ω s z R c
```

`Montgomery.Native32.InterpolatePacked.sumAt_join` (theorem, [line 795](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L795))

```lean
theorem sumAt_join [Binomial4 p] (z : Ext4 p) (a b : Array (Quad p)) (c : ℕ) (ha : c < a.size)
    (hb : c < b.size) :
    sumAt z (Array.zipWith (· + ·) a b) c = sumAt z a c + sumAt z b c
```

`Montgomery.Native32.InterpolatePacked.tree_spec` (theorem, [line 802](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L802))

```lean
theorem tree_spec [Binomial4 p] (evals : ByteArray) (ω s : FastField p) (z : Ext4 p)
    (width depth lo hi : ℕ) (h)
    (hz : ∀ R, lo ≤ R → R < hi →
      Ext4.toSpec z ≠ Ext.ofBase (s * ω ^ R)) :
    (tree evals ω s z width lo hi h depth).size = width ∧
      ∀ c < width, sumAt z (tree evals ω s z width lo hi h depth) c =
        ∑ R ∈ Finset.Ico lo hi, rowTerm evals width ω s z R c
```

`Montgomery.Native32.getD_decodeWords` (theorem, [line 825](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L825))

```lean
theorem getD_decodeWords (b : ByteArray) (k : ℕ) (hk : k < b.size / 4) :
    (decodeWords p b).getD k 0 = ofWordMod (b.getUInt32LE! (4 * k))
```

`Montgomery.Native32.interpolateCosetPacked_eq` (theorem, [line 832](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L832))

> **Correctness of `interpolateCosetPacked`.** For a point off the coset, it computes
> `interpolateCoset` on the matrix's words, read as residues.

```lean
theorem interpolateCosetPacked_eq [Binomial4 p] [PackedInterpolation p] (logN : ℕ)
    (ω s : FastField p) (width : ℕ) (evals : ByteArray)
    (z : Ext4 p) (logTasks : ℕ)
    (hz : ∀ i < 2 ^ logN, Ext4.toSpec z ≠ Ext.ofBase (s * ω ^ i)) :
    interpolateCosetPacked logN ω s width evals z logTasks =
      interpolateCoset logN ω s width (decodeWords p evals) z
```

`Montgomery.Native32.size_columns1` (theorem, [line 869](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L869))

```lean
theorem size_columns1 (evals buf : ByteArray) (width row b : ℕ) (hfit) (k c : ℕ) (hc)
    (sums : Array (Quad p)) :
    (columns1 p evals buf width row b hfit k c hc sums).size = sums.size
```

`Montgomery.Native32.size_columns4` (theorem, [line 876](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L876))

```lean
theorem size_columns4 (evals buf : ByteArray) (width row b : ℕ) (hfit) (g c : ℕ) (hc)
    (sums : Array (Quad p)) :
    (columns4 p evals buf width row b hfit g c hc sums).size = sums.size
```

`Montgomery.Native32.size_blocks` (theorem, [line 883](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L883))

```lean
theorem size_blocks [Binomial4 p] (evals : ByteArray) (ω z0 k0 k1 z2x2 : FastField p)
    (width hi k row : ℕ)
    (x : FastField p) (buf : ByteArray) (sums : Array (Quad p)) (h) :
    (blocks evals ω z0 k0 k1 z2x2 width hi k row x buf sums h).size = sums.size
```

`Montgomery.Native32.size_tree` (theorem, [line 891](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L891))

```lean
theorem size_tree [Binomial4 p] (evals : ByteArray) (ω s : FastField p) (z : Ext4 p)
    (width lo hi : ℕ) (h)
    (depth : ℕ) : (tree evals ω s z width lo hi h depth).size = width
```

`Montgomery.Native32.size_interpolateCosetPacked` (theorem, [line 898](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L898))

```lean
theorem size_interpolateCosetPacked [Binomial4 p] [PackedInterpolation p] (logN : ℕ)
    (ω s : FastField p) (width : ℕ) (evals : ByteArray)
    (z : Ext4 p) (logTasks : ℕ) :
    (interpolateCosetPacked logN ω s width evals z logTasks).size = width
```

`Montgomery.Native32.toSpec_interpolateCosetPacked` (theorem, [line 910](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean#L910))

> If column `j` of the words holds the values of `pⱼ`, of degree below `n`, on the coset
> `s · ⟨ω⟩`, and `z` lies outside the coset, then output `j` is `pⱼ(z)`.

```lean
theorem toSpec_interpolateCosetPacked [Binomial4 p] [PackedInterpolation p]
    (D : CPolynomial.NTT.Domain (FastField p))
    (s : FastField p) (hs : s ≠ 0) (width : ℕ) (evals : ByteArray) (z : Ext4 p) (logTasks : ℕ)
    (hz : Ext4.toSpec z ^ D.n ≠ algebraMap (FastField p) (Ext4.Spec p) s ^ D.n)
    (f : Fin width → (FastField p)[X]) (hf : ∀ j, (f j).degree < D.n)
    (hevals : ∀ (i : D.Idx) (j : Fin width),
      (decodeWords p evals).getD (i * width + j) 0 = (f j).eval (s * D.node i))
    (j : Fin width) :
    Ext4.toSpec ((interpolateCosetPacked D.logN D.omega s width evals z logTasks)[j.val]'(by
      rw [size_interpolateCosetPacked]; exact j.isLt)) =
      Polynomial.aeval (Ext4.toSpec z) (f j)
```

## Depends on

- [Coset interpolation over packed words](interpolatecosetpacked.md)

## Proof depends on

- [Word-storage refinement lemmas for the native FFT](../../../univariate/part-01/nttfast/packed/part-02/storagelemmas.md)

## Sources

- [CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/InterpolateCosetPackedCorrectness.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Montgomery.InterpolateCosetPackedCorrectness.json)
