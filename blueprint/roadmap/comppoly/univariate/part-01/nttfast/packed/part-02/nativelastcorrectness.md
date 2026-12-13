---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.FieldLine, CompPoly.CPolynomial.NTTFast.Packed.FieldLine.get, CompPoly.CPolynomial.NTTFast.Packed.laneLine, CompPoly.CPolynomial.NTTFast.Packed.leaf16Field_eq_laneLine, CompPoly.CPolynomial.NTTFast.Packed.getD_lit_line, CompPoly.CPolynomial.NTTFast.Packed.getD_leaf16Field_laneLine, CompPoly.CPolynomial.NTTFast.Packed.laneLine_get, CompPoly.CPolynomial.NTTFast.Packed.spliceHalf, CompPoly.CPolynomial.NTTFast.Packed.size_spliceHalf, CompPoly.CPolynomial.NTTFast.Packed.storeWords_half, CompPoly.CPolynomial.NTTFast.Packed.lineOffset, CompPoly.CPolynomial.NTTFast.Packed.pick8, CompPoly.CPolynomial.NTTFast.Packed.lineStores, CompPoly.CPolynomial.NTTFast.Packed.lastHalf_check_of, CompPoly.CPolynomial.NTTFast.Packed.lastHalf_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.spliceHalf_eq, CompPoly.CPolynomial.NTTFast.Packed.getD_spliceHalf, CompPoly.CPolynomial.NTTFast.Packed.size_lineStores, CompPoly.CPolynomial.NTTFast.Packed.getD_lineStores, CompPoly.CPolynomial.NTTFast.Packed.laneIndex, CompPoly.CPolynomial.NTTFast.Packed.pick8_lanes0, CompPoly.CPolynomial.NTTFast.Packed.pick8_lanes1, CompPoly.CPolynomial.NTTFast.Packed.lastVal, CompPoly.CPolynomial.NTTFast.Packed.lastTarget, CompPoly.CPolynomial.NTTFast.Packed.lastRevGo_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.lastRev_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.getD_leaf16Stages_outside, CompPoly.CPolynomial.NTTFast.Packed.lastVal_congr, CompPoly.CPolynomial.NTTFast.Packed.getD_fold_leafBlocks, CompPoly.CPolynomial.NTTFast.Packed.Native.lastRev_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.radix4Blocks_encode, CompPoly.CPolynomial.NTTFast.Packed.fieldLayers, CompPoly.CPolynomial.NTTFast.Packed.size_fieldLayers, CompPoly.CPolynomial.NTTFast.Packed.Native.leafLayers_encode, CompPoly.CPolynomial.NTTFast.Packed.fieldLayers_eq, CompPoly.CPolynomial.NTTFast.Packed.Native.leafNatural_encode
statement: formalized
proof: formalized
---

# Correctness of the fused final leaf layers

`CompPoly.Univariate.NTTFast.Packed.NativeLastCorrectness`, in [CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean), by Gregor Mitscha-Baude.

> `laneLine` is the field-level expression graph of one lane of `lastHalf`: the four final DIF
> layers of one sixteen-word block, exactly as in `leaf16Field`. A kernel call writes, for each
> `t < 16`, eight words of line `bitrev (16 c + t)` (`writeLines`); the batch loop covers every
> line once, so `lastRev` is the bit-reversed, optionally scaled result of the final layers.

`CompPoly.CPolynomial.NTTFast.Packed.FieldLine` (structure, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L39))

> Sixteen field coordinates.

```lean
structure FieldLine (p : ℕ) [Mont32Field p] where
  w0 : FastField p
  w1 : FastField p
  w2 : FastField p
  w3 : FastField p
  w4 : FastField p
  w5 : FastField p
  w6 : FastField p
  w7 : FastField p
  w8 : FastField p
  w9 : FastField p
  w10 : FastField p
  w11 : FastField p
  w12 : FastField p
  w13 : FastField p
  w14 : FastField p
  w15 : FastField p
```

`CompPoly.CPolynomial.NTTFast.Packed.FieldLine.get` (definition, [line 58](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L58))

> Coordinate `t` of a line.

```lean
def FieldLine.get (y : FieldLine p) : Nat → FastField p
```

`CompPoly.CPolynomial.NTTFast.Packed.laneLine` (definition, [line 77](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L77))

> The four final DIF layers of the block at `i`, as in `leaf16Field`.

```lean
def laneLine (t3 t2 t1 : Array (FastField p)) (i : USize)
    (b : Array (FastField p)) : FieldLine p
```

`CompPoly.CPolynomial.NTTFast.Packed.leaf16Field_eq_laneLine` (theorem, [line 82](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L82))

> The fused leaf kernel is the lane graph followed by one splice.

```lean
theorem leaf16Field_eq_laneLine (t3 t2 t1 : Array (FastField p)) (i : USize)
    (b : Array (FastField p)) :
    leaf16Field t3 t2 t1 i b = splice b i.toNat
      #[(laneLine t3 t2 t1 i b).w0, (laneLine t3 t2 t1 i b).w1, (laneLine t3 t2 t1 i b).w2,
        (laneLine t3 t2 t1 i b).w3, (laneLine t3 t2 t1 i b).w4, (laneLine t3 t2 t1 i b).w5,
        (laneLine t3 t2 t1 i b).w6, (laneLine t3 t2 t1 i b).w7, (laneLine t3 t2 t1 i b).w8,
        (laneLine t3 t2 t1 i b).w9, (laneLine t3 t2 t1 i b).w10, (laneLine t3 t2 t1 i b).w11,
        (laneLine t3 t2 t1 i b).w12, (laneLine t3 t2 t1 i b).w13, (laneLine t3 t2 t1 i b).w14,
        (laneLine t3 t2 t1 i b).w15]
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_lit_line` (theorem, [line 95](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L95))

> A literal line returns its coordinates.

```lean
theorem getD_lit_line (y : FieldLine p) (k : Nat) (hk : k < 16) :
    (#[y.w0, y.w1, y.w2, y.w3, y.w4, y.w5, y.w6, y.w7, y.w8, y.w9, y.w10, y.w11, y.w12, y.w13,
      y.w14, y.w15] : Array (FastField p)).getD k 0 = y.get k
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_leaf16Field_laneLine` (theorem, [line 101](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L101))

> Coordinate `t` of a lane is the fused kernel's coordinate `i + t`.

```lean
theorem getD_leaf16Field_laneLine (t3 t2 t1 : Array (FastField p)) (i : USize)
    (b : Array (FastField p)) (hi : i.toNat + 16 ≤ b.size) (t : Nat) (ht : t < 16) :
    (leaf16Field t3 t2 t1 i b).getD (i.toNat + t) 0 = (laneLine t3 t2 t1 i b).get t
```

`CompPoly.CPolynomial.NTTFast.Packed.laneLine_get` (theorem, [line 113](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L113))

> Coordinate `t` of a lane is coordinate `i + t` of the four final DIF layers at `i`.

```lean
theorem laneLine_get (t3 t2 t1 : Array (FastField p)) (i : USize)
    (b : Array (FastField p)) (hi : i.toNat + 16 ≤ b.size)
    (h3 : t3.getD 0 0 = 1) (h2 : t2.getD 0 0 = 1) (h1 : t1.getD 0 0 = 1) (t : Nat)
    (ht : t < 16) :
    (laneLine t3 t2 t1 i b).get t =
      (Expressions.leaf16Stages t3 t2 t1 b i.toNat).getD (i.toNat + t) 0
```

`CompPoly.CPolynomial.NTTFast.Packed.spliceHalf` (definition, [line 123](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L123))

> Eight words stored at word `idx`, if they fit; a model of a guarded half-line store.

```lean
def spliceHalf (O : Array UInt32) (idx : Nat) (v0 v1 v2 v3 v4 v5 v6 v7 : UInt32) : Array UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.size_spliceHalf` (theorem, [line 129](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L129))

```lean
theorem size_spliceHalf (O : Array UInt32) (idx : Nat) (v0 v1 v2 v3 v4 v5 v6 v7 : UInt32) :
    (spliceHalf O idx v0 v1 v2 v3 v4 v5 v6 v7).size = O.size
```

`CompPoly.CPolynomial.NTTFast.Packed.storeWords_half` (theorem, [line 139](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L139))

> A half-line store into packed words.

```lean
theorem storeWords_half (O : Array UInt32) (off : USize) (idx : Nat) (ho : off.toNat = 4 * idx)
    (hs : (encode O).size < USize.size) (v0 v1 v2 v3 v4 v5 v6 v7 : UInt32) :
    Native.storeWords (encode O) off 8 v0 v1 v2 v3 v4 v5 v6 v7 0 0 0 0 0 0 0 0 =
      encode (spliceHalf O idx v0 v1 v2 v3 v4 v5 v6 v7)
```

`CompPoly.CPolynomial.NTTFast.Packed.lineOffset` (theorem, [line 156](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L156))

> The byte offset of half `half` of line `bitrev (16 c + T)`.

```lean
theorem lineOffset (mm : Nat) (hm : 0 < mm) (h32 : mm ≤ 32) (c T half : USize)
    (hT : T.toNat < 16) (hh : half.toNat < 2) (hc : 16 * c.toNat + 16 ≤ 2 ^ mm)
    (hu : 64 * 2 ^ mm < USize.size) :
    (4 * (16 * (reverse32 (16 * c + T).toUInt32 >>> (32 - mm).toUInt32).toUSize +
      8 * half)).toNat =
      4 * (16 * NTT.Transform.bitRevNat mm (16 * c.toNat + T.toNat) + 8 * half.toNat)
```

`CompPoly.CPolynomial.NTTFast.Packed.pick8` (definition, [line 184](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L184))

> Lane `k` of eight.

```lean
def pick8 (i0 i1 i2 i3 i4 i5 i6 i7 : USize) : Nat → USize
```

`CompPoly.CPolynomial.NTTFast.Packed.lineStores` (definition, [line 195](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L195))

> Half `half` of the sixteen lines `bitrev (16 c + t)`, word `8 half + k` from `val t k`.

```lean
def lineStores (O : Array UInt32) (mm c half : Nat) (val : Nat → Nat → UInt32) : Array UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.lastHalf_check_of` (theorem, [line 201](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L201))

> An output of `2 ^ mm` lines passes the output check of `lastHalf`.

```lean
theorem lastHalf_check_of (out : ByteArray) (mm : Nat) (half : USize) (hm : 0 < mm)
    (hm32 : mm < 32) (hh : half.toNat < 2) (hO : 64 * 2 ^ mm ≤ out.size)
    (hs : out.size < USize.size) :
    0 < (32 - mm).toUInt32 ∧ (32 - mm).toUInt32 < 32 ∧ half < 2 ∧
      (1 : USize) <<< (32 - (32 - mm).toUInt32).toUSize ≤ out.usize / 64
```

`CompPoly.CPolynomial.NTTFast.Packed.lastHalf_encodeWords` (theorem, [line 226](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L226))

> One kernel call stores the final layers of its eight lanes into sixteen half lines.

```lean
theorem lastHalf_encodeWords (t3 t2 t1 U : Array (FastField p)) (i0 i1 i2 i3 i4 i5 i6 i7 c
    half :
    USize) (mm : Nat) (f : FastField p) (sc : Bool) (O : Array UInt32)
    (hm : 0 < mm) (hm32 : mm < 32) (hh : half.toNat < 2) (hc : 16 * c.toNat + 16 ≤ 2 ^ mm)
    (hu : 64 * 2 ^ mm < USize.size) (hO : O.size = 16 * 2 ^ mm)
    (hs : (encode O).size < USize.size) (h) :
    Native.lastHalf p (encode t3) (encode t2) (encode t1) (encode U)
      i0 i1 i2 i3 i4 i5 i6 i7 c (32 - mm).toUInt32 half f.val sc (encode O) h =
      encode (lineStores O mm c.toNat half.toNat fun t k ↦
        Native.scaleWord p f.val sc
          ((laneLine t3 t2 t1 (pick8 i0 i1 i2 i3 i4 i5 i6 i7 k) U).get t).val)
```

`CompPoly.CPolynomial.NTTFast.Packed.spliceHalf_eq` (theorem, [line 297](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L297))

> In range, a half-line store is a splice of eight words.

```lean
theorem spliceHalf_eq (O : Array UInt32) (idx : Nat) (v0 v1 v2 v3 v4 v5 v6 v7 : UInt32)
    (hi : idx + 8 ≤ O.size) :
    spliceHalf O idx v0 v1 v2 v3 v4 v5 v6 v7 = splice O idx #[v0, v1, v2, v3, v4, v5, v6, v7]
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_spliceHalf` (theorem, [line 305](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L305))

> A stored half line changes exactly its eight words.

```lean
theorem getD_spliceHalf (O : Array UInt32) (idx : Nat) (g : Nat → UInt32) (hi : idx + 8 ≤ O.size)
    (n : Nat) :
    (spliceHalf O idx (g 0) (g 1) (g 2) (g 3) (g 4) (g 5) (g 6) (g 7)).getD n 0 =
      if idx ≤ n ∧ n < idx + 8 then g (n - idx) else O.getD n 0
```

`CompPoly.CPolynomial.NTTFast.Packed.size_lineStores` (theorem, [line 325](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L325))

```lean
theorem size_lineStores (O : Array UInt32) (mm c half : Nat) (val : Nat → Nat → UInt32) :
    (lineStores O mm c half val).size = O.size
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_lineStores` (theorem, [line 339](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L339))

> One kernel call: word `n` is set iff its line reverses into batch `c` and its half is
> `half`; then it is lane `n % 8` at coordinate `bitrev (n / 16) % 16`.

```lean
theorem getD_lineStores (O : Array UInt32) (mm c half : Nat) (val : Nat → Nat → UInt32)
    (hO : O.size = 16 * 2 ^ mm) (hc : 16 * c + 16 ≤ 2 ^ mm) (hh : half < 2) (n : Nat) :
    (lineStores O mm c half val).getD n 0 =
      if n < 16 * 2 ^ mm ∧ NTT.Transform.bitRevNat mm (n / 16) / 16 = c ∧ n % 16 / 8 = half then
        val (NTT.Transform.bitRevNat mm (n / 16) % 16) (n % 8)
      else O.getD n 0
```

`CompPoly.CPolynomial.NTTFast.Packed.laneIndex` (theorem, [line 414](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L414))

> A lane's word index.

```lean
theorem laneIndex (v Lw c : USize) (hv : v.toNat < 16) (hc : 16 * c.toNat + 16 ≤ Lw.toNat)
    (hL : 16 * Lw.toNat < USize.size) :
    (v * Lw + 16 * c).toNat = v.toNat * Lw.toNat + 16 * c.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.pick8_lanes0` (theorem, [line 425](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L425))

> Lane `k` of half `0` reads block `bitrev₄ k`.

```lean
theorem pick8_lanes0 (Lw c : USize) (hc : 16 * c.toNat + 16 ≤ Lw.toNat)
    (hL : 16 * Lw.toNat < USize.size) (k : Nat) (hk : k < 8) :
    (pick8 (0 * Lw + 16 * c) (8 * Lw + 16 * c) (4 * Lw + 16 * c) (12 * Lw + 16 * c)
        (2 * Lw + 16 * c)
      (10 * Lw + 16 * c) (6 * Lw + 16 * c) (14 * Lw + 16 * c) k).toNat =
      NTT.Transform.bitRevNat 4 k * Lw.toNat + 16 * c.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.pick8_lanes1` (theorem, [line 436](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L436))

> Lane `k` of half `1` reads block `bitrev₄ (8 + k)`.

```lean
theorem pick8_lanes1 (Lw c : USize) (hc : 16 * c.toNat + 16 ≤ Lw.toNat)
    (hL : 16 * Lw.toNat < USize.size) (k : Nat) (hk : k < 8) :
    (pick8 (1 * Lw + 16 * c) (9 * Lw + 16 * c) (5 * Lw + 16 * c) (13 * Lw + 16 * c)
        (3 * Lw + 16 * c)
      (11 * Lw + 16 * c) (7 * Lw + 16 * c) (15 * Lw + 16 * c) k).toNat =
      NTT.Transform.bitRevNat 4 (8 + k) * Lw.toNat + 16 * c.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.lastVal` (definition, [line 447](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L447))

> Coordinate `t` of the four final DIF layers of the block at `i`.

```lean
def lastVal (t3 t2 t1 U : Array (FastField p)) (i t : Nat) : FastField p
```

`CompPoly.CPolynomial.NTTFast.Packed.lastTarget` (definition, [line 452](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L452))

> The natural-order word `w` of a fused leaf: line `w / 16` reverses to block column
> `r / 16` and coordinate `r % 16`, and position `w % 16` reverses to block `bitrev₄ (w % 16)`.

```lean
def lastTarget (t3 t2 t1 U : Array (FastField p)) (mm : Nat) (f : FastField p)
    (sc : Bool) (w : Nat) : UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.lastRevGo_encodeWords` (theorem, [line 460](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L460))

> The batch loop: after batches `c, …, c + n - 1`, exactly the words whose lines reverse into
> them hold their final values.

```lean
theorem lastRevGo_encodeWords (t3 t2 t1 U : Array (FastField p)) (mm : Nat) (Lw : USize)
    (f : FastField p) (sc : Bool) (hb) (hL : Lw.toNat = 2 ^ mm) (hm : 0 < mm)
    (hm32 : mm < 32) (hu : 64 * 2 ^ mm < USize.size) (hU : U.size = 16 * 2 ^ mm)
    (h3 : t3.getD 0 0 = 1) (h2 : t2.getD 0 0 = 1) (h1 : t1.getD 0 0 = 1) :
    ∀ (n : Nat) (c : USize) (O : Array UInt32), O.size = 16 * 2 ^ mm →
      16 * (c.toNat + n) ≤ 2 ^ mm →
      ∃ O', Native.lastRevGo p (encode t3) (encode t2) (encode t1) (encode U) Lw
          (32 - mm).toUInt32 f.val sc hb n c (encode O) = encode O' ∧
        O'.size = O.size ∧ ∀ w, O'.getD w 0 =
          if w < 16 * 2 ^ mm ∧ c.toNat ≤ NTT.Transform.bitRevNat mm (w / 16) / 16 ∧
              NTT.Transform.bitRevNat mm (w / 16) / 16 < c.toNat + n then
            lastTarget t3 t2 t1 U mm f sc w
          else O.getD w 0
```

`CompPoly.CPolynomial.NTTFast.Packed.lastRev_encodeWords` (theorem, [line 545](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L545))

> The fused final layers of a leaf, in natural order.

```lean
theorem lastRev_encodeWords (t3 t2 t1 U : Array (FastField p)) (m : Nat) (f :
    FastField p)
    (sc : Bool) (hm : 8 ≤ m) (hm36 : m < 36) (hu : 4 * 2 ^ m < USize.size) (hU : U.size = 2 ^ m)
    (ht3 : t3.size = 8) (ht2 : t2.size = 4) (ht1 : t1.size = 2)
    (h3 : t3.getD 0 0 = 1) (h2 : t2.getD 0 0 = 1) (h1 : t1.getD 0 0 = 1) :
    Native.lastRev p (encode t3) (encode t2) (encode t1) (encode U) m f.val sc =
      encode (Array.ofFn (n := 2 ^ m) fun w ↦ lastTarget t3 t2 t1 U (m - 4) f sc w)
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_leaf16Stages_outside` (theorem, [line 587](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L587))

> The four final layers of a block leave the rest of the array unchanged.

```lean
theorem getD_leaf16Stages_outside (t3 t2 t1 a : Array (FastField p)) (base : Nat)
    (hs : base + 16 ≤ a.size) (k : Nat) (hk : ¬(base ≤ k ∧ k < base + 16)) :
    (Expressions.leaf16Stages t3 t2 t1 a base).getD k 0 = a.getD k 0
```

`CompPoly.CPolynomial.NTTFast.Packed.lastVal_congr` (theorem, [line 600](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L600))

> Inside its block, the four final layers depend only on the block's coordinates.

```lean
theorem lastVal_congr (t3 t2 t1 a a' : Array (FastField p)) (base : Nat)
    (hs : base + 16 ≤ a.size) (hs' : base + 16 ≤ a'.size) (hu : a.size < USize.size)
    (hagree : ∀ o < 16, a.getD (base + o) 0 = a'.getD (base + o) 0)
    (h3 : t3.getD 0 0 = 1) (h2 : t2.getD 0 0 = 1) (h1 : t1.getD 0 0 = 1) (t : Nat)
    (ht : t < 16) : lastVal t3 t2 t1 a base t = lastVal t3 t2 t1 a' base t
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_fold_leafBlocks` (theorem, [line 620](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L620))

> The fold of final-layer blocks, block by block.

```lean
theorem getD_fold_leafBlocks (t3 t2 t1 U : Array (FastField p)) (B : Nat)
    (hs : U.size = 16 * B) (hu : U.size < USize.size)
    (h3 : t3.getD 0 0 = 1) (h2 : t2.getD 0 0 = 1) (h1 : t1.getD 0 0 = 1) :
    ∀ K ≤ B,
      ((List.range K).foldl (fun b block ↦ Expressions.leaf16Stages t3 t2 t1 b (block * 16))
        U).size = U.size ∧ ∀ k < B, ∀ t < 16,
      ((List.range K).foldl (fun b block ↦ Expressions.leaf16Stages t3 t2 t1 b (block * 16))
        U).getD (16 * k + t) 0 =
        if k < K then lastVal t3 t2 t1 U (16 * k) t else U.getD (16 * k + t) 0
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.lastRev_encode` (theorem, [line 662](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L662))

> The fused final layers and reversal of a leaf are the natural-order read of its last two
> radix-four passes, as sixteen-word blocks.

```lean
theorem Native.lastRev_encode (t3 t2 t1 U : Array (FastField p)) (m : Nat)
    (f : FastField p) (sc : Bool) (hm : 8 ≤ m) (hm32 : m ≤ 32)
    (hu : 4 * 2 ^ m < USize.size) (hUs : U.size = 2 ^ m)
    (h3 : t3.size = 8) (h2 : t2.size = 4) (h1 : t1.size = 2)
    (o3 : t3.getD 0 0 = 1) (o2 : t2.getD 0 0 = 1) (o1 : t1.getD 0 0 = 1) :
    Native.lastRev p (encode t3) (encode t2) (encode t1) (encode U) m f.val sc =
      encode (decodedFields m ((List.range (2 ^ m / 16)).foldl (fun b block ↦
        Expressions.leaf16Stages t3 t2 t1 b (block * 16)) U) f sc)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.radix4Blocks_encode` (theorem, [line 723](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L723))

> The block loop packs the ordinary radix-four blocks.

```lean
theorem Native.radix4Blocks_encode (th tl : Array (FastField p)) (q blocks : Nat)
    (a : Array (FastField p))
    (ha : (encode a).size < USize.size)
    (hth : (encode th).size < USize.size) (htl : (encode tl).size < USize.size)
    (hthi : 2 * q ≤ th.size) (htli : q ≤ tl.size) (hbound : blocks * (4 * q) ≤ a.size) :
    Native.radix4Blocks p (encode th) (encode tl) q blocks (encode a) =
      encode (Plan.butterflyDIFRadix4Blocks th tl (4 * q) q blocks 0 a)
```

`CompPoly.CPolynomial.NTTFast.Packed.fieldLayers` (definition, [line 741](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L741))

> The field-array semantics of `leafLayers`.

```lean
def fieldLayers (tw : Array (Array (FastField p))) (m count : Nat)
    (X : Array (FastField p)) : Array (FastField p)
```

`CompPoly.CPolynomial.NTTFast.Packed.size_fieldLayers` (theorem, [line 751](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L751))

```lean
theorem size_fieldLayers (tw : Array (Array (FastField p))) (m count : Nat)
    (X : Array (FastField p)) : (fieldLayers tw m count X).size = X.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafLayers_encode` (theorem, [line 760](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L760))

> The leading leaf layers on packed words agree with their field-array semantics.

```lean
theorem Native.leafLayers_encode (tw : Array (Array (FastField p))) (m count : Nat)
    (X : Array (FastField p)) (hc : count ≤ m / 2) (htw : TwiddleSizes m tw)
    (hs : X.size = 2 ^ m) (hu : 4 * 2 ^ m < USize.size) :
    Native.leafLayers p (tw.map encode) m count (encode X) = encode (fieldLayers tw m count X)
```

`CompPoly.CPolynomial.NTTFast.Packed.fieldLayers_eq` (theorem, [line 798](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L798))

> All leaf layers are the mixed radix-four DIF stages.

```lean
theorem fieldLayers_eq (D : NTT.Domain (FastField p))
    (tw : Array (Array (FastField p))) (X : Array (FastField p)) (hs : X.size = D.n) :
    fieldLayers tw D.logN (D.logN / 2) X = Plan.runStagesDIFRadix4WithTwiddles D tw X
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafNatural_encode` (theorem, [line 838](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean#L838))

> A natural-order leaf is the natural-order read of the mixed radix-four DIF stages,
> optionally scaled.

```lean
theorem Native.leafNatural_encode (D : NTT.Domain (FastField p))
    (tw : Array (Array (FastField p))) (X : Array (FastField p))
    (f : FastField p) (sc : Bool) (htw : TwiddleSizes D.logN tw)
    (hone : TwiddleOnes D.logN tw) (hs : X.size = D.n) (hu : 4 * D.n < USize.size)
    (h32 : D.logN ≤ 32) :
    Native.leafNatural p (tw.map encode) D.logN f.val sc (encode X) =
      encode (decodedFields D.logN (Plan.runStagesDIFRadix4WithTwiddles D tw X) f sc)
```

## Depends on

- [Natural-order reads of a bit-reversed transform](../part-01/decoder.md)
- [Mathematical correctness of the fused final layers](../part-01/kernelcorrectness.md)
- [Field-level models of the packed scalar kernels (KernelModels)](../part-01/kernelmodels.md)
- [Fused final leaf layers and leaf reversal](nativelast.md)
- [Shape and identity invariants of twiddle tables](twiddles.md)

## Proof depends on

- [Bounds-proved radix-four DIF butterflies](../../butterfly.md)
- [Bit-reversal identities for interleaving reversed blocks](../part-01/bitreversal.md)
- [The bit-reversed DFT](../part-01/difspec.md)
- [Local layer independence and global stage fusion](locallayers.md)
- [Packed radix-four pass refinement](passrefinement.md)
- [Refinement of the packed radix-two loop](radix2refinement.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeLastCorrectness.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.NativeLastCorrectness.json)
