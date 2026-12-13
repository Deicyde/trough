---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Native.lineFits_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.line_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.sel16, CompPoly.CPolynomial.NTTFast.Packed.Native.extract_literal16, CompPoly.CPolynomial.NTTFast.Packed.Native.write16U_pack_cursor, CompPoly.CPolynomial.NTTFast.Packed.Native.usize_add_numeral, CompPoly.CPolynomial.NTTFast.Packed.Native.transposeStep_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.transposeGo_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.sel16_bitRev, CompPoly.CPolynomial.NTTFast.Packed.Native.interleaveRange_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.foldl_blocks, CompPoly.CPolynomial.NTTFast.Packed.Native.naturalLeaves_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.naturalLeaves_encode
statement: formalized
proof: formalized
---

# Correctness of the parallel natural-order output

`CompPoly.Univariate.NTTFast.Packed.NativeOrderCorrectness`, in [CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean), by Gregor Mitscha-Baude.

> Every loop of `NativeOrder` appends sixteen words at a time. Their results are stated as
> `rows`, a concatenation of sixteen-word literals with a single indexing lemma, so the
> tile, leaf-reversal and join proofs reduce to index arithmetic.

`CompPoly.CPolynomial.NTTFast.Packed.Native.lineFits_encodeWords` (theorem, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L36))

> A line inside a packed word array that fits machine indices passes the range check.

```lean
theorem lineFits_encodeWords (v : Array UInt32) (q : USize) (h : q.toNat + 16 ≤ v.size)
    (hs : (encode v).size < USize.size) : LineFits (encode v) q
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.line_encodeWords` (theorem, [line 49](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L49))

> One aligned line of a packed word array.

```lean
theorem line_encodeWords (v : Array UInt32) (q : USize) (hl) :
    line (encode v) q hl = ⟨v.getD (q.toNat + 0) 0, v.getD (q.toNat + 1) 0, v.getD (q.toNat + 2) 0,
      v.getD (q.toNat + 3) 0, v.getD (q.toNat + 4) 0, v.getD (q.toNat + 5) 0,
      v.getD (q.toNat + 6) 0, v.getD (q.toNat + 7) 0, v.getD (q.toNat + 8) 0,
      v.getD (q.toNat + 9) 0, v.getD (q.toNat + 10) 0, v.getD (q.toNat + 11) 0,
      v.getD (q.toNat + 12) 0, v.getD (q.toNat + 13) 0, v.getD (q.toNat + 14) 0,
      v.getD (q.toNat + 15) 0⟩
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.sel16` (definition, [line 68](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L68))

> The `c`-th of sixteen word arrays.

```lean
def sel16 (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : Array UInt32) (c : Nat) :
    Array UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.extract_literal16` (theorem, [line 73](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L73))

> A sixteen-element literal is its own leading segment.

```lean
theorem extract_literal16 (x0 x1 x2 x3 x4 x5 x6 x7 x8 x9 x10 x11 x12 x13 x14 x15 : UInt32) :
    (#[x0, x1, x2, x3, x4, x5, x6, x7, x8, x9, x10, x11, x12, x13, x14, x15] : Array UInt32).extract
      0 16 = #[x0, x1, x2, x3, x4, x5, x6, x7, x8, x9, x10, x11, x12, x13, x14, x15]
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.write16U_pack_cursor` (theorem, [line 79](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L79))

> A sixteen-word store at the end of a written prefix extends the prefix.

```lean
theorem write16U_pack_cursor (o Z : Array UInt32) (p : USize) (hp : p.toNat = o.size)
    (hZ : 16 ≤ Z.size) (hs : (encode (o ++ Z)).size < USize.size)
    (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : UInt32) :
    write16U (encode (o ++ Z)) p v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 =
      encode (o ++ #[v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15] ++
        Z.extract 16 Z.size)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.usize_add_numeral` (theorem, [line 100](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L100))

> Adding a small numeral to a machine index that cannot wrap.

```lean
theorem usize_add_numeral (q : USize) (k : Nat) (hk : k < 4294967296)
    (h : q.toNat + k < USize.size) : (q + OfNat.ofNat k).toNat = q.toNat + k
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.transposeStep_encodeWords` (theorem, [line 107](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L107))

> One transposed tile stores rows `q, …, q + 15` of the sixteen-stream interleave at output
> word `p`, the end of the written prefix.

```lean
theorem transposeStep_encodeWords (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 o Z :
    Array UInt32) (q p : USize)
    (h : ∀ c < 16, q.toNat + 16 ≤
      (sel16 v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 c).size)
    (hs : ∀ c < 16,
      (encode (sel16 v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 c)).size < USize.size)
    (hp : p.toNat = o.size) (hZ : 256 ≤ Z.size) (ho : (encode (o ++ Z)).size < USize.size) :
    transposeStep (encode v0) (encode v1) (encode v2) (encode v3) (encode v4) (encode v5) (encode
        v6)
      (encode v7) (encode v8) (encode v9) (encode v10) (encode v11) (encode v12) (encode v13)
          (encode v14)
      (encode v15) q (encode (o ++ Z)) p =
      encode (o ++ rows (fun u c ↦
        (sel16 v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 c).getD (q.toNat + u) 0)
        16 ++ Z.extract 256 Z.size)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.transposeGo_encodeWords` (theorem, [line 166](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L166))

> Repeated transposed tiles append consecutive interleave rows to a written prefix.

```lean
theorem transposeGo_encodeWords (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : Array
    UInt32)
    (count : Nat) (q p : USize) (o : Array UInt32)
    (h : ∀ c < 16, q.toNat + 16 * count ≤
      (sel16 v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 c).size)
    (hs : ∀ c < 16,
      (encode (sel16 v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 c)).size < USize.size)
    (hp : p.toNat = o.size) (ho : 4 * (o.size + 256 * count) < USize.size) :
    transposeGo (encode v0) (encode v1) (encode v2) (encode v3) (encode v4) (encode v5) (encode
        v6) (encode v7)
      (encode v8) (encode v9) (encode v10) (encode v11) (encode v12) (encode v13) (encode v14)
          (encode v15)
      count q p (encode o) =
      encode (o ++ rows (fun u c ↦
        (sel16 v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 c).getD (q.toNat + u) 0)
        (16 * count))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.sel16_bitRev` (theorem, [line 212](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L212))

> The interleave streams are the reversed leaves in four-bit reversed order.

```lean
theorem sel16_bitRev (V : Nat → Array UInt32) (c : Nat) (hc : c < 16) :
    sel16 (V 0) (V 8) (V 4) (V 12) (V 2) (V 10) (V 6) (V 14) (V 1) (V 9) (V 5) (V 13) (V 3)
      (V 11) (V 7) (V 15) c = V (NTT.Transform.bitRevNat 4 c)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.interleaveRange_encodeWords` (theorem, [line 218](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L218))

> One interleave block: rows `q` up to `q + 16 * count` of the sixteen reversed leaves.

```lean
theorem interleaveRange_encodeWords (V : Nat → Array UInt32) (M q count : Nat)
    (hV : ∀ l < 16, (V l).size = M) (hq : q + 16 * count ≤ M) (hs : 64 * M < USize.size) :
    interleaveRange ((Array.range 16).map fun l ↦ encode (V l)) q count =
      encode (rows (fun u c ↦ (V (NTT.Transform.bitRevNat 4 c)).getD (q + u) 0) (16 * count))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.foldl_blocks` (theorem, [line 245](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L245))

> Joining the interleave blocks in task order concatenates their rows.

```lean
theorem foldl_blocks (g : Nat → Nat → UInt32) (B : Nat → ByteArray) (count k : Nat)
    (o : Array UInt32)
    (hB : ∀ t < k, B t = encode (rows (fun u c ↦ g (16 * count * t + u) c) (16 * count))) :
    (Array.range k).foldl (fun acc t ↦ acc ++ B t) (encode o) =
      encode (o ++ rows g (16 * count * k))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.naturalLeaves_encodeWords` (theorem, [line 263](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L263))

> Interleaving sixteen reversed leaves: output word `16 * q + c` is word `q` of leaf
> `bitrev₄ c`.

```lean
theorem naturalLeaves_encodeWords (V : Nat → Array UInt32) (logN : Nat) (h12 : 12 ≤ logN)
    (hV : ∀ l < 16, (V l).size = 2 ^ (logN - 4)) (hs : 4 * 2 ^ logN < USize.size) :
    naturalLeaves ((Array.range 16).map fun l ↦ encode (V l)) logN =
      encode (Array.ofFn (n := 2 ^ logN) fun i ↦
        (V (NTT.Transform.bitRevNat 4 (i % 16))).getD (i / 16) 0)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.naturalLeaves_encode` (theorem, [line 300](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean#L300))

> Interleaving the natural-order reads of sixteen blocks reads the whole array in natural
> order.

```lean
theorem naturalLeaves_encode (S : Array (FastField p)) (logN : Nat)
    (factor : FastField p) (sc : Bool) (h12 : 12 ≤ logN) (h32 : logN ≤ 32)
    (hS : S.size = 2 ^ logN) (hs : 4 * 2 ^ logN < USize.size) :
    naturalLeaves ((Array.range 16).map fun l ↦ encode (decodedFields (logN - 4)
      (S.extract (l * 2 ^ (logN - 4)) ((l + 1) * 2 ^ (logN - 4))) factor sc)) logN =
      encode (decodedFields logN S factor sc)
```

## Depends on

- [Natural-order reads of a bit-reversed transform](../part-01/decoder.md)
- [Parallel natural-order output for the packed FFT](nativeorder.md)
- [Sixteen-word rows](rows.md)

## Proof depends on

- [Bit-reversal identities for interleaving reversed blocks](../part-01/bitreversal.md)
- [The bit-reversed DFT](../part-01/difspec.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/NativeOrderCorrectness.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.NativeOrderCorrectness.json)
