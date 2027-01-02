---
catalog: module
lean: Float.Model.UnpackedFloat.isFinite_neg, Float.Model.UnpackedFloat.isFinite_abs, Float.Model.UnpackedFloat.isFinite_roundWithAccuracy, Float.Model.UnpackedFloat.isFinite_normalize, Float.Model.UnpackedFloat.isFinite_add, Float.Model.UnpackedFloat.isFinite_mul, Float.canonical_toModel_unpack, Float.toModel_unpack_pack, Float.toModel_unpack_ofBits, Float.toModel_unpack_abs, Float.isFinite_neg, Float.isFinite_abs, Float.isFinite_zero, Float.isFinite_iff, Float.toNat_exponentField, Float.exponentField_eq_allOnes_iff, Float.exponentField_eq_zero_iff, Float.isFinite_iff_exponentField_ne, Float32.canonical_toModel_unpack, Float32.toModel_unpack_pack, Float32.toModel_unpack_ofBits, Float32.toModel_unpack_abs, Float32.isFinite_neg, Float32.isFinite_abs, Float32.isFinite_zero, Float32.isFinite_iff, Float32.toNat_exponentField, Float32.exponentField_eq_allOnes_iff, Float32.exponentField_eq_zero_iff, Float32.isFinite_iff_exponentField_ne
statement: formalized
proof: formalized
---

# Finite floats

`Batteries.Data.Float.Lemmas.Finite`, in [Batteries/Data/Float/Lemmas/Finite.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean), by François G. Dorais.

> Which operations of `Float.Model` give finite results, and how finiteness of `Float` and
> `Float32` reads off their models and bits.

`Float.Model.UnpackedFloat.isFinite_neg` (theorem, [line 23](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L23))

> Negation keeps finiteness.

```lean
theorem isFinite_neg (a : UnpackedFloat) : a.neg.isFinite = a.isFinite
```

`Float.Model.UnpackedFloat.isFinite_abs` (theorem, [line 27](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L27))

> The absolute value keeps finiteness.

```lean
theorem isFinite_abs (a : UnpackedFloat) : a.abs.isFinite = a.isFinite
```

`Float.Model.UnpackedFloat.isFinite_roundWithAccuracy` (theorem, [line 31](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L31))

> Rounding gives a finite float before packing (packing may still overflow).

```lean
theorem isFinite_roundWithAccuracy (spec : Format) (s : Sign) (m : Nat) (e : Int)
    (acc : Accuracy) : (roundWithAccuracy spec s m e acc).isFinite
```

`Float.Model.UnpackedFloat.isFinite_normalize` (theorem, [line 37](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L37))

> Normalizing gives a finite float before packing (packing may still overflow).

```lean
theorem isFinite_normalize (spec : Format) (m e : Int) (z : Sign) :
    (normalize spec m e z).isFinite
```

`Float.Model.UnpackedFloat.isFinite_add` (theorem, [line 43](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L43))

> The sum of finite floats is finite before packing (packing may still overflow).

```lean
theorem isFinite_add {spec : Format} {a b : UnpackedFloat} (ha : a.isFinite) (hb : b.isFinite) :
    (add spec a b).isFinite
```

`Float.Model.UnpackedFloat.isFinite_mul` (theorem, [line 52](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L52))

> The product of finite floats is finite before packing (packing may still overflow).

```lean
theorem isFinite_mul {spec : Format} {a b : UnpackedFloat} (ha : a.isFinite) (hb : b.isFinite) :
    (mul spec a b).isFinite
```

`Float.canonical_toModel_unpack` (theorem, [line 63](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L63))

> The unpacked model of a float is in canonical form.

```lean
theorem canonical_toModel_unpack (x : Float) : Canonical .binary64 x.toModel.unpack
```

`Float.toModel_unpack_pack` (theorem, [line 67](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L67))

> Unpacking a packed model is `UnpackedFloat.unpack` of `UnpackedFloat.pack`.

```lean
theorem toModel_unpack_pack (f : UnpackedFloat) :
    (Float.Model.pack f).unpack =
      UnpackedFloat.unpack .binary64 (UnpackedFloat.pack .binary64 f)
```

`Float.toModel_unpack_ofBits` (theorem, [line 73](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L73))

> The unpacked model of `ofBits a` is the unpacked bit pattern.

```lean
theorem toModel_unpack_ofBits (a : UInt64) :
    (ofBits a).toModel.unpack = UnpackedFloat.unpack .binary64 a.toBitVec
```

`Float.toModel_unpack_abs` (theorem, [line 79](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L79))

> The unpacked model of `x.abs` is the absolute value of the unpacked model of `x`.

```lean
theorem toModel_unpack_abs (x : Float) : x.abs.toModel.unpack = x.toModel.unpack.abs
```

`Float.isFinite_neg` (theorem, [line 91](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L91))

> Negation keeps finiteness.

```lean
theorem isFinite_neg (x : Float) : (-x).isFinite = x.isFinite
```

`Float.isFinite_abs` (theorem, [line 96](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L96))

> The absolute value keeps finiteness.

```lean
theorem isFinite_abs (x : Float) : x.abs.isFinite = x.isFinite
```

`Float.isFinite_zero` (theorem, [line 101](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L101))

> `0` is finite.

```lean
theorem isFinite_zero : (0 : Float).isFinite = true
```

`Float.isFinite_iff` (theorem, [line 104](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L104))

> A float is finite exactly when it is neither `NaN` nor infinite.

```lean
theorem isFinite_iff (x : Float) : x.isFinite = true ↔ x.isNaN = false ∧ x.isInf = false
```

`Float.toNat_exponentField` (theorem, [line 111](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L111))

> The biased exponent field of a bit pattern.

```lean
theorem toNat_exponentField (b : UInt64) :
    ((b >>> 52) &&& 0x7FF).toNat = (unpackExponent (spec := .binary64) b.toBitVec).toNat
```

`Float.exponentField_eq_allOnes_iff` (theorem, [line 117](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L117))

> The exponent field is all ones exactly when the unpacked exponent bits are.

```lean
theorem exponentField_eq_allOnes_iff (x : Float) :
    ((x.toBits >>> 52) &&& 0x7FF) = 0x7FF ↔
      unpackExponent (spec := .binary64) x.toModel.toBits.toBitVec = -1#_
```

`Float.exponentField_eq_zero_iff` (theorem, [line 123](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L123))

> The exponent field is `0` exactly when the unpacked exponent bits are.

```lean
theorem exponentField_eq_zero_iff (x : Float) :
    ((x.toBits >>> 52) &&& 0x7FF) = 0 ↔
      unpackExponent (spec := .binary64) x.toModel.toBits.toBitVec = 0#_
```

`Float.isFinite_iff_exponentField_ne` (theorem, [line 129](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L129))

> A float is finite exactly when its exponent field is not all ones.

```lean
theorem isFinite_iff_exponentField_ne (x : Float) :
    x.isFinite ↔ ((x.toBits >>> 52) &&& 0x7FF) ≠ 0x7FF
```

`Float32.canonical_toModel_unpack` (theorem, [line 149](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L149))

> The unpacked model of a float is in canonical form.

```lean
theorem canonical_toModel_unpack (x : Float32) : Canonical .binary32 x.toModel.unpack
```

`Float32.toModel_unpack_pack` (theorem, [line 153](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L153))

> Unpacking a packed model is `UnpackedFloat.unpack` of `UnpackedFloat.pack`.

```lean
theorem toModel_unpack_pack (f : UnpackedFloat) :
    (Float32.Model.pack f).unpack =
      UnpackedFloat.unpack .binary32 (UnpackedFloat.pack .binary32 f)
```

`Float32.toModel_unpack_ofBits` (theorem, [line 159](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L159))

> The unpacked model of `ofBits a` is the unpacked bit pattern.

```lean
theorem toModel_unpack_ofBits (a : UInt32) :
    (ofBits a).toModel.unpack = UnpackedFloat.unpack .binary32 a.toBitVec
```

`Float32.toModel_unpack_abs` (theorem, [line 165](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L165))

> The unpacked model of `x.abs` is the absolute value of the unpacked model of `x`.

```lean
theorem toModel_unpack_abs (x : Float32) : x.abs.toModel.unpack = x.toModel.unpack.abs
```

`Float32.isFinite_neg` (theorem, [line 177](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L177))

> Negation keeps finiteness.

```lean
theorem isFinite_neg (x : Float32) : (-x).isFinite = x.isFinite
```

`Float32.isFinite_abs` (theorem, [line 182](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L182))

> The absolute value keeps finiteness.

```lean
theorem isFinite_abs (x : Float32) : x.abs.isFinite = x.isFinite
```

`Float32.isFinite_zero` (theorem, [line 187](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L187))

> `0` is finite.

```lean
theorem isFinite_zero : (0 : Float32).isFinite = true
```

`Float32.isFinite_iff` (theorem, [line 190](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L190))

> A float is finite exactly when it is neither `NaN` nor infinite.

```lean
theorem isFinite_iff (x : Float32) : x.isFinite = true ↔ x.isNaN = false ∧ x.isInf = false
```

`Float32.toNat_exponentField` (theorem, [line 197](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L197))

> The biased exponent field of a bit pattern.

```lean
theorem toNat_exponentField (b : UInt32) :
    ((b >>> 23) &&& 0xFF).toNat = (unpackExponent (spec := .binary32) b.toBitVec).toNat
```

`Float32.exponentField_eq_allOnes_iff` (theorem, [line 203](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L203))

> The exponent field is all ones exactly when the unpacked exponent bits are.

```lean
theorem exponentField_eq_allOnes_iff (x : Float32) :
    ((x.toBits >>> 23) &&& 0xFF) = 0xFF ↔
      unpackExponent (spec := .binary32) x.toModel.toBits.toBitVec = -1#_
```

`Float32.exponentField_eq_zero_iff` (theorem, [line 209](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L209))

> The exponent field is `0` exactly when the unpacked exponent bits are.

```lean
theorem exponentField_eq_zero_iff (x : Float32) :
    ((x.toBits >>> 23) &&& 0xFF) = 0 ↔
      unpackExponent (spec := .binary32) x.toModel.toBits.toBitVec = 0#_
```

`Float32.isFinite_iff_exponentField_ne` (theorem, [line 215](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean#L215))

> A float is finite exactly when its exponent field is not all ones.

```lean
theorem isFinite_iff_exponentField_ne (x : Float32) :
    x.isFinite ↔ ((x.toBits >>> 23) &&& 0xFF) ≠ 0xFF
```

## Depends on

- [Packing and unpacking](pack.md)

## Proof depends on

- [Order lemmas for `Float` and `Float32`](order.md)

## Sources

- [Batteries/Data/Float/Lemmas/Finite.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Finite.lean)
- [Declaration ledger](../../../../../../sources/batteries/Batteries.Data.Float.Lemmas.Finite.json)
