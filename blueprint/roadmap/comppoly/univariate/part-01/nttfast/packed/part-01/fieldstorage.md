---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.encode_eq_map_val, CompPoly.CPolynomial.NTTFast.Packed.size_encode_fields, CompPoly.CPolynomial.NTTFast.Packed.getD_map_val, CompPoly.CPolynomial.NTTFast.Packed.map_val_extract, CompPoly.CPolynomial.NTTFast.Packed.Native.readUOffset_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.read_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.write16U_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.write_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.write_prefix, CompPoly.CPolynomial.NTTFast.Packed.Native.generateGo_encodeWords, CompPoly.CPolynomial.NTTFast.Packed.Native.generate_eq, CompPoly.CPolynomial.NTTFast.Packed.Native.encodeFields_eq
statement: formalized
proof: formalized
---

# Packed Montgomery field arrays

`CompPoly.Univariate.NTTFast.Packed.FieldStorage`, in [CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.encode_eq_map_val` (theorem, [line 25](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean#L25))

> Packed field coordinates are their packed Montgomery words.

```lean
theorem encode_eq_map_val (a : Array (FastField p)) :
    encode a = encode (a.map Subtype.val)
```

`CompPoly.CPolynomial.NTTFast.Packed.size_encode_fields` (theorem, [line 31](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean#L31))

```lean
theorem size_encode_fields (a : Array (FastField p)) :
    (encode a).size = 4 * a.size
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_map_val` (theorem, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean#L36))

> Reading a mapped coordinate preserves the field array's zero default.

```lean
theorem getD_map_val (a : Array (FastField p)) (i : Nat) :
    (a.map Subtype.val).getD i 0 = (a.getD i 0).val
```

`CompPoly.CPolynomial.NTTFast.Packed.map_val_extract` (theorem, [line 48](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean#L48))

> Mapping coordinates commutes with extracting field-array segments.

```lean
theorem map_val_extract (a : Array (FastField p)) (first last : Nat) :
    (a.extract first last).map Subtype.val = (a.map Subtype.val).extract first last
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.readUOffset_encode` (theorem, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean#L54))

> The compiled bounded word read returns the exact field coordinate.

```lean
theorem Native.readUOffset_encode (a : Array (FastField p)) (i o : USize) (h) :
    Native.readUOffset (encode a) i o h = (a.getD (i.toNat + o.toNat) 0).val
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.read_encode` (theorem, [line 62](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean#L62))

> A checked ordinary read agrees with the represented field coordinate.

```lean
theorem Native.read_encode (a : Array (FastField p)) (i : Nat)
    (hs : (encode a).size < USize.size) (hi : i < a.size) :
    Native.read (encode a) i = (a.getD i 0).val
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.write16U_encode` (theorem, [line 70](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean#L70))

> A field-coordinate batch store realizes the corresponding array splice.

```lean
theorem Native.write16U_encode (a : Array (FastField p)) (i : USize)
    (hs : (encode a).size < USize.size) (hi : i.toNat + 16 ≤ a.size)
    (x0 x1 x2 x3 x4 x5 x6 x7 x8 x9 x10 x11 x12 x13 x14 x15 : FastField p) :
    Native.write16U (encode a) i x0.val x1.val x2.val x3.val x4.val x5.val x6.val x7.val
      x8.val x9.val x10.val x11.val x12.val x13.val x14.val x15.val =
      encode (splice a i.toNat #[x0, x1, x2, x3, x4, x5, x6, x7, x8, x9, x10, x11, x12, x13,
        x14, x15])
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.write_encode` (theorem, [line 107](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean#L107))

> A bounded single-coordinate write implements the corresponding field-array update.

```lean
theorem Native.write_encode (a : Array (FastField p)) (i : Nat)
    (hs : (encode a).size < USize.size) (hi : i < a.size)
    (x : FastField p) :
    Native.write (encode a) i x.val = encode (a.setIfInBounds i x)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.write_prefix` (theorem, [line 130](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean#L130))

> A word store on a written prefix followed by zeros extends the prefix.

```lean
theorem Native.write_prefix (P : Array UInt32) (n : Nat) (x : UInt32)
    (hs : 4 * (P.size + n + 1) < USize.size) :
    Native.write (encode (P ++ Array.replicate (n + 1) 0)) P.size x =
      encode (P.push x ++ Array.replicate n 0)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.generateGo_encodeWords` (theorem, [line 164](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean#L164))

> Generating the remaining words of a buffer whose prefix is already written.

```lean
theorem Native.generateGo_encodeWords (f : Nat → UInt32) (n : Nat) : ∀ (i : Nat),
    4 * (i + n) < USize.size →
    Native.generateGo f n i
        (encode (Array.ofFn (fun k : Fin i ↦ f k.val) ++ Array.replicate n 0)) =
      encode (Array.ofFn (fun k : Fin (i + n) ↦ f k.val))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.generate_eq` (theorem, [line 182](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean#L182))

> The packed generator is the encoding of its indexed array.

```lean
theorem Native.generate_eq (n : Nat) (f : Nat → UInt32) :
    Native.generate n f = encode (Array.ofFn (fun i : Fin n ↦ f i.val))
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.encodeFields_eq` (theorem, [line 193](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean#L193))

> The executable encoder realizes the packed field-array representation.

```lean
theorem Native.encodeFields_eq (a : Array (FastField p)) :
    Native.encodeFields a = encode a
```

## Depends on

- [Serialization of the 32-bit Montgomery carrier](../../../../../fields/montgomery/part-01/native32bytes.md)
- [Packed native-storage FFT kernels over 32-bit Montgomery fields](../part-02/native.md)

## Proof depends on

- [Word-storage refinement lemmas for the native FFT](../part-02/storagelemmas.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/FieldStorage.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.FieldStorage.json)
