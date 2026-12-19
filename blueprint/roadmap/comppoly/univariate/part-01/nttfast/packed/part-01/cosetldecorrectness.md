---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.forIn_dite_yield, CompPoly.CPolynomial.NTTFast.Packed.Native.leaf16_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leaf16_correct, CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords8_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords8_encode_at, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage8_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage4_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage2_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage1_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStageLoop_congr, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStageLoop_encode, CompPoly.CPolynomial.NTTFast.Packed.foldl_blocks_congr, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage8Loop_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage4Loop_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage2Loop_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage1Loop_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leaf16Blocks_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leafReversed_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.fill_mul16, CompPoly.CPolynomial.NTTFast.Packed.Native.fill_mul16Loop, CompPoly.CPolynomial.NTTFast.Packed.Native.mulWords_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.pair16Scaled_eq, CompPoly.CPolynomial.NTTFast.Packed.getD_firstLayer, CompPoly.CPolynomial.NTTFast.Packed.scaledCoeffs, CompPoly.CPolynomial.NTTFast.Packed.getD_scaledCoeffs, CompPoly.CPolynomial.NTTFast.Packed.Native.fill_pair16Scaled, CompPoly.CPolynomial.NTTFast.Packed.Native.fill_pair16ScaledLoop, CompPoly.CPolynomial.NTTFast.Packed.Native.pairsScaled_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leafReversed_odd, CompPoly.CPolynomial.NTTFast.Packed.LdePlan.low, CompPoly.CPolynomial.NTTFast.Packed.LdePlan.byte_bound_low, CompPoly.CPolynomial.NTTFast.Packed.LdePlan.byte_bound_inverse, CompPoly.CPolynomial.NTTFast.Packed.Native.columnCoefficients_encode, CompPoly.CPolynomial.NTTFast.Packed.size_cosetTable, CompPoly.CPolynomial.NTTFast.Packed.Native.cosetBlock_encode, CompPoly.CPolynomial.NTTFast.Packed.getD_cosetTable, CompPoly.CPolynomial.NTTFast.Packed.getD_block, CompPoly.CPolynomial.NTTFast.Packed.column, CompPoly.CPolynomial.NTTFast.Packed.ldeSpec, CompPoly.CPolynomial.NTTFast.Packed.flatMap_range_map, CompPoly.CPolynomial.NTTFast.Packed.joinRows_extract, CompPoly.CPolynomial.NTTFast.Packed.pow_div_mul_pow_min, CompPoly.CPolynomial.NTTFast.Packed.Native.gatherColumn_eq_column, CompPoly.CPolynomial.NTTFast.Packed.getD_extract_map_val, CompPoly.CPolynomial.NTTFast.Packed.rangesPerChunk_spec, CompPoly.CPolynomial.NTTFast.Packed.Native.transposeRows_rowChunks, CompPoly.CPolynomial.NTTFast.Packed.Native.cosetLde_eq, CompPoly.CPolynomial.NTTFast.Packed.Native.joinRows_cosetLde, CompPoly.CPolynomial.NTTFast.Packed.LdePlan.joinRows_cosetLde
statement: formalized
proof: formalized
---

# Correctness of the batched coset low-degree extension

`CompPoly.Univariate.NTTFast.Packed.CosetLdeCorrectness`, in [CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean), by Gregor Mitscha-Baude.

> Each column's coefficients are the unnormalized inverse transform of the column, and block `t`
> of its extension is the DIF transform of the coefficients scaled by coset table `bitrev t`. In
> the bit-reversed row order the blocks concatenate to the values of the column's interpolant on
> the coset `shift · ⟨ω⟩`; the transposes move columns and rows between them.

> ### Kernels

`CompPoly.CPolynomial.NTTFast.Packed.forIn_dite_yield` (theorem, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L39))

> A loop whose body guards a single update is a fold of the guarded update.

```lean
theorem forIn_dite_yield {α β : Type} (L : List α) (init : β) (c : α → β → Prop)
    [∀ x b, Decidable (c x b)] (f : ∀ x b, c x b → β) :
    (forIn (m := Id) L init fun x b ↦
      if h : c x b then pure (ForInStep.yield (f x b h)) else pure (ForInStep.yield b)) =
      pure (L.foldl (fun b x ↦ if h : c x b then f x b h else b) init)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leaf16_encode` (theorem, [line 51](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L51))

> The in-place final-layer word kernel agrees with its field expression graph.

```lean
theorem Native.leaf16_encode (t3 t2 t1 : Array (FastField p)) (i : USize) (a : Array
    (FastField p)) (h) :
    Native.leaf16 p (encode t3) (encode t2) (encode t1) i (encode a) h =
      encode (leaf16Field t3 t2 t1 i a)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leaf16_correct` (theorem, [line 65](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L65))

> The in-place final-layer kernel runs the four last DIF layers of its block.

```lean
theorem Native.leaf16_correct (t3 t2 t1 : Array (FastField p)) (i : USize) (a : Array
    (FastField p)) (h)
    (h3 : t3.getD 0 0 = 1) (h2 : t2.getD 0 0 = 1) (h1 : t1.getD 0 0 = 1) :
    Native.leaf16 p (encode t3) (encode t2) (encode t1) i (encode a) h =
      encode (Expressions.leaf16Stages t3 t2 t1 a i.toNat)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords8_encode` (theorem, [line 78](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L78))

> An eight-word store into encoded field values splices the values in.

```lean
theorem Native.storeWords8_encode (a : Array (FastField p)) (off : USize) (i : Nat)
    (ho : off.toNat = 4 * i) (hs : (encode a).size < USize.size) (hi : i + 8 ≤ a.size)
    (x0 x1 x2 x3 x4 x5 x6 x7 : FastField p) :
    Native.storeWords (encode a) off 8 x0.val x1.val x2.val x3.val x4.val x5.val x6.val x7.val
      0 0 0 0 0 0 0 0 = encode (splice a i #[x0, x1, x2, x3, x4, x5, x6, x7])
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords8_encode_at` (theorem, [line 91](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L91))

> An eight-word store from word `i + c` of encoded field values splices the values in.

```lean
theorem Native.storeWords8_encode_at (a : Array (FastField p)) (i c : USize)
    (hs : 4 * a.size < USize.size) (hi : i.toNat + c.toNat + 8 ≤ a.size)
    (x0 x1 x2 x3 x4 x5 x6 x7 : FastField p) :
    Native.storeWords (encode a) ((i + c) * 4) 8 x0.val x1.val x2.val x3.val x4.val
      x5.val x6.val x7.val 0 0 0 0 0 0 0 0 =
      encode (splice8 a (i.toNat + c.toNat) x0 x1 x2 x3 x4 x5 x6 x7)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage8_encode` (theorem, [line 104](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L104))

> The first stage kernel runs the first layer's model on its four blocks in turn.

```lean
theorem Native.leafStage8_encode (t a : Array (FastField p)) (i : USize) (h) :
    (Native.leafStage8 p (encode t) i (encode a) h).1 =
      encode (Expressions.leafStage8Field t (i.toNat + 48)
        (Expressions.leafStage8Field t (i.toNat + 32)
          (Expressions.leafStage8Field t (i.toNat + 16)
            (Expressions.leafStage8Field t i.toNat a))))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage4_encode` (theorem, [line 128](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L128))

> The second stage kernel runs the second layer's model on its four blocks in turn.

```lean
theorem Native.leafStage4_encode (t a : Array (FastField p)) (i : USize) (h) :
    (Native.leafStage4 p (encode t) i (encode a) h).1 =
      encode (Expressions.leafStage4Field t (i.toNat + 48)
        (Expressions.leafStage4Field t (i.toNat + 32)
          (Expressions.leafStage4Field t (i.toNat + 16)
            (Expressions.leafStage4Field t i.toNat a))))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage2_encode` (theorem, [line 152](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L152))

> The third stage kernel runs the third layer's model on its four blocks in turn.

```lean
theorem Native.leafStage2_encode (t a : Array (FastField p)) (i : USize) (h) :
    (Native.leafStage2 p (encode t) i (encode a) h).1 =
      encode (Expressions.leafStage2Field t (i.toNat + 48)
        (Expressions.leafStage2Field t (i.toNat + 32)
          (Expressions.leafStage2Field t (i.toNat + 16)
            (Expressions.leafStage2Field t i.toNat a))))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage1_encode` (theorem, [line 176](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L176))

> The last stage kernel runs the last layer's model on its four blocks in turn.

```lean
theorem Native.leafStage1_encode (t : ByteArray) (a : Array (FastField p)) (i : USize) (h) :
    (Native.leafStage1 p t i (encode a) h).1 =
      encode (Expressions.leafStage1Field (i.toNat + 48)
        (Expressions.leafStage1Field (i.toNat + 32)
          (Expressions.leafStage1Field (i.toNat + 16)
            (Expressions.leafStage1Field i.toNat a))))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStageLoop_congr` (theorem, [line 198](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L198))

> The stage loop depends only on the buffer's value.

```lean
theorem Native.leafStageLoop_congr {K : Nat}
    {k : (t : ByteArray) → (i : USize) → (b : ByteArray) → Native.LeafStageFits b t i K →
      Native.Buf b.size}
    {t : ByteArray} {count : Nat} {i : USize} {b b' : ByteArray} (h) (e : b = b') :
    Native.leafStageLoop K k t count i b h = Native.leafStageLoop K k t count i b' (e ▸ h)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStageLoop_encode` (theorem, [line 208](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L208))

> A stage loop whose kernel runs `F` on its four blocks in turn runs `F` on blocks
> `4 g, …, 4 (g + count) - 1`.

```lean
theorem Native.leafStageLoop_encode {K : Nat}
    (k : (t : ByteArray) → (i : USize) → (b : ByteArray) → Native.LeafStageFits b t i K →
      Native.Buf b.size)
    (t : ByteArray) (F : Array (FastField p) → Nat → Array (FastField p))
    (hk : ∀ i (b : Array (FastField p)) h, (k t i (encode b) h).1 =
      encode (F (F (F (F b i.toNat) (i.toNat + 16)) (i.toNat + 32)) (i.toNat + 48))) :
    ∀ (count g : Nat) (i : USize) (b : Array (FastField p)) (h), i.toNat = 64 * g →
      Native.leafStageLoop K k t count i (encode b) h =
        encode ((List.range' (4 * g) (4 * count)).foldl (fun b blk ↦ F b (blk * 16)) b)
```

`CompPoly.CPolynomial.NTTFast.Packed.foldl_blocks_congr` (theorem, [line 238](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L238))

> A fold of block operations agreeing with `G` on arrays of the original size is the fold of
> `G`.

```lean
theorem foldl_blocks_congr (F G : Array (FastField p) → Nat → Array (FastField p)) (n : Nat)
    (a : Array (FastField p)) (hn : n * 16 ≤ a.size)
    (hFG : ∀ b base, base + 16 ≤ b.size → F b base = G b base)
    (hG : ∀ b base, base + 16 ≤ b.size → (G b base).size = b.size) :
    (List.range n).foldl (fun b blk ↦ F b (blk * 16)) a =
      (List.range n).foldl (fun b blk ↦ G b (blk * 16)) a
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage8Loop_encode` (theorem, [line 258](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L258))

> The first stage's pass over `4 count` blocks is the first final layer on each block.

```lean
theorem Native.leafStage8Loop_encode (t a : Array (FastField p)) (count : Nat) (h) :
    Native.leafStageLoop 8 (Native.leafStage8 p) (encode t) count 0 (encode a) h =
      encode ((List.range (4 * count)).foldl (fun b blk ↦ layer16_8 t b (blk * 16)) a)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage4Loop_encode` (theorem, [line 271](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L271))

> The second stage's pass over `4 count` blocks is the second final layer on each block.

```lean
theorem Native.leafStage4Loop_encode (t a : Array (FastField p)) (count : Nat) (h) :
    Native.leafStageLoop 4 (Native.leafStage4 p) (encode t) count 0 (encode a) h =
      encode ((List.range (4 * count)).foldl (fun b blk ↦ layer16_4 t b (blk * 16)) a)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage2Loop_encode` (theorem, [line 284](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L284))

> The third stage's pass over `4 count` blocks is the third final layer on each block.

```lean
theorem Native.leafStage2Loop_encode (t a : Array (FastField p)) (count : Nat) (h) :
    Native.leafStageLoop 2 (Native.leafStage2 p) (encode t) count 0 (encode a) h =
      encode ((List.range (4 * count)).foldl (fun b blk ↦ layer16_2 t b (blk * 16)) a)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage1Loop_encode` (theorem, [line 297](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L297))

> The last stage's pass over `4 count` blocks is the last final layer on each block.

```lean
theorem Native.leafStage1Loop_encode (t : ByteArray) (a : Array (FastField p)) (count : Nat) (h) :
    Native.leafStageLoop 0 (Native.leafStage1 p) t count 0 (encode a) h =
      encode ((List.range (4 * count)).foldl (fun b blk ↦ layer16_1 #[1] b (blk * 16)) a)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leaf16Blocks_encode` (theorem, [line 310](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L310))

> The final layers of `blocks` sixteen-word blocks.

```lean
theorem Native.leaf16Blocks_encode (t3 t2 t1 : Array (FastField p)) (blocks : Nat) (a : Array
    (FastField p))
    (ha : 4 * a.size < USize.size) (hs : blocks * 16 ≤ a.size)
    (ht3 : t3.size = 8) (ht2 : t2.size = 4) (ht1 : t1.size = 2)
    (h3 : t3.getD 0 0 = 1) (h2 : t2.getD 0 0 = 1) (h1 : t1.getD 0 0 = 1) :
    Native.leaf16Blocks p (encode t3) (encode t2) (encode t1) blocks (encode a) =
      encode ((List.range blocks).foldl (fun b block ↦
        Expressions.leaf16Stages t3 t2 t1 b (block * 16)) a)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafReversed_encode` (theorem, [line 355](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L355))

> A DIF-order leaf is the mixed radix-four DIF stages.

```lean
theorem Native.leafReversed_encode (D : NTT.Domain (FastField p)) (tw : Array (Array
    (FastField p))) (X : Array (FastField p))
    (htw : TwiddleSizes D.logN tw) (hone : TwiddleOnes D.logN tw) (hs : X.size = D.n)
    (hu : 4 * D.n < USize.size) :
    Native.leafReversed p (tw.map encode) D.logN (encode X) =
      encode (Plan.runStagesDIFRadix4WithTwiddles D tw X)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.fill_mul16` (theorem, [line 395](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L395))

> The sixteen-word product kernel fills its words with the products.

```lean
theorem Native.fill_mul16 (t a : Array (FastField p)) (i : USize) (N : Nat)
    (hN : 4 * N < USize.size)
    (hi : i.toNat + 16 ≤ N) (h) :
    Native.Fill (fun k ↦ (t.getD k 0 * a.getD k 0).val) (fun k ↦ i.toNat ≤ k ∧ k < i.toNat + 16)
      N (fun b ↦ Native.mul16 p (encode t) (encode a) i b h)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.fill_mul16Loop` (theorem, [line 406](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L406))

> The checked product loop fills its `16 * count` words with the products.

```lean
theorem Native.fill_mul16Loop (t a : Array (FastField p)) (N : Nat) (hN : 4 * N < USize.size) :
    ∀ (count : Nat) (i : USize) (h), i.toNat + 16 * count ≤ N →
    Native.Fill (fun k ↦ (t.getD k 0 * a.getD k 0).val)
      (fun k ↦ i.toNat ≤ k ∧ k < i.toNat + 16 * count) N
      (fun b ↦ Native.mul16Loop p (encode t) (encode a) count i b h)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.mulWords_encode` (theorem, [line 432](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L432))

> Products of the first `n` coordinates.

```lean
theorem Native.mulWords_encode (t a : Array (FastField p)) (n : Nat) (ht : n ≤ t.size)
    (ha : n ≤ a.size)
    (hts : 4 * t.size < USize.size) (has : 4 * a.size < USize.size) :
    Native.mulWords p (encode t) (encode a) n =
      encode (Array.ofFn (n := n) fun i ↦ t.getD i.val 0 * a.getD i.val 0)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pair16Scaled_eq` (theorem, [line 466](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L466))

> The scaled out-of-place radix-two kernel stores its sixteen sums and sixteen differences.

```lean
theorem Native.pair16Scaled_eq (w T c : Array (FastField p)) (j i0 i1 : USize) (out : ByteArray)
    (h) :
    Native.pair16Scaled p (encode w) (encode T) (encode c) j i0 i1 out h =
      let x (k : Nat) := T.getD (i0.toNat + k) 0 * c.getD (i0.toNat + k) 0
      let y (k : Nat) := T.getD (i1.toNat + k) 0 * c.getD (i1.toNat + k) 0
      let s (k : Nat) := (x k + y k).val
      let d (k : Nat) := (w.getD (j.toNat + k) 0 * (x k - y k)).val
      Native.write16U (Native.write16U out i0 (s 0) (s 1) (s 2) (s 3) (s 4) (s 5) (s 6) (s 7)
        (s 8) (s 9) (s 10) (s 11) (s 12) (s 13) (s 14) (s 15)) i1 (d 0) (d 1) (d 2) (d 3) (d 4)
        (d 5) (d 6) (d 7) (d 8) (d 9) (d 10) (d 11) (d 12) (d 13) (d 14) (d 15)
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_firstLayer` (theorem, [line 480](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L480))

> The coordinates of the first radix-two DIF layer of `X` with half `h`.

```lean
theorem getD_firstLayer (w X : Array (FastField p)) (h : Nat) (hX : X.size = 2 * h) (k : Nat) :
    (Plan.butterflyDIFInner w h 0 0 h X).getD k 0 =
      if k < h then X.getD k 0 + X.getD (h + k) 0
      else if k < 2 * h then w.getD (k - h) 0 * (X.getD (k - h) 0 - X.getD k 0)
      else 0
```

`CompPoly.CPolynomial.NTTFast.Packed.scaledCoeffs` (abbreviation, [line 494](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L494))

> The products `T ⊙ c` of the first `n` coordinates.

```lean
abbrev scaledCoeffs (T c : Array (FastField p)) (n : Nat) : Array (FastField p)
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_scaledCoeffs` (theorem, [line 497](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L497))

```lean
theorem getD_scaledCoeffs (T c : Array (FastField p)) (n i : Nat) (hi : i < n) :
    (scaledCoeffs T c n).getD i 0 = T.getD i 0 * c.getD i 0
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.fill_pair16Scaled` (theorem, [line 502](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L502))

> The scaled radix-two kernel at butterfly `j` fills its words of the first layer of `T ⊙ c`.

```lean
theorem Native.fill_pair16Scaled (w T c : Array (FastField p)) (h N : Nat) (hU j : USize)
    (hhU : hU.toNat = h) (hN : 4 * N < USize.size) (hj : j.toNat + 16 ≤ h) (hNh : 2 * h ≤ N)
    (hb) :
    Native.Fill (fun k ↦ ((Plan.butterflyDIFInner w h 0 0 h (scaledCoeffs T c (2 * h))).getD k
        0).val)
      (fun k ↦ (j.toNat ≤ k ∧ k < j.toNat + 16) ∨ (j.toNat + h ≤ k ∧ k < j.toNat + h + 16)) N
      (fun b ↦ Native.pair16Scaled p (encode w) (encode T) (encode c) j j (j + hU) b hb)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.fill_pair16ScaledLoop` (theorem, [line 530](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L530))

> The checked scaled radix-two loop fills its butterflies' words of the first layer of
> `T ⊙ c`.

```lean
theorem Native.fill_pair16ScaledLoop (w T c : Array (FastField p)) (h N : Nat) (hU : USize)
    (hhU : hU.toNat = h) (hN : 4 * N < USize.size) (hNh : 2 * h ≤ N) :
    ∀ (n : Nat) (j : USize) (hb), j.toNat + 16 * n ≤ h →
    Native.Fill (fun k ↦ ((Plan.butterflyDIFInner w h 0 0 h (scaledCoeffs T c (2 * h))).getD k
        0).val)
      (fun k ↦ (j.toNat ≤ k ∧ k < j.toNat + 16 * n) ∨
        (j.toNat + h ≤ k ∧ k < j.toNat + h + 16 * n)) N
      (fun b ↦ Native.pair16ScaledLoop p (encode w) (encode T) (encode c) hU n j b hb)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.pairsScaled_encode` (theorem, [line 564](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L564))

> The scaled out-of-place radix-two pass is the first DIF layer of `T ⊙ c`.

```lean
theorem Native.pairsScaled_encode (w T c : Array (FastField p)) (h : Nat) (hw : h ≤ w.size)
    (hT : 2 * h ≤ T.size) (hc : 2 * h ≤ c.size) (hws : 4 * w.size < USize.size)
    (hTs : 4 * T.size < USize.size) (hcs : 4 * c.size < USize.size) :
    Native.pairsScaled p (encode w) (encode T) (encode c) h =
      encode (Plan.butterflyDIFInner w h 0 0 h (scaledCoeffs T c (2 * h)))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafReversed_odd` (theorem, [line 633](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L633))

> An odd leaf in DIF order is its radix-two layer, then `leafReversedOdd`.

```lean
theorem Native.leafReversed_odd (tw : Array ByteArray) (m : Nat) (hm : m % 2 = 1)
    (a : ByteArray) :
    Native.leafReversed p tw m a = Native.leafReversedOdd p tw m
      (Native.pairs p (tw.getD (m - 1) .empty) (2 ^ (m - 1)) 0 0 (2 ^ (m - 1)) a)
```

> ### Column transforms

`CompPoly.CPolynomial.NTTFast.Packed.LdePlan.low` (abbreviation, [line 644](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L644))

> The subgroup of order `2 ^ logH`, the domain of the input columns.

```lean
abbrev LdePlan.low (P : LdePlan p) : NTT.Domain (FastField p)
```

`CompPoly.CPolynomial.NTTFast.Packed.LdePlan.byte_bound_low` (theorem, [line 647](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L647))

> Packed columns fit machine indices.

```lean
theorem LdePlan.byte_bound_low (P : LdePlan p) : 4 * P.low.n < USize.size
```

`CompPoly.CPolynomial.NTTFast.Packed.LdePlan.byte_bound_inverse` (theorem, [line 653](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L653))

> Packed columns fit machine indices, stated for the inverse domain.

```lean
theorem LdePlan.byte_bound_inverse (P : LdePlan p) : 4 * P.low.inverse.n < USize.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.columnCoefficients_encode` (theorem, [line 660](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L660))

> A column's coefficients, scaled by `h`, are its unnormalized inverse transform.

```lean
theorem Native.columnCoefficients_encode (P : LdePlan p) (col : Array (FastField p))
    (hs : col.size = 2 ^ P.logH) :
    Native.columnCoefficients P (encode col) =
      encode (NTT.Forward.forwardSpec P.low.inverse col)
```

`CompPoly.CPolynomial.NTTFast.Packed.size_cosetTable` (theorem, [line 674](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L674))

> The coset tables have one entry per row.

```lean
theorem size_cosetTable (D : NTT.Domain (FastField p)) (bits : Nat) (shift : FastField p)
    (c : Nat) :
    (cosetTable D bits shift c).size = 2 ^ (D.logN - bits)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.cosetBlock_encode` (theorem, [line 681](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L681))

> Block `t` of a column's extension is the DIF transform of its coefficients, scaled by coset
> table `bitrev t`.

```lean
theorem Native.cosetBlock_encode (P : LdePlan p) (c : Array (FastField p))
    (hc : c.size = 2 ^ P.logH) (t : Nat) :
    Native.cosetBlock P (encode c) t = encode (difSpec P.low (Array.ofFn (n := 2 ^ P.logH) fun i ↦
      (cosetTable P.domain P.bits P.shift (NTT.Transform.bitRevNat P.bits t)).getD i.val 0 *
        c.getD i.val 0))
```

> ### Values on the coset

`CompPoly.CPolynomial.NTTFast.Packed.getD_cosetTable` (theorem, [line 728](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L728))

> Coset table `c` holds `(1 / h) · (shift · ω ^ c) ^ l`.

```lean
theorem getD_cosetTable (D : NTT.Domain (FastField p)) (bits : Nat) (shift : FastField p)
    (c l : Nat)
    (hl : l < 2 ^ (D.logN - bits)) :
    (cosetTable D bits shift c).getD l 0 =
      ((2 ^ (D.logN - bits) : Nat) : FastField p)⁻¹ * (shift * D.omega ^ c) ^ l
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_block` (theorem, [line 739](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L739))

> Entry `i` of block `t` of a column's extension is the column's interpolant on the subgroup
> of order `h` at `shift · ω ^ bitrev (h t + i)`.

```lean
theorem getD_block (P : LdePlan p) (col : Vector (FastField p) (2 ^ P.logH)) (t i : Nat)
    (hi : i < 2 ^ P.logH) :
    (difSpec P.low (Array.ofFn (n := 2 ^ P.logH) fun l ↦
      (cosetTable P.domain P.bits P.shift (NTT.Transform.bitRevNat P.bits t)).getD l.val 0 *
        (NTT.Forward.forwardSpec P.low.inverse col.toArray).getD l.val 0)).getD i 0 =
      (CPolynomial.CLagrange.interpolatePow (P.domain.omega ^ 2 ^ P.bits) col).eval
        (P.shift * P.domain.omega ^
          NTT.Transform.bitRevNat P.domain.logN (2 ^ P.logH * t + i))
```

> ### Specification

`CompPoly.CPolynomial.NTTFast.Packed.column` (definition, [line 792](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L792))

> Column `j` of a row-major matrix of width `w` with `h` rows.

```lean
def column (M : Array (FastField p)) (w h j : Nat) : Vector (FastField p) h
```

`CompPoly.CPolynomial.NTTFast.Packed.ldeSpec` (definition, [line 798](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L798))

> The low-degree extension of a row-major matrix `M` of width `w` in commitment order: entry
> `(r, j)` is column `j`'s interpolant on the subgroup of order `h = 2 ^ logH` at
> `shift · ω ^ bitrev r`, where `ω` generates the subgroup of order `2 ^ logN`.

```lean
def ldeSpec (P : LdePlan p) (w : Nat) (M : Array (FastField p)) : Array (FastField p)
```

> ### Assembly

`CompPoly.CPolynomial.NTTFast.Packed.flatMap_range_map` (theorem, [line 807](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L807))

> A grid of tasks in row order.

```lean
theorem flatMap_range_map {α : Type*} (a b : Nat) (f : Nat → Nat → α) :
    (Array.range a).flatMap (fun t ↦ (Array.range b).map (f t)) =
      (Array.range (a * b)).map fun c ↦ f (c / b) (c % b)
```

`CompPoly.CPolynomial.NTTFast.Packed.joinRows_extract` (theorem, [line 826](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L826))

> Joining consecutive ranges of an array packs the array.

```lean
theorem joinRows_extract (S : Array (FastField p)) (K L : Nat) (hS : S.size = K * L) :
    Native.joinRows ((Array.range K).map fun c ↦ encode (S.extract (c * L) (c * L + L))) =
      encode S
```

`CompPoly.CPolynomial.NTTFast.Packed.pow_div_mul_pow_min` (theorem, [line 846](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L846))

> A power of two split into `2 ^ min k a` equal parts.

```lean
theorem pow_div_mul_pow_min (a k : Nat) : 2 ^ a / 2 ^ min k a * 2 ^ min k a = 2 ^ a
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.gatherColumn_eq_column` (theorem, [line 851](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L851))

> Column `c0 + j` from the transposed row ranges of columns `c0, …, c0 + n - 1` of a packed
> matrix.

```lean
theorem Native.gatherColumn_eq_column (M : Array (FastField p)) (w c0 n h R rows j : Nat)
    (hn : c0 + n ≤ w) (hj : j < n) (hR : R * rows = h) (hM : M.size = h * w)
    (hs : 4 * M.size < USize.size) :
    Native.gatherColumn ((Array.range R).map fun k ↦
      Native.transposeRows (encode M) w c0 n (k * rows) rows) rows j =
      encode (column M w h (c0 + j)).toArray
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_extract_map_val` (theorem, [line 866](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L866))

> Entry `i` of a slice is entry `a + i` of the array, inside the slice.

```lean
theorem getD_extract_map_val (M : Array (FastField p)) (a b i : Nat) (hb : b ≤ M.size)
    (hi : a + i < b) :
    ((M.extract a b).map Subtype.val).getD i 0 = (M.map Subtype.val).getD (a + i) 0
```

`CompPoly.CPolynomial.NTTFast.Packed.rangesPerChunk_spec` (theorem, [line 877](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L877))

> The split of `2 ^ k` input chunks into `2 ^ k · q` row ranges of `rows` rows: `2 ^ r` ranges
> for `r = max k (min 4 logH)`.

```lean
theorem rangesPerChunk_spec (logH k : Nat) (hk : k ≤ logH) :
    0 < Native.rangesPerChunk logH (2 ^ k) ∧
      2 ^ k * Native.rangesPerChunk logH (2 ^ k) *
        (2 ^ logH / (2 ^ k * Native.rangesPerChunk logH (2 ^ k))) = 2 ^ logH ∧
      Native.rangesPerChunk logH (2 ^ k) *
        (2 ^ logH / (2 ^ k * Native.rangesPerChunk logH (2 ^ k))) = 2 ^ (logH - k)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.transposeRows_rowChunks` (theorem, [line 894](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L894))

> A row range of a chunk transposes as the same rows of the whole matrix.

```lean
theorem Native.transposeRows_rowChunks (M : Array (FastField p)) (w c0 n logH k q rows : Nat)
    (hn : c0 + n ≤ w) (hM : M.size = 2 ^ logH * w) (hk : k ≤ logH) (hq0 : 0 < q)
    (hq : q * rows = 2 ^ (logH - k)) (hs : 4 * M.size < USize.size) (j : Nat)
    (hj : j < 2 ^ k * q) :
    Native.transposeRows ((Native.rowChunks M w logH k).getD (j / q) .empty) w c0 n
      (j % q * rows) rows = Native.transposeRows (encode M) w c0 n (j * rows) rows
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.cosetLde_eq` (theorem, [line 954](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L954))

> The extension of a packed row-major matrix `M` of width `w`, given in `2 ^ k` chunks of rows,
> is the packed specification, in row chunks: chunk `c` holds rows `c · L, …` with
> `L = 2 ^ logH / chunkCount logH`.

```lean
theorem Native.cosetLde_eq (P : LdePlan p) (w : Nat) (M : Array (FastField p)) (k : Nat)
    (hk : k ≤ P.logH) (hM : M.size = 2 ^ P.logH * w)
    (hu : 4 * (2 ^ P.domain.logN * w) < USize.size) :
    Native.cosetLde P w (Native.rowChunks M w P.logH k) =
      (Array.range (2 ^ P.bits * Native.chunkCount P.logH)).map fun c ↦
        encode ((ldeSpec P w M).extract (c * (2 ^ P.logH / Native.chunkCount P.logH * w))
          (c * (2 ^ P.logH / Native.chunkCount P.logH * w) +
            2 ^ P.logH / Native.chunkCount P.logH * w))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.joinRows_cosetLde` (theorem, [line 1077](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L1077))

> **The batched coset LDE is correct.** Joined, the row chunks of the extension of a packed
> row-major matrix `M` of width `w` and `2 ^ logH` rows, given in `2 ^ k` chunks of rows, are the
> packed specification: row `r` holds
> every column's interpolant on the subgroup of order `2 ^ logH`, evaluated at
> `shift · ω ^ bitrev r`.

```lean
theorem Native.joinRows_cosetLde (P : LdePlan p) (w : Nat) (M : Array (FastField p)) (k : Nat)
    (hk : k ≤ P.logH) (hM : M.size = 2 ^ P.logH * w)
    (hu : 4 * (2 ^ P.domain.logN * w) < USize.size) :
    Native.joinRows (Native.cosetLde P w (Native.rowChunks M w P.logH k)) =
      encode (ldeSpec P w M)
```

`CompPoly.CPolynomial.NTTFast.Packed.LdePlan.joinRows_cosetLde` (theorem, [line 1094](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean#L1094))

> `Native.joinRows_cosetLde` for the compiled extension.

```lean
theorem LdePlan.joinRows_cosetLde [PackedCosetLde p] (P : LdePlan p) (w : Nat)
    (M : Array (FastField p)) (k : Nat) (hk : k ≤ P.logH) (hM : M.size = 2 ^ P.logH * w)
    (hu : 4 * (2 ^ P.domain.logN * w) < USize.size) :
    Native.joinRows (P.cosetLde w (Native.rowChunks M w P.logH k)) = encode (ldeSpec P w M)
```

## Depends on

- [Correctness of the coset LDE transposes](cosetldetransposes.md)
- [Mathematical correctness of the fused final layers](kernelcorrectness.md)
- [Field-level models of the packed scalar kernels (KernelModels)](kernelmodels.md)
- [The final DIF layers one at a time](../part-02/leafstages.md)
- [Shape and identity invariants of twiddle tables](../part-02/twiddles.md)

## Proof depends on

- [Correctness of the fused final leaf layers](../part-02/nativelastcorrectness.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/CosetLdeCorrectness.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.CosetLdeCorrectness.json)
