---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Native.one_shiftLeft_toNat, CompPoly.CPolynomial.NTTFast.Packed.Native.lastHalf_check, CompPoly.CPolynomial.NTTFast.Packed.Native.lastHalf_store, CompPoly.CPolynomial.NTTFast.Packed.Native.lastHalf_usize, CompPoly.CPolynomial.NTTFast.Packed.Native.lastHalf, CompPoly.CPolynomial.NTTFast.Packed.Native.laneBound, CompPoly.CPolynomial.NTTFast.Packed.Native.lastRevGo, CompPoly.CPolynomial.NTTFast.Packed.Native.lastRev, CompPoly.CPolynomial.NTTFast.Packed.Native.radix4Blocks, CompPoly.CPolynomial.NTTFast.Packed.Native.leafLayers, CompPoly.CPolynomial.NTTFast.Packed.Native.leafNatural, CompPoly.CPolynomial.NTTFast.Packed.Native.leaf16, CompPoly.CPolynomial.NTTFast.Packed.Native.LeafStageFits, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage_touch, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage_read, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage_twiddle, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage_store, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage8, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage4, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage2, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage1, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStageLoop, CompPoly.CPolynomial.NTTFast.Packed.Native.size_leafStageLoop, CompPoly.CPolynomial.NTTFast.Packed.Native.leaf16Blocks, CompPoly.CPolynomial.NTTFast.Packed.Native.leafReversed
statement: formalized
proof: formalized
---

# Fused final leaf layers and leaf reversal

`CompPoly.Univariate.NTTFast.Packed.NativeLast`, in [CompPoly/Univariate/NTTFast/Packed/NativeLast.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean), by Gregor Mitscha-Baude.

> The last four DIF layers of a leaf act inside sixteen-word blocks, and the leaf reversal then
> reads one word from each of sixteen blocks `L` words apart, `L = 2 ^ (m - 4)`. `lastHalf` runs
> both for eight such blocks at once, one block per vector lane, and writes eight words of each of
> sixteen natural-order lines; two calls per batch of sixteen block columns complete the lines.
>
> The layers above run as radix-four passes from the top; an odd leaf first runs its single
> radix-two layer, so every leaf of at least `2 ^ 8` words ends with the fused final layers.

`CompPoly.CPolynomial.NTTFast.Packed.Native.one_shiftLeft_toNat` (theorem, [line 29](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L29))

> `1 <<< k` on machine words, for `k < 32`.

```lean
theorem one_shiftLeft_toNat (k : USize) (hk : k.toNat < 32) :
    ((1 : USize) <<< k).toNat = 2 ^ k.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.lastHalf_check` (theorem, [line 38](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L38))

> The output check of `lastHalf` in natural numbers.

```lean
theorem lastHalf_check {out : ByteArray} {shift : UInt32} {half : USize}
    (h : 0 < shift ∧ shift < 32 ∧ half < 2 ∧
      (1 : USize) <<< (32 - shift).toUSize ≤ out.usize / 64) :
    0 < shift.toNat ∧ shift.toNat < 32 ∧ half.toNat < 2 ∧
      64 * 2 ^ (32 - shift.toNat) ≤ out.usize.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.lastHalf_store` (theorem, [line 56](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L56))

> Lines `y >>> shift` of sixteen words fit an output of `2 ^ (32 - shift)` lines.

```lean
theorem lastHalf_store {out : ByteArray} {shift : UInt32} {half : USize}
    (h : 0 < shift ∧ shift < 32 ∧ half < 2 ∧
      (1 : USize) <<< (32 - shift).toUSize ≤ out.usize / 64)
    (y : UInt32) :
    (4 * (16 * (y >>> shift).toUSize + 8 * half)).toNat + 4 * 8 ≤ out.size ∧
      (4 * (16 * (y >>> shift).toUSize + 8 * half)).toNat + 4 * 8 < USize.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.lastHalf_usize` (theorem, [line 84](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L84))

> An output with room for one line has room for the touched last word.

```lean
theorem lastHalf_usize {out : ByteArray} {shift : UInt32} {half : USize}
    (h : 0 < shift ∧ shift < 32 ∧ half < 2 ∧
      (1 : USize) <<< (32 - shift).toUSize ≤ out.usize / 64) :
    4 ≤ out.usize
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.lastHalf` (definition, [line 100](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L100))

> The last four DIF layers of the eight blocks at `i0, …, i7`, written to `out` as
> half `half` of the natural-order lines `bitrev (16 c + t)`: lane `k` supplies word
> `8 half + k` of each line, optionally scaled. The lanes are independent, so the compiler
> runs them as vector lanes.

```lean
def lastHalf (p : ℕ) [Mont32Field p] (t3 t2 t1 b : @& ByteArray) (i0 i1 i2 i3 i4 i5 i6 i7 c : USize)
    (shift : UInt32) (half : USize) (factor : UInt32) (scale : Bool) (out : ByteArray)
    (h : 4 * (i0.toNat + 15) + 3 < b.size ∧
      4 * (i1.toNat + 15) + 3 < b.size ∧
      4 * (i2.toNat + 15) + 3 < b.size ∧
      4 * (i3.toNat + 15) + 3 < b.size ∧
      4 * (i4.toNat + 15) + 3 < b.size ∧
      4 * (i5.toNat + 15) + 3 < b.size ∧
      4 * (i6.toNat + 15) + 3 < b.size ∧
      4 * (i7.toNat + 15) + 3 < b.size ∧
      b.size < USize.size ∧
      31 < t3.size ∧
      t3.size < USize.size ∧
      15 < t2.size ∧
      t2.size < USize.size ∧
      7 < t1.size ∧
      t1.size < USize.size) :
    ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.laneBound` (theorem, [line 124](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L124))

> Block `v`'s word index at batch `c` stays in range.

```lean
theorem laneBound (v : USize) (hv : v.toNat < 16) (Lw c : USize) (b : ByteArray)
    (hL : 64 * Lw.toNat ≤ b.size) (hb : b.size < USize.size)
    (hc : 16 * c.toNat + 16 ≤ Lw.toNat) : 4 * ((v * Lw + 16 * c).toNat + 15) + 3 < b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.lastRevGo` (definition, [line 137](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L137))

> Batches `c, …, c + n - 1` of sixteen block columns, both halves each.

```lean
def lastRevGo (p : ℕ) [Mont32Field p] (t3 t2 t1 b : @& ByteArray) (Lw : USize)
    (shift factor : UInt32) (scale : Bool)
    (hb : 64 * Lw.toNat ≤ b.size ∧ b.size < USize.size ∧ 31 < t3.size ∧ t3.size < USize.size ∧
      15 < t2.size ∧ t2.size < USize.size ∧ 7 < t1.size ∧ t1.size < USize.size) :
    Nat → USize → ByteArray → ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.lastRev` (definition, [line 178](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L178))

> The last four DIF layers of a `2 ^ m`-word leaf whose earlier layers are done, in natural
> order, optionally scaled. The output starts as a copy of the input, which the first store makes
> because the input stays borrowed; every word is then overwritten.

```lean
def lastRev (p : ℕ) [Mont32Field p] (t3 t2 t1 b : @& ByteArray) (m : Nat) (factor : UInt32)
    (scale : Bool) :
    ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.radix4Blocks` (definition, [line 191](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L191))

> `blocks` radix-four blocks of quarter `q`, the first at word `0`: for quarters of whole
> sixteen-cell batches one range check covers all blocks, otherwise each block checks its own.

```lean
def radix4Blocks (p : ℕ) [Mont32Field p] (th tl : @& ByteArray) (q blocks : Nat)
    (a : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafLayers` (definition, [line 208](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L208))

> The leading layers of a `2 ^ m`-word leaf: for odd `m` the radix-two top layer, then `count`
> radix-four passes.

```lean
def leafLayers (p : ℕ) [Mont32Field p] (tw : @& Array ByteArray) (m count : Nat)
    (a : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafNatural` (definition, [line 220](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L220))

> A complete `2 ^ m`-word leaf in natural order, optionally scaled. Leaves of at least `2 ^ 8`
> words end with the fused final layers, smaller ones with a scalar reversal.

```lean
def leafNatural (p : ℕ) [Mont32Field p] (tw : Array ByteArray) (m : Nat) (factor : UInt32)
    (scale : Bool)
    (a : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leaf16` (definition, [line 232](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L232))

> The last four DIF layers of the sixteen-word block at `i`, in place: the block's outputs stay
> in DIF (bit-reversed) order.

```lean
def leaf16 (p : ℕ) [Mont32Field p] (t3 t2 t1 : @& ByteArray) (i : USize) (b : ByteArray)
    (h : 4 * (i.toNat + 15) + 3 < b.size ∧ b.size < USize.size ∧
      31 < t3.size ∧ t3.size < USize.size ∧ 15 < t2.size ∧ t2.size < USize.size ∧
      7 < t1.size ∧ t1.size < USize.size) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.LeafStageFits` (abbreviation, [line 240](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L240))

> Four sixteen-word blocks from word `i` of `b`, and `K` twiddles in `t`: the range checks of a
> stage kernel.

```lean
abbrev LeafStageFits (b t : ByteArray) (i : USize) (K : Nat) : Prop
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage_touch` (theorem, [line 244](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L244))

> A stage kernel's buffer has room for the touched last word.

```lean
theorem leafStage_touch {b t : ByteArray} {i : USize} {K : Nat} (h : LeafStageFits b t i K) :
    4 ≤ b.usize
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage_read` (theorem, [line 253](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L253))

> Word `k` of a stage kernel's blocks fits its buffer, of the same size as `b`.

```lean
theorem leafStage_read {b t o : ByteArray} {i : USize} {K : Nat} (h : LeafStageFits b t i K)
    (ho : o.size = b.size) (k : Nat) (hk : k < 64) :
    4 * (i.toNat + (OfNat.ofNat k : USize).toNat) + 3 < o.size ∧ o.size < USize.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage_twiddle` (theorem, [line 261](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L261))

> Twiddle `k < K` of a stage kernel fits its table.

```lean
theorem leafStage_twiddle {b t : ByteArray} {i : USize} {K : Nat} (h : LeafStageFits b t i K)
    (k : Nat) (hk : k < K) (hk8 : k < 8) :
    4 * ((0 : USize).toNat + (OfNat.ofNat k : USize).toNat) + 3 < t.size ∧
      t.size < USize.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage_store` (theorem, [line 270](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L270))

> The eight words from word `i + c` of a stage kernel's blocks fit its buffer.

```lean
theorem leafStage_store {b t : ByteArray} {i : USize} {K : Nat} (h : LeafStageFits b t i K)
    (c : Nat) (hc : c + 8 ≤ 64) :
    ((i + OfNat.ofNat c) * 4).toNat + 4 * 8 ≤ b.size ∧
      ((i + OfNat.ofNat c) * 4).toNat + 4 * 8 < USize.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage8` (definition, [line 284](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L284))

> The first of the four final DIF layers in place on the four blocks from word `i`: words `k` and
> `k + 8` of a block, the difference times twiddle `k` of `t3`.

```lean
def leafStage8 (p : ℕ) [Mont32Field p] (t : @& ByteArray) (i : USize) (b : ByteArray)
    (h : LeafStageFits b t i 8) : Buf b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage4` (definition, [line 293](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L293))

> The second of the four final DIF layers in place: words `k` and `k + 4` of a half block, the
> difference times twiddle `k` of `t2`.

```lean
def leafStage4 (p : ℕ) [Mont32Field p] (t : @& ByteArray) (i : USize) (b : ByteArray)
    (h : LeafStageFits b t i 4) : Buf b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage2` (definition, [line 302](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L302))

> The third of the four final DIF layers in place: words `k` and `k + 2` of a quarter block, the
> difference times twiddle `k` of `t1`.

```lean
def leafStage2 (p : ℕ) [Mont32Field p] (t : @& ByteArray) (i : USize) (b : ByteArray)
    (h : LeafStageFits b t i 2) : Buf b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStage1` (definition, [line 310](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L310))

> The last DIF layer in place: words `2 k` and `2 k + 1`, without twiddles.

```lean
def leafStage1 (p : ℕ) [Mont32Field p] (t : @& ByteArray) (i : USize) (b : ByteArray)
    (h : LeafStageFits b t i 0) : Buf b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStageLoop` (definition, [line 317](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L317))

> `count` groups of four blocks from word `i` through the stage kernel `k`, after one range
> check.

```lean
def leafStageLoop (K : Nat)
    (k : (t : ByteArray) → (i : USize) → (b : ByteArray) → LeafStageFits b t i K → Buf b.size)
    (t : @& ByteArray) : (count : Nat) → (i : USize) → (b : ByteArray) →
    4 * (i.toNat + 64 * count) ≤ b.size ∧ b.size < USize.size ∧ 4 * K ≤ t.size ∧
      t.size < USize.size → ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.size_leafStageLoop` (theorem, [line 331](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L331))

> The stage loop keeps the buffer size.

```lean
theorem size_leafStageLoop (K : Nat)
    (k : (t : ByteArray) → (i : USize) → (b : ByteArray) → LeafStageFits b t i K → Buf b.size)
    (t : ByteArray) : ∀ (count : Nat) (i : USize) (b : ByteArray) (h),
    (leafStageLoop K k t count i b h).size = b.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leaf16Blocks` (definition, [line 342](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L342))

> `leaf16` on the blocks at words `0, 16, …, 16 * (blocks - 1)`: the four layers each in one pass
> over the groups of four blocks, after one range check, then the remaining blocks one by one.

```lean
def leaf16Blocks (p : ℕ) [Mont32Field p] (t3 t2 t1 : @& ByteArray) (blocks : Nat)
    (a : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafReversed` (definition, [line 369](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean#L369))

> A complete `2 ^ m`-word leaf in DIF order, the natural order with bit-reversed indices: from
> `2 ^ 4` words its last four layers run in place on sixteen-word blocks.

```lean
def leafReversed (p : ℕ) [Mont32Field p] (tw : @& Array ByteArray) (m : Nat)
    (a : ByteArray) : ByteArray
```

## Depends on

- [Parallel natural-order output for the packed FFT](nativeorder.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/NativeLast.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/NativeLast.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.NativeLast.json)
