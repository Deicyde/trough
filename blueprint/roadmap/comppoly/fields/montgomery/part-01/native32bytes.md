---
catalog: module
lean: Montgomery.Native32.FastField.toNat_eq_val_toField, Montgomery.Native32.FastField.toNat_ofField, Montgomery.Native32.FastField.ofField_cast_toNat, Montgomery.Native32.FastField.canonicalNat_bound, Montgomery.Native32.FastField.canonicalNat_toNat, Montgomery.Native32.FastField.canonicalNat_ofNat, Montgomery.Native32.FastField.byteCodec_width, Montgomery.Native32.FastField.toBytes_ofField, Montgomery.Native32.FastField.toBytes_eq_toBytes_toField
statement: formalized
proof: formalized
---

# Serialization of the 32-bit Montgomery carrier

`CompPoly.Fields.Montgomery.Native32Bytes`, in [CompPoly/Fields/Montgomery/Native32Bytes.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Bytes.lean), by Derek Sorensen.

> `Native32.FastField modulus` stores a Montgomery residue. Its canonical natural is the value
> after one Montgomery reduction, `FastField.toNat`, so the bytes are those of the abstract field
> element and agree with the `ZMod modulus` codec: `toBytes_ofField` and `toNat_ofField` are the
> agreement laws. Decoding converts through `ofField`.

`Montgomery.Native32.FastField.toNat_eq_val_toField` (theorem, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Bytes.lean#L32))

> The canonical natural of a fast element is the residue of its canonical field value.

```lean
theorem toNat_eq_val_toField (x : FastField modulus) : toNat x = (toField x).val
```

`Montgomery.Native32.FastField.toNat_ofField` (theorem, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Bytes.lean#L36))

> Carrier agreement: the canonical natural of `ofField n` is the residue `n.val`.

```lean
theorem toNat_ofField (n : ZMod modulus) : toNat (ofField n) = n.val
```

`Montgomery.Native32.FastField.ofField_cast_toNat` (theorem, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Bytes.lean#L39))

```lean
theorem ofField_cast_toNat (x : FastField modulus) : ofField (toNat x : ZMod modulus) = x
```

`Montgomery.Native32.FastField.canonicalNat_bound` (theorem, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Bytes.lean#L60))

```lean
theorem canonicalNat_bound : CanonicalNat.bound (FastField modulus) = modulus
```

`Montgomery.Native32.FastField.canonicalNat_toNat` (theorem, [line 62](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Bytes.lean#L62))

```lean
theorem canonicalNat_toNat (x : FastField modulus) : CanonicalNat.toNat x = toNat x
```

`Montgomery.Native32.FastField.canonicalNat_ofNat` (theorem, [line 64](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Bytes.lean#L64))

```lean
theorem canonicalNat_ofNat (n : ℕ) :
    CanonicalNat.ofNat (F := FastField modulus) n = ofField (n : ZMod modulus)
```

`Montgomery.Native32.FastField.byteCodec_width` (theorem, [line 67](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Bytes.lean#L67))

```lean
theorem byteCodec_width : ByteCodec.width (FastField modulus) = Bytes.bytesFor modulus
```

`Montgomery.Native32.FastField.toBytes_ofField` (theorem, [line 71](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Bytes.lean#L71))

> The fast carrier and `ZMod modulus` encode the same element identically.

```lean
theorem toBytes_ofField (n : ZMod modulus) :
    ByteCodec.toBytes (ofField n) = ByteCodec.toBytes n
```

`Montgomery.Native32.FastField.toBytes_eq_toBytes_toField` (theorem, [line 77](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Bytes.lean#L77))

> Encoding then converting to the spec field is encoding in the spec field.

```lean
theorem toBytes_eq_toBytes_toField (x : FastField modulus) :
    ByteCodec.toBytes x = ByteCodec.toBytes (toField x)
```

## Depends on

- [Packed arrays of fixed-width elements](../../../data/bytearray/packed.md)
- [Byte codecs from canonical naturals](../../../data/bytes/canonicalnat.md)
- [Fast 32-bit Montgomery Fields](native32field.md)

## Sources

- [CompPoly/Fields/Montgomery/Native32Bytes.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Bytes.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Montgomery.Native32Bytes.json)
