---
catalog: module
lean: ByteArray.bytesAt, ByteArray.replaceAt, ByteArray.size_replaceAt, ByteArray.replaceAt_empty, ByteArray.replaceAt_replaceAt, ByteArray.replaceAt_self, ByteArray.zeroBlock, ByteArray.fillZeros, ByteArray.zeros, ByteArray.copySlice_replicate, ByteArray.fillZeros_replicate, ByteArray.zeros_eq, CompPoly.PackedRepr, CompPoly.PackedRepr.encode, CompPoly.PackedRepr.decode, CompPoly.PackedRepr.size_encode, CompPoly.PackedRepr.encode_empty, CompPoly.PackedRepr.encode_append, CompPoly.PackedRepr.encode_extract, CompPoly.PackedRepr.copySlice_encode, CompPoly.PackedRepr.replaceAt_encode, CompPoly.PackedRepr.bytesAt_encode, CompPoly.PackedRepr.read_encode, CompPoly.PackedRepr.set_eq_splice, CompPoly.PackedRepr.write_encode, CompPoly.PackedRepr.decode_encode, CompPoly.PackedRepr.wordBytes, CompPoly.PackedRepr.ofWordBytes, CompPoly.PackedRepr.ofWordBytes_wordBytes, CompPoly.PackedRepr.wordBytes_ofWordBytes, CompPoly.PackedRepr.toUInt8_shiftRight, CompPoly.PackedRepr.setUInt32LE!_eq_replaceAt, CompPoly.PackedRepr.getUInt32LE!_eq_ofWordBytes, CompPoly.PackedRepr.setUInt32LE!_getUInt32LE!, CompPoly.PackedRepr.ofWord32, CompPoly.PackedRepr.width_uint32, CompPoly.PackedRepr.size_encode_uint32, CompPoly.PackedRepr.setUInt32LE!_eq_replaceAt_encode, CompPoly.PackedRepr.replaceAt_encode_uint32, CompPoly.PackedRepr.getUInt32LE!_encode, CompPoly.PackedRepr.setUInt32LE!_encode
statement: formalized
proof: formalized
---

# Packed arrays of fixed-width elements

`CompPoly.Data.ByteArray.Packed`, in [CompPoly/Data/ByteArray/Packed.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean), by Gregor Mitscha-Baude.

> `PackedRepr R` stores every `R` in `width` bytes. `toBytes` and `ofBytes` are the specification;
> `read` and `write` are the fast accesses at a byte offset, proved equal to it. The class stores
> the carrier as is: a Montgomery field stores its residue, unlike its canonical `ByteCodec`
> serialization.
>
> A packed array is a `ByteArray` read through `PackedRepr.decode`; `PackedRepr.encode` packs an
> `Array R`. Unlike an array of boxed values, a packed array is one scalar array: no per-element
> indirection, and the runtime marks it as shared at once when a task returns it.
>
> The byte-range lemmas (`encode_extract`, `replaceAt_encode`) describe the batch stores of fast
> kernels; `read_encode` and `write_encode` describe single elements.

`ByteArray.bytesAt` (definition, [line 34](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L34))

> Bytes `off, …, off + w - 1` of `b`; zero past the end.

```lean
def bytesAt (b : ByteArray) (off w : Nat) : Vector UInt8 w
```

`ByteArray.replaceAt` (definition, [line 38](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L38))

> `b` with the bytes from `off` replaced by `values`; bytes past the end are dropped.

```lean
def replaceAt (b : ByteArray) (off : Nat) (values : ByteArray) : ByteArray
```

`ByteArray.size_replaceAt` (theorem, [line 41](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L41))

```lean
theorem size_replaceAt (b values : ByteArray) (off : Nat) (h : off + values.size ≤ b.size) :
    (b.replaceAt off values).size = b.size
```

`ByteArray.replaceAt_empty` (theorem, [line 47](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L47))

```lean
theorem replaceAt_empty (b : ByteArray) (off : Nat) (h : off ≤ b.size) :
    b.replaceAt off ByteArray.empty = b
```

`ByteArray.replaceAt_replaceAt` (theorem, [line 63](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L63))

> Replacing two adjacent byte ranges is replacing their concatenation.

```lean
theorem replaceAt_replaceAt (b p q : ByteArray) (off : Nat)
    (h : off + p.size + q.size ≤ b.size) :
    (b.replaceAt off p).replaceAt (off + p.size) q = b.replaceAt off (p ++ q)
```

`ByteArray.replaceAt_self` (theorem, [line 79](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L79))

> Replacing a byte range with its own bytes changes nothing.

```lean
theorem replaceAt_self (b : ByteArray) (off w : Nat) (h : off + w ≤ b.size) :
    b.replaceAt off ⟨(b.bytesAt off w).toArray⟩ = b
```

`ByteArray.zeroBlock` (definition, [line 102](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L102))

> A 4 KiB zero block, the source of zero fills.

```lean
def zeroBlock : ByteArray
```

`ByteArray.fillZeros` (definition, [line 106](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L106))

> Append zero blocks to `b` until it holds `target` bytes, at most `fuel` times. The source is
> a separate object, so the destination stays exclusive and is written in place.

```lean
def fillZeros (target : Nat) : Nat → ByteArray → ByteArray
```

`ByteArray.zeros` (definition, [line 115](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L115))

> `n` zero bytes, filled in place.

```lean
def zeros (n : Nat) : ByteArray
```

`ByteArray.copySlice_replicate` (theorem, [line 118](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L118))

```lean
theorem copySlice_replicate (k m len : Nat) (hl : len ≤ k) :
    (⟨Array.replicate k 0⟩ : ByteArray).copySlice 0 ⟨Array.replicate m 0⟩ m len false =
      ⟨Array.replicate (m + len) 0⟩
```

`ByteArray.fillZeros_replicate` (theorem, [line 132](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L132))

```lean
theorem fillZeros_replicate (target : Nat) :
    ∀ (fuel m : Nat), m ≤ target → target ≤ m + 4096 * fuel →
      fillZeros target fuel ⟨Array.replicate m 0⟩ = ⟨Array.replicate target 0⟩
```

`ByteArray.zeros_eq` (theorem, [line 153](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L153))

```lean
theorem zeros_eq (n : Nat) : zeros n = ⟨Array.replicate n 0⟩
```

`CompPoly.PackedRepr` (class, [line 163](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L163))

> A fixed-width byte representation of `R`, with fast accesses at byte offsets.

```lean
class PackedRepr (R : Type u) where
  /-- Bytes per element. -/
  width : Nat
  width_pos : 0 < width
  /-- The stored bytes of an element. -/
  toBytes : R → Vector UInt8 width
  /-- The element of stored bytes; every byte string decodes. -/
  ofBytes : Vector UInt8 width → R
  ofBytes_toBytes (x : R) : ofBytes (toBytes x) = x
  /-- Read the element at byte offset `i`. -/
  read : (b : ByteArray) → (i : USize) → i.toNat + width ≤ b.size → b.size < USize.size → R
  /-- Overwrite the element at byte offset `i`. -/
  write : (b : ByteArray) → (i : USize) → R → i.toNat + width ≤ b.size → b.size < USize.size →
    ByteArray
  read_eq (b : ByteArray) (i : USize) (h : i.toNat + width ≤ b.size) (hu : b.size < USize.size) :
    read b i h hu = ofBytes (b.bytesAt i.toNat width)
  write_eq (b : ByteArray) (i : USize) (x : R) (h : i.toNat + width ≤ b.size)
    (hu : b.size < USize.size) : write b i x h hu = b.replaceAt i.toNat ⟨(toBytes x).toArray⟩
```

`CompPoly.PackedRepr.encode` (definition, [line 189](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L189))

> Pack elements into consecutive `width`-byte slots.

```lean
def encode (a : Array R) : ByteArray
```

`CompPoly.PackedRepr.decode` (definition, [line 193](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L193))

> The elements of the complete slots of a byte array.

```lean
def decode (b : ByteArray) : Array R
```

`CompPoly.PackedRepr.size_encode` (theorem, [line 206](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L206))

```lean
theorem size_encode (a : Array R) : (encode a).size = width R * a.size
```

`CompPoly.PackedRepr.encode_empty` (theorem, [line 209](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L209))

```lean
theorem encode_empty : encode (#[] : Array R) = ByteArray.empty
```

`CompPoly.PackedRepr.encode_append` (theorem, [line 212](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L212))

> Packing preserves concatenation.

```lean
theorem encode_append (a b : Array R) : encode (a ++ b) = encode a ++ encode b
```

`CompPoly.PackedRepr.encode_extract` (theorem, [line 248](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L248))

> Byte extraction on slot boundaries is element extraction.

```lean
theorem encode_extract (a : Array R) (first last : Nat) :
    (encode a).data.extract (width R * first) (width R * last) =
      (encode (a.extract first last)).data
```

`CompPoly.PackedRepr.copySlice_encode` (theorem, [line 256](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L256))

> Appending a slot range of a packed array copies its elements.

```lean
theorem copySlice_encode (a o : Array R) (i c : Nat) :
    (encode a).copySlice (width R * i) (encode o) (encode o).size (width R * c) =
      encode (o ++ a.extract i (i + c))
```

`CompPoly.PackedRepr.replaceAt_encode` (theorem, [line 268](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L268))

> Replacing packed slots is the corresponding element splice.

```lean
theorem replaceAt_encode (a v : Array R) (i : Nat) :
    (encode a).replaceAt (width R * i) (encode v) =
      encode (a.extract 0 i ++ v ++ a.extract (i + v.size) a.size)
```

`CompPoly.PackedRepr.bytesAt_encode` (theorem, [line 280](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L280))

> The bytes of a slot are its element's bytes.

```lean
theorem bytesAt_encode (a : Array R) (i : Nat) (hi : i < a.size) :
    (encode a).bytesAt (width R * i) (width R) = toBytes a[i]
```

`CompPoly.PackedRepr.read_encode` (theorem, [line 294](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L294))

> Reading slot `i` of packed elements returns element `i`.

```lean
theorem read_encode (a : Array R) (off : USize) (i : Nat) (ho : off.toNat = width R * i)
    (hi : i < a.size) (h hu) : read (encode a) off h hu = a[i]
```

`CompPoly.PackedRepr.set_eq_splice` (theorem, [line 299](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L299))

```lean
theorem set_eq_splice (a : Array R) (i : Nat) (x : R) (hi : i < a.size) :
    a.set i x hi = a.extract 0 i ++ #[x] ++ a.extract (i + 1) a.size
```

`CompPoly.PackedRepr.write_encode` (theorem, [line 314](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L314))

> Writing slot `i` of packed elements sets element `i`.

```lean
theorem write_encode (a : Array R) (off : USize) (i : Nat) (x : R)
    (ho : off.toNat = width R * i) (hi : i < a.size) (h hu) :
    write (encode a) off x h hu = encode (a.set i x hi)
```

`CompPoly.PackedRepr.decode_encode` (theorem, [line 325](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L325))

> Decoding inverts packing.

```lean
theorem decode_encode (a : Array R) : decode (encode a) = a
```

> ### Four-byte words

`CompPoly.PackedRepr.wordBytes` (definition, [line 336](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L336))

> The little-endian bytes of a word.

```lean
def wordBytes (v : UInt32) : Vector UInt8 4
```

`CompPoly.PackedRepr.ofWordBytes` (definition, [line 339](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L339))

> The word of four little-endian bytes.

```lean
def ofWordBytes (v : Vector UInt8 4) : UInt32
```

`CompPoly.PackedRepr.ofWordBytes_wordBytes` (theorem, [line 341](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L341))

```lean
theorem ofWordBytes_wordBytes (v : UInt32) : ofWordBytes (wordBytes v) = v
```

`CompPoly.PackedRepr.wordBytes_ofWordBytes` (theorem, [line 346](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L346))

```lean
theorem wordBytes_ofWordBytes (v : Vector UInt8 4) : wordBytes (ofWordBytes v) = v
```

`CompPoly.PackedRepr.toUInt8_shiftRight` (theorem, [line 351](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L351))

```lean
theorem toUInt8_shiftRight (v : UInt32) (s : UInt32) (k : Nat) (hs : s.toNat = 8 * k)
    (hk : k < 4) : (v >>> s).toUInt8 = UInt8.ofNat (v.toNat / 2 ^ (8 * k) % 256)
```

`CompPoly.PackedRepr.setUInt32LE!_eq_replaceAt` (theorem, [line 358](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L358))

> A little-endian word store replaces four bytes with the word's bytes.

```lean
theorem setUInt32LE!_eq_replaceAt (b : ByteArray) (off : Nat) (v : UInt32)
    (h : off + 4 ≤ b.size) :
    b.setUInt32LE! off v = b.replaceAt off ⟨(wordBytes v).toArray⟩
```

`CompPoly.PackedRepr.getUInt32LE!_eq_ofWordBytes` (theorem, [line 407](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L407))

> A little-endian word load reads the word of four bytes.

```lean
theorem getUInt32LE!_eq_ofWordBytes (b : ByteArray) (off : Nat) (h : off + 4 ≤ b.size) :
    b.getUInt32LE! off = ofWordBytes (b.bytesAt off 4)
```

`CompPoly.PackedRepr.setUInt32LE!_getUInt32LE!` (theorem, [line 415](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L415))

> Writing back the word just read changes nothing.

```lean
theorem setUInt32LE!_getUInt32LE! (b : ByteArray) (off : Nat) (h : off + 4 ≤ b.size) :
    b.setUInt32LE! off (b.getUInt32LE! off) = b
```

`CompPoly.PackedRepr.ofWord32` (definition, [line 422](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L422))

> A representation by one 32-bit word: `toWord` stores, `ofWord` decodes every word. The
> accesses are single word loads and stores.

```lean
def ofWord32 {R : Type u} (toWord : R → UInt32) (ofWord : UInt32 → R)
    (ofWord_toWord : ∀ x, ofWord (toWord x) = x) : PackedRepr R
```

`CompPoly.PackedRepr.width_uint32` (theorem, [line 438](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L438))

```lean
theorem width_uint32 : width UInt32 = 4
```

`CompPoly.PackedRepr.size_encode_uint32` (theorem, [line 440](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L440))

```lean
theorem size_encode_uint32 (W : Array UInt32) : (encode W).size = 4 * W.size
```

`CompPoly.PackedRepr.setUInt32LE!_eq_replaceAt_encode` (theorem, [line 444](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L444))

> A little-endian word store replaces four bytes with the packed word.

```lean
theorem setUInt32LE!_eq_replaceAt_encode (b : ByteArray) (off : Nat) (v : UInt32)
    (h : off + 4 ≤ b.size) : b.setUInt32LE! off v = b.replaceAt off (encode #[v])
```

`CompPoly.PackedRepr.replaceAt_encode_uint32` (theorem, [line 450](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L450))

> Replacing packed word slots is the corresponding word splice.

```lean
theorem replaceAt_encode_uint32 (W V : Array UInt32) (i : Nat) :
    (encode W).replaceAt (4 * i) (encode V) =
      encode (W.extract 0 i ++ V ++ W.extract (i + V.size) W.size)
```

`CompPoly.PackedRepr.getUInt32LE!_encode` (theorem, [line 456](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L456))

> A word load from packed words reads one word.

```lean
theorem getUInt32LE!_encode (W : Array UInt32) (k : Nat) :
    (encode W).getUInt32LE! (4 * k) = W.getD k 0
```

`CompPoly.PackedRepr.setUInt32LE!_encode` (theorem, [line 469](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean#L469))

> A word store into packed words sets one word.

```lean
theorem setUInt32LE!_encode (W : Array UInt32) (k : Nat) (v : UInt32) :
    (encode W).setUInt32LE! (4 * k) v = encode (W.set! k v)
```

## Depends on

- [Little-endian `UInt32` load/store on `ByteArray` (backport)](pack.md)
- [Little-endian byte encodings of naturals](../bytes/littleendian.md)

## Sources

- [CompPoly/Data/ByteArray/Packed.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Data/ByteArray/Packed.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Data.ByteArray.Packed.json)
