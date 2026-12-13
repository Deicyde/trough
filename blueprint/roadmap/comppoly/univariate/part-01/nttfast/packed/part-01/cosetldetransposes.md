---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Native.Fills, CompPoly.CPolynomial.NTTFast.Packed.Native.Fill, CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.id, CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.comp, CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.mono, CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.congr, CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.congr_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.foldl, CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.eq_ofFn, CompPoly.CPolynomial.NTTFast.Packed.Native.fills_splice, CompPoly.CPolynomial.NTTFast.Packed.Native.write16U_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords8_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.write_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.fill_write, CompPoly.CPolynomial.NTTFast.Packed.Native.fill_write16U, CompPoly.CPolynomial.NTTFast.Packed.Native.fill_storeWords8, CompPoly.CPolynomial.NTTFast.Packed.Native.usize_add_mul_numeral, CompPoly.CPolynomial.NTTFast.Packed.Native.tileStrided_eq_foldl, CompPoly.CPolynomial.NTTFast.Packed.Native.fill_tileStrided, CompPoly.CPolynomial.NTTFast.Packed.Native.divMod_add, CompPoly.CPolynomial.NTTFast.Packed.Native.transposeRows_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.line8Fits_readAt, CompPoly.CPolynomial.NTTFast.Packed.Native.tile8_eq_foldl, CompPoly.CPolynomial.NTTFast.Packed.Native.fill_tile8, CompPoly.CPolynomial.NTTFast.Packed.Native.fill_rowsTiles, CompPoly.CPolynomial.NTTFast.Packed.Native.getD_map_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.rowsOfColumns_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.copySlice_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.gatherColumn_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.gatherColumn_transposeRows
statement: formalized
proof: formalized
---

# Correctness of the coset LDE transposes

`CompPoly.Univariate.NTTFast.Packed.CosetLdeTransposes`, in [CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean), by Gregor Mitscha-Baude.

> The transposes write every output word once or more, and every write stores the word's final
> value. `Fill T S N g` says that `g` overwrites words of an `N`-word buffer only with their
> targets `T`, among them every word in `S`. Fills compose along folds with the union of their
> sets, so a transpose whose kernels and edge loops together cover every word computes the buffer
> of targets, whatever the order and overlap of its writes.

> ### Fills

`CompPoly.CPolynomial.NTTFast.Packed.Native.Fills` (definition, [line 35](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L35))

> `o'` is `o` with words overwritten by their targets `T`, among them every word in `S`.

```lean
def Fills (T : Nat → UInt32) (S : Nat → Prop) (o o' : Array UInt32) : Prop
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.Fill` (definition, [line 40](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L40))

> `g` maps every packed `N`-word buffer to one that fills `S` with targets `T`.

```lean
def Fill (T : Nat → UInt32) (S : Nat → Prop) (N : Nat) (g : ByteArray → ByteArray) : Prop
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.id` (theorem, [line 44](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L44))

> The identity fills nothing.

```lean
theorem Fill.id (T : Nat → UInt32) (N : Nat) : Fill T (fun _ ↦ False) N id
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.comp` (theorem, [line 48](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L48))

> One fill after another fills both sets.

```lean
theorem Fill.comp {T : Nat → UInt32} {S S' : Nat → Prop} {N : Nat} {g g' : ByteArray → ByteArray}
    (h : Fill T S N g) (h' : Fill T S' N g') : Fill T (fun k ↦ S k ∨ S' k) N (g' ∘ g)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.mono` (theorem, [line 59](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L59))

> A fill fills every subset of its set.

```lean
theorem Fill.mono {T : Nat → UInt32} {S S' : Nat → Prop} {N : Nat} {g : ByteArray → ByteArray}
    (h : Fill T S N g) (hS : ∀ k, S' k → S k) : Fill T S' N g
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.congr` (theorem, [line 66](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L66))

> Fills transfer along pointwise equal functions.

```lean
theorem Fill.congr {T : Nat → UInt32} {S : Nat → Prop} {N : Nat} {g g' : ByteArray → ByteArray}
    (h : Fill T S N g) (he : ∀ b, g b = g' b) : Fill T S N g'
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.congr_encode` (theorem, [line 73](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L73))

> Fills transfer along functions equal on packed `N`-word buffers.

```lean
theorem Fill.congr_encode {T : Nat → UInt32} {S : Nat → Prop} {N : Nat}
    {g g' : ByteArray → ByteArray} (h : Fill T S N g)
    (he : ∀ o : Array UInt32, o.size = N → g (encode o) = g' (encode o)) : Fill T S N g'
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.foldl` (theorem, [line 81](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L81))

> A fold of fills fills the union of their sets.

```lean
theorem Fill.foldl {ι : Type*} (T : Nat → UInt32) (S : ι → Nat → Prop) (N : Nat) (L : List ι)
    (f : ByteArray → ι → ByteArray) (hf : ∀ x ∈ L, Fill T (S x) N (f · x)) :
    Fill T (fun k ↦ ∃ x ∈ L, S x k) N (fun b ↦ L.foldl f b)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.Fill.eq_ofFn` (theorem, [line 95](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L95))

> A fill that covers every word computes the buffer of targets.

```lean
theorem Fill.eq_ofFn {T : Nat → UInt32} {S : Nat → Prop} {N : Nat} {g : ByteArray → ByteArray}
    (h : Fill T S N g) (hS : ∀ k < N, S k) (o : Array UInt32) (ho : o.size = N) :
    g (encode o) = encode (Array.ofFn (n := N) fun k ↦ T k.val)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.fills_splice` (theorem, [line 109](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L109))

> A splice of target values fills its range.

```lean
theorem fills_splice (T : Nat → UInt32) (o V : Array UInt32) (i : Nat)
    (hi : i + V.size ≤ o.size) (hV : ∀ t < V.size, V.getD t 0 = T (i + t)) :
    Fills T (fun k ↦ i ≤ k ∧ k < i + V.size) o (splice o i V)
```

> ### Word stores

`CompPoly.CPolynomial.NTTFast.Packed.Native.write16U_encodeWords` (theorem, [line 126](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L126))

> A sixteen-word store splices the words in.

```lean
theorem write16U_encodeWords (o : Array UInt32) (i : USize) (hs : 4 * o.size < USize.size)
    (hi : i.toNat + 16 ≤ o.size)
    (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : UInt32) :
    write16U (encode o) i v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 =
      encode (splice o i.toNat
        #[v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15])
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords8_encodeWords` (theorem, [line 142](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L142))

> An eight-word store splices the words in.

```lean
theorem storeWords8_encodeWords (o : Array UInt32) (off : USize) (i : Nat)
    (ho : off.toNat = 4 * i) (hs : 4 * o.size < USize.size) (hi : i + 8 ≤ o.size)
    (v0 v1 v2 v3 v4 v5 v6 v7 : UInt32) :
    storeWords (encode o) off 8 v0 v1 v2 v3 v4 v5 v6 v7 0 0 0 0 0 0 0 0 =
      encode (splice o i #[v0, v1, v2, v3, v4, v5, v6, v7])
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.write_encodeWords` (theorem, [line 152](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L152))

> A single-word store sets the word.

```lean
theorem write_encodeWords (o : Array UInt32) (i : Nat) (v : UInt32)
    (hs : 4 * o.size < USize.size) (hi : i < o.size) :
    write (encode o) i v = encode (splice o i #[v])
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.fill_write` (theorem, [line 168](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L168))

> A single-word store of the target fills the word.

```lean
theorem fill_write (T : Nat → UInt32) (N i : Nat) (v : UInt32) (hs : 4 * N < USize.size)
    (hi : i < N) (hv : v = T i) : Fill T (· = i) N (fun b ↦ write b i v)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.fill_write16U` (theorem, [line 179](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L179))

> A sixteen-word store of targets fills its range.

```lean
theorem fill_write16U (T : Nat → UInt32) (N : Nat) (i : USize) (g : Nat → UInt32)
    (hs : 4 * N < USize.size) (hi : i.toNat + 16 ≤ N) (hg : ∀ t < 16, g t = T (i.toNat + t)) :
    Fill T (fun k ↦ i.toNat ≤ k ∧ k < i.toNat + 16) N (fun b ↦ write16U b i (g 0) (g 1) (g 2)
      (g 3) (g 4) (g 5) (g 6) (g 7) (g 8) (g 9) (g 10) (g 11) (g 12) (g 13) (g 14) (g 15))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.fill_storeWords8` (theorem, [line 189](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L189))

> An eight-word store of targets fills its range.

```lean
theorem fill_storeWords8 (T : Nat → UInt32) (N : Nat) (off : USize) (i : Nat) (g : Nat → UInt32)
    (ho : off.toNat = 4 * i) (hs : 4 * N < USize.size) (hi : i + 8 ≤ N)
    (hg : ∀ t < 8, g t = T (i + t)) :
    Fill T (fun k ↦ i ≤ k ∧ k < i + 8) N (fun b ↦ storeWords b off 8 (g 0) (g 1) (g 2) (g 3)
      (g 4) (g 5) (g 6) (g 7) 0 0 0 0 0 0 0 0)
```

> ### Tile kernels

`CompPoly.CPolynomial.NTTFast.Packed.Native.usize_add_mul_numeral` (theorem, [line 205](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L205))

> A machine offset `p + u * ps` that cannot wrap.

```lean
theorem usize_add_mul_numeral (p ps : USize) (u : Nat) (hu : u < 4294967296)
    (h : p.toNat + u * ps.toNat < USize.size) :
    (p + OfNat.ofNat u * ps).toNat = p.toNat + u * ps.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.tileStrided_eq_foldl` (theorem, [line 213](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L213))

> The strided tile kernel stores its sixteen transposed lines one after another.

```lean
theorem tileStrided_eq_foldl (src : Array UInt32) (q qs : USize) (out : ByteArray) (p ps : USize)
    (hl : ∀ t < 16, (q + OfNat.ofNat t * qs).toNat + 16 ≤ src.size)
    (hs : 4 * src.size < USize.size) :
    tileStrided (encode src) q qs out p ps = (List.range 16).foldl (fun b u ↦
      let g (t : Nat) : UInt32 := src.getD ((q + OfNat.ofNat t * qs).toNat + u) 0
      write16U b (p + OfNat.ofNat u * ps) (g 0) (g 1) (g 2) (g 3) (g 4) (g 5) (g 6) (g 7) (g 8)
        (g 9) (g 10) (g 11) (g 12) (g 13) (g 14) (g 15)) out
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.fill_tileStrided` (theorem, [line 231](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L231))

> The strided tile kernel fills the transposed tile with its targets.

```lean
theorem fill_tileStrided (T : Nat → UInt32) (N : Nat) (src : Array UInt32) (q qs p ps : USize)
    (hs : 4 * src.size < USize.size) (hN : 4 * N < USize.size)
    (hq : q.toNat + 15 * qs.toNat + 16 ≤ src.size) (hp : p.toNat + 15 * ps.toNat + 16 ≤ N)
    (hT : ∀ u < 16, ∀ t < 16,
      src.getD (q.toNat + t * qs.toNat + u) 0 = T (p.toNat + u * ps.toNat + t)) :
    Fill T (fun k ↦ ∃ u < 16, ∃ t < 16, k = p.toNat + u * ps.toNat + t) N
      (fun b ↦ tileStrided (encode src) q qs b p ps)
```

> ### Input transpose

`CompPoly.CPolynomial.NTTFast.Packed.Native.divMod_add` (theorem, [line 269](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L269))

> Quotient and remainder of `a * n + b`, `b < n`.

```lean
theorem divMod_add (a b n : Nat) (hb : b < n) : (a * n + b) / n = a ∧ (a * n + b) % n = b
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.transposeRows_encodeWords` (theorem, [line 276](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L276))

> Rows `r0, …, r0 + rows - 1` of columns `c0, …, c0 + n - 1` of a row-major matrix of width
> `w`, transposed: word `j * rows + r` is entry `(r0 + r, c0 + j)`.

```lean
theorem transposeRows_encodeWords (M : Array UInt32) (w c0 n r0 rows : Nat) (hn : c0 + n ≤ w)
    (hM : (r0 + rows) * w ≤ M.size) (hs : 4 * M.size < USize.size) :
    transposeRows (encode M) w c0 n r0 rows = encode (Array.ofFn (n := n * rows) fun k ↦
      M.getD ((r0 + k.val % rows) * w + c0 + k.val / rows) 0)
```

> ### Output transpose

`CompPoly.CPolynomial.NTTFast.Packed.Native.line8Fits_readAt` (theorem, [line 353](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L353))

> A checked line of eight words reads as the bounds-proved load.

```lean
theorem line8Fits_readAt {b : ByteArray} {q : USize} (h : Line8Fits b q) (k : Nat) (hk : k < 8)
    (hp) : b.ugetUInt32LE ((q + OfNat.ofNat k) * 4) hp = readAt b q (OfNat.ofNat k)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.tile8_eq_foldl` (theorem, [line 360](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L360))

> The eight-source tile kernel stores its eight transposed lines one after another.

```lean
theorem tile8_eq_foldl (s : Nat → ByteArray) (q : USize) (out : ByteArray) (p ps : USize)
    (hs : ∀ t < 8, Line8Fits (s t) q) (ho : Tile8Fits out p ps) (hn : out.size < USize.size) :
    tile8 (s 0) (s 1) (s 2) (s 3) (s 4) (s 5) (s 6) (s 7) q out p ps =
      (List.range 8).foldl (fun b u ↦
        let g (t : Nat) : UInt32 := readAt (s t) q (OfNat.ofNat u)
        storeWords b ((p + OfNat.ofNat u * ps) * 4) 8 (g 0) (g 1) (g 2) (g 3) (g 4) (g 5) (g 6)
          (g 7) 0 0 0 0 0 0 0 0) out
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.fill_tile8` (theorem, [line 380](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L380))

> The eight-source tile kernel fills the transposed tile with its targets.

```lean
theorem fill_tile8 (T : Nat → UInt32) (N : Nat) (s : Nat → ByteArray) (V : Nat → Array UInt32)
    (q p ps : USize) (hsV : ∀ t < 8, s t = encode (V t))
    (hV : ∀ t < 8, q.toNat + 8 ≤ (V t).size ∧ 4 * (V t).size < USize.size)
    (hN : 4 * N < USize.size) (hp : p.toNat + 7 * ps.toNat + 8 ≤ N)
    (hT : ∀ u < 8, ∀ t < 8, (V t).getD (q.toNat + u) 0 = T (p.toNat + u * ps.toNat + t)) :
    Fill T (fun k ↦ ∃ u < 8, ∃ t < 8, k = p.toNat + u * ps.toNat + t) N
      (fun b ↦ tile8 (s 0) (s 1) (s 2) (s 3) (s 4) (s 5) (s 6) (s 7) q b p ps)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.fill_rowsTiles` (theorem, [line 432](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L432))

> `count` tiles fill `count` consecutive tiles of eight output rows.

```lean
theorem fill_rowsTiles (T : Nat → UInt32) (N : Nat) (s : Nat → ByteArray)
    (V : Nat → Array UInt32) (w : USize) (hsV : ∀ t < 8, s t = encode (V t))
    (hN : 4 * N < USize.size) (count : Nat) (q p : USize)
    (hV : ∀ t < 8, q.toNat + 8 * count ≤ (V t).size ∧ 4 * (V t).size < USize.size)
    (hp : ∀ c < count, p.toNat + 8 * c * w.toNat + 7 * w.toNat + 8 ≤ N)
    (hT : ∀ c < count, ∀ u < 8, ∀ t < 8,
      (V t).getD (q.toNat + 8 * c + u) 0 = T (p.toNat + 8 * c * w.toNat + u * w.toNat + t)) :
    Fill T (fun k ↦ ∃ c < count, ∃ u < 8, ∃ t < 8, k = p.toNat + 8 * c * w.toNat + u * w.toNat + t)
      N (fun b ↦ rowsTiles (s 0) (s 1) (s 2) (s 3) (s 4) (s 5) (s 6) (s 7) w count q p b)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.getD_map_encodeWords` (theorem, [line 480](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L480))

> Packed word arrays keep the empty default.

```lean
theorem getD_map_encodeWords (C : Array (Array UInt32)) (j : Nat) :
    (C.map encode).getD j ByteArray.empty = encode (C.getD j #[])
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.rowsOfColumns_encodeWords` (theorem, [line 488](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L488))

> Rows `r0, …, r0 + rows - 1` of the matrix with columns `C`: word `r * C.size + j` is word
> `r0 + r` of column `j`. A block size dividing the rows, `rows < 512 ∨ 512 ∣ rows`, lets the tiles
> and edges cover every word.

```lean
theorem rowsOfColumns_encodeWords (C : Array (Array UInt32)) (r0 rows : Nat)
    (hC : ∀ j < C.size, r0 + rows ≤ (C.getD j #[]).size ∧ 4 * (C.getD j #[]).size < USize.size)
    (hN : 4 * (rows * C.size) < USize.size) (hrows : rows < 512 ∨ 512 ∣ rows) :
    rowsOfColumns (C.map encode) r0 rows = encode (Array.ofFn (n := rows * C.size) fun k ↦
      (C.getD (k.val % C.size) #[]).getD (r0 + k.val / C.size) 0)
```

> ### Input columns

`CompPoly.CPolynomial.NTTFast.Packed.Native.copySlice_encodeWords` (theorem, [line 595](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L595))

> Appending one range of words of a packed array.

```lean
theorem copySlice_encodeWords (a o : Array UInt32) (i c : Nat) :
    (encode a).copySlice (4 * i) (encode o) (encode o).size (4 * c) =
      encode (o ++ a.extract i (i + c))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.gatherColumn_encodeWords` (theorem, [line 601](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L601))

> Gathering word range `j` of every piece concatenates the ranges.

```lean
theorem gatherColumn_encodeWords (P : Nat → Array UInt32) (R rows j : Nat)
    (hP : ∀ k < R, j * rows + rows ≤ (P k).size) :
    gatherColumn ((Array.range R).map fun k ↦ encode (P k)) rows j =
      encode (Array.ofFn (n := R * rows) fun i ↦
        (P (i.val / rows)).getD (j * rows + i.val % rows) 0)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.gatherColumn_transposeRows` (theorem, [line 641](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean#L641))

> The columns of a matrix from its transposed row ranges of columns `c0, …, c0 + n - 1`: entry
> `i` of column `j` is entry `(i, c0 + j)` of the matrix.

```lean
theorem gatherColumn_transposeRows (M : Array UInt32) (w c0 n R rows j : Nat) (hn : c0 + n ≤ w)
    (hj : j < n) (hM : R * rows * w ≤ M.size) (hs : 4 * M.size < USize.size) :
    gatherColumn ((Array.range R).map fun k ↦ transposeRows (encode M) w c0 n (k * rows) rows)
      rows j = encode (Array.ofFn (n := R * rows) fun i ↦ M.getD (i.val * w + c0 + j) 0)
```

## Depends on

- [Batched coset low-degree extension over packed words](cosetlde.md)

## Proof depends on

- [Correctness of the parallel natural-order output](../part-02/nativeordercorrectness.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/CosetLdeTransposes.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.CosetLdeTransposes.json)
