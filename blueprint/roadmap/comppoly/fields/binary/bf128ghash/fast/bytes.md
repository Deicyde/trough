---
catalog: module
lean: BF128Ghash.Fast.FastBF128Ghash.canonicalNat_bound, BF128Ghash.Fast.FastBF128Ghash.canonicalNat_toNat, BF128Ghash.Fast.FastBF128Ghash.byteCodec_width, BF128Ghash.Fast.FastBF128Ghash.toList_toBytes_toConcrete, BF128Ghash.Fast.FastBF128Ghash.toByteArray_toConcrete
statement: formalized
proof: formalized
---

# Serialization of the fast GHASH carrier

`CompPoly.Fields.Binary.BF128Ghash.Fast.Bytes`, in [CompPoly/Fields/Binary/BF128Ghash/Fast/Bytes.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Bytes.lean), by Quang Dao.

> A `FastBF128Ghash` element encodes as its polynomial-basis word, `lo` in the low 64 bits,
> in sixteen little-endian bytes. This is the encoding of `ConcreteBF128Ghash`:
> `toList_toBytes_toConcrete` and `toByteArray_toConcrete` state that the two carriers encode
> the same element identically. The stored limbs are the emitted word, so the encoding needs no
> conversion beyond reading the limbs.

`BF128Ghash.Fast.FastBF128Ghash.canonicalNat_bound` (theorem, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Bytes.lean#L32))

```lean
theorem canonicalNat_bound : CanonicalNat.bound FastBF128Ghash = 2 ^ 128
```

`BF128Ghash.Fast.FastBF128Ghash.canonicalNat_toNat` (theorem, [line 34](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Bytes.lean#L34))

```lean
theorem canonicalNat_toNat (v : FastBF128Ghash) : CanonicalNat.toNat v = v.toNat
```

`BF128Ghash.Fast.FastBF128Ghash.byteCodec_width` (theorem, [line 37](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Bytes.lean#L37))

```lean
theorem byteCodec_width : ByteCodec.width FastBF128Ghash = 16
```

`BF128Ghash.Fast.FastBF128Ghash.toList_toBytes_toConcrete` (theorem, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Bytes.lean#L46))

> The fast carrier and the specification field encode the same element identically.
>
> Stated on the byte lists, as `ConcreteBinaryTower.Fast.FastBT128.toList_toBytes_toConcrete`
> is: each codec's width is rewritten to `16` through its own width lemma, so the kernel never
> evaluates `Bytes.bytesFor`.

```lean
theorem toList_toBytes_toConcrete (v : FastBF128Ghash) :
    (ByteCodec.toBytes (toConcrete v)).toList = (ByteCodec.toBytes v).toList
```

`BF128Ghash.Fast.FastBF128Ghash.toByteArray_toConcrete` (theorem, [line 57](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Bytes.lean#L57))

> The same agreement as a `ByteArray` equality, the form a transcript sees.

```lean
theorem toByteArray_toConcrete (v : FastBF128Ghash) :
    ByteCodec.toByteArray (toConcrete v) = ByteCodec.toByteArray v
```

## Depends on

- [Serialization of the GHASH field](../bytes.md)
- [The fast GHASH carrier as a field](basic.md)

## Sources

- [CompPoly/Fields/Binary/BF128Ghash/Fast/Bytes.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Bytes.lean)
- [Declaration ledger](../../../../../../sources/comppoly/CompPoly.Fields.Binary.BF128Ghash.Fast.Bytes.json)
