---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Native.ugetUInt32LE_eq, CompPoly.CPolynomial.NTTFast.Packed.Native.usetUInt32LE_eq, CompPoly.CPolynomial.NTTFast.Packed.Native.readUOffset_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.readAt_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.read_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.batch, CompPoly.CPolynomial.NTTFast.Packed.Native.extract_push_getElem, CompPoly.CPolynomial.NTTFast.Packed.Native.putWord_eq, CompPoly.CPolynomial.NTTFast.Packed.Native.putWords_eq, CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords_eq, CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords_fits, CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords_replace_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.zeroBuffer, CompPoly.CPolynomial.NTTFast.Packed.Native.zeroBuffer_eq_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.zeroWords_eq, CompPoly.CPolynomial.NTTFast.Packed.Native.extendZeros_encodeWords
statement: formalized
proof: formalized
---

# Word-storage refinement lemmas for the native FFT

`CompPoly.Univariate.NTTFast.Packed.StorageLemmas`, in [CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.Native.ugetUInt32LE_eq` (theorem, [line 17](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L17))

```lean
theorem ugetUInt32LE_eq (a : ByteArray) (i : USize) (h) :
    a.ugetUInt32LE i h = a.getUInt32LE! i.toNat
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.usetUInt32LE_eq` (theorem, [line 20](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L20))

```lean
theorem usetUInt32LE_eq (a : ByteArray) (i : USize) (v : UInt32) (h) :
    a.usetUInt32LE i v h = a.setUInt32LE! i.toNat v
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.readUOffset_encodeWords` (theorem, [line 24](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L24))

> A bounded offset read preserves the represented word array.

```lean
theorem readUOffset_encodeWords (words : Array UInt32) (i o : USize) (h) :
    readUOffset (encode words) i o h = words.getD (i.toNat + o.toNat) 0
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.readAt_encodeWords` (theorem, [line 30](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L30))

> Checked offset reads agree with the corresponding word-array lookup.

```lean
theorem readAt_encodeWords (words : Array UInt32) (i o : USize)
    (_h : 4 * (i.toNat + o.toNat) + 3 < (encode words).size ∧
      (encode words).size < USize.size) :
    readAt (encode words) i o = words.getD (i.toNat + o.toNat) 0
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.read_encodeWords` (theorem, [line 37](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L37))

> Ordinary checked reads preserve valid packed word coordinates.

```lean
theorem read_encodeWords (words : Array UInt32) (index : Nat)
    (_hs : (encode words).size < USize.size) (_hi : index < words.size) :
    read (encode words) index = words.getD index 0
```

> ### Batch stores

`CompPoly.CPolynomial.NTTFast.Packed.Native.batch` (abbreviation, [line 45](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L45))

> The words of a batch.

```lean
abbrev batch (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : UInt32) : Array UInt32
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.extract_push_getElem` (theorem, [line 48](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L48))

```lean
theorem extract_push_getElem (V : Array UInt32) (k : Nat) (hk : k < V.size) :
    V.extract 0 k ++ #[V[k]] = V.extract 0 (k + 1)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.putWord_eq` (theorem, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L60))

> One word of a batch store, as a step of a growing byte-range replacement.

```lean
theorem putWord_eq {n : Nat} (s : {x : ByteArray // x.size = n}) (off : USize) (c k : Nat)
    (d : USize) (hd : d.toNat = 4 * k)
    (V : Array UInt32) (hk : k < V.size) (h) (b : ByteArray) (hb : b.size = n)
    (hs : s.1 = ByteArray.replaceAt b off.toNat (encode (V.extract 0 (min k c)))) :
    (putWord s off c k d hd V[k] h).1 =
      ByteArray.replaceAt b off.toNat (encode (V.extract 0 (min (k + 1) c)))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.putWords_eq` (theorem, [line 85](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L85))

> A batch store replaces the batch's byte range.

```lean
theorem putWords_eq (b : ByteArray) (off : USize) (c : Nat) (hc : c ≤ 16)
    (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : UInt32) (h) :
    putWords ⟨b, rfl⟩ off c v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 h =
      ByteArray.replaceAt b off.toNat (encode
        ((batch v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15).extract 0 c))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords_eq` (theorem, [line 131](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L131))

> The batch store is a byte-range replacement by the batch's first `count` words.

```lean
theorem storeWords_eq (b : ByteArray) (offset : USize) (count : UInt8)
    (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : UInt32) :
    storeWords b offset count v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 =
      if count.toNat > 16 then b else
      if offset ≤ offset + (4 * count.toNat).toUSize ∧
          offset + (4 * count.toNat).toUSize ≤ b.usize then
        ByteArray.replaceAt b offset.toNat (encode
          ((batch v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15).extract 0 count.toNat))
      else b
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords_fits` (theorem, [line 149](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L149))

> In a packed buffer that fits machine indices, a batch's range check is its slot bound.

```lean
theorem storeWords_fits (words : Array UInt32) (offset : USize) (count : UInt8) (index : Nat)
    (hc : count.toNat ≤ 16) (ho : offset.toNat = 4 * index)
    (hs : (encode words).size < USize.size) :
    (offset ≤ offset + (4 * count.toNat).toUSize ∧
      offset + (4 * count.toNat).toUSize ≤ (encode words).usize) ↔
      index + count.toNat ≤ words.size
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.storeWords_replace_encodeWords` (theorem, [line 178](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L178))

> The overwrite primitive changes precisely the specified word slots.

```lean
theorem storeWords_replace_encodeWords (words : Array UInt32) (offset : USize)
    (count : UInt8) (index : Nat) (hc : count.toNat ≤ 16)
    (ho : offset.toNat = 4 * index) (hi : index + count.toNat ≤ words.size)
    (hs : (encode words).size < USize.size)
    (v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : UInt32) :
    storeWords (encode words) offset count
      v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 =
    encode (words.extract 0 index ++
      #[v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15].extract
        0 count.toNat ++ words.extract (index + count.toNat) words.size)
```

> ### Zero buffers

`CompPoly.CPolynomial.NTTFast.Packed.Native.zeroBuffer` (abbreviation, [line 200](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L200))

> `m` zero bytes.

```lean
abbrev zeroBuffer (m : Nat) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.zeroBuffer_eq_encodeWords` (theorem, [line 202](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L202))

```lean
theorem zeroBuffer_eq_encodeWords (n : Nat) :
    zeroBuffer (4 * n) = encode (Array.replicate n (0 : UInt32))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.zeroWords_eq` (theorem, [line 215](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L215))

> `n` zero words are the packing of `n` zeros.

```lean
theorem zeroWords_eq (n : Nat) :
    zeroWords n = encode (Array.replicate n (0 : UInt32))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.extendZeros_encodeWords` (theorem, [line 220](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean#L220))

> Extending a packed buffer by one zero block appends 256 zero words.

```lean
theorem extendZeros_encodeWords (o : Array UInt32) :
    ByteArray.zeroBlock.copySlice 0 (encode o) (encode o).size 1024 false =
      encode (o ++ Array.replicate 256 0)
```

## Depends on

- [Packed native-storage FFT kernels over 32-bit Montgomery fields](native.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/StorageLemmas.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.StorageLemmas.json)
