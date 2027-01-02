---
catalog: module
lean: Float.Model.UnpackedFloat.Canonical, Float.Model.UnpackedFloat.unpack_pack_finite, Float.Model.UnpackedFloat.canonical_unpack, Float.Model.UnpackedFloat.unpack_pack_zero, Float.Model.UnpackedFloat.unpack_pack_infinity, Float.Model.UnpackedFloat.unpack_pack_notANumber, Float.Model.UnpackedFloat.unpack_pack_overflow, Float.Model.UnpackedFloat.exponent_le_of_unpack, Float.Model.UnpackedFloat.unpack_pack_of_isFinite, Float.Model.UnpackedFloat.isFinite_of_unpack_pack
statement: formalized
proof: formalized
---

# Packing and unpacking

`Batteries.Data.Float.Lemmas.Pack`, in [Batteries/Data/Float/Lemmas/Pack.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Pack.lean), by François G. Dorais.

> `UnpackedFloat.pack` assumes that a finite float is in canonical form: its exponent is the target
> exponent of its value. Under that assumption, unpacking a packed float gives it back, unless the
> exponent is too large, in which case it gives the infinity of the same sign. Unpacking always gives
> a float in canonical form.

`Float.Model.UnpackedFloat.Canonical` (definition, [line 24](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Pack.lean#L24))

> A float in canonical form: a finite float's exponent is the target exponent of its value.

```lean
def Canonical (spec : Format) : UnpackedFloat → Prop
```

`Float.Model.UnpackedFloat.unpack_pack_finite` (theorem, [line 29](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Pack.lean#L29))

> A canonical finite float that does not overflow survives packing and unpacking.

```lean
theorem unpack_pack_finite (spec : Format) (s : Sign) (m : Nat) (e : Int) (hm : 0 < m)
    (hc : e = spec.targetExponent (totalExponent m e))
    (hno : ¬ 2 ^ spec.exponentBits ≤
      (e + spec.exponentBias + spec.mantissaBitsWithoutImplicit).toNat + 1) :
    unpack spec (pack spec (.finite s m e hm)) = .finite s m e hm
```

`Float.Model.UnpackedFloat.canonical_unpack` (theorem, [line 97](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Pack.lean#L97))

> Unpacking always gives a float in canonical form.

```lean
theorem canonical_unpack (spec : Format) (b : BitVec spec.numBits) :
    Canonical spec (unpack spec b)
```

`Float.Model.UnpackedFloat.unpack_pack_zero` (theorem, [line 136](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Pack.lean#L136))

> Zeros survive packing and unpacking.

```lean
theorem unpack_pack_zero (spec : Format) (s : Sign) :
    unpack spec (pack spec (.zero s)) = .zero s
```

`Float.Model.UnpackedFloat.unpack_pack_infinity` (theorem, [line 145](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Pack.lean#L145))

> Infinities survive packing and unpacking.

```lean
theorem unpack_pack_infinity (spec : Format) (s : Sign) :
    unpack spec (pack spec (.infinity s)) = .infinity s
```

`Float.Model.UnpackedFloat.unpack_pack_notANumber` (theorem, [line 150](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Pack.lean#L150))

> `NaN` survives packing and unpacking.

```lean
theorem unpack_pack_notANumber (spec : Format) :
    unpack spec (pack spec .notANumber) = .notANumber
```

`Float.Model.UnpackedFloat.unpack_pack_overflow` (theorem, [line 162](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Pack.lean#L162))

> A finite float whose exponent is too large packs to the infinity of its sign.

```lean
theorem unpack_pack_overflow (spec : Format) (s : Sign) (m : Nat) (e : Int) (hm : 0 < m)
    (ho : 2 ^ spec.exponentBits ≤
      (e + spec.exponentBias + spec.mantissaBitsWithoutImplicit).toNat + 1) :
    unpack spec (pack spec (.finite s m e hm)) = .infinity s
```

`Float.Model.UnpackedFloat.exponent_le_of_unpack` (theorem, [line 170](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Pack.lean#L170))

> The exponent of a finite float unpacked from a bit pattern is at most
> `2 ^ (exponentBits - 1) - mantissaBits`.

```lean
theorem exponent_le_of_unpack {spec : Format} {b : BitVec spec.numBits} {s : Sign} {m : Nat}
    {e : Int} {hm : 0 < m} (h : unpack spec b = .finite s m e hm) :
    e + spec.mantissaBits ≤ 2 ^ (spec.exponentBits - 1)
```

`Float.Model.UnpackedFloat.unpack_pack_of_isFinite` (theorem, [line 198](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Pack.lean#L198))

> A canonical float whose packing unpacks to a finite float survives packing and unpacking.

```lean
theorem unpack_pack_of_isFinite (spec : Format) (r : UnpackedFloat) (hc : Canonical spec r)
    (hf : (unpack spec (pack spec r)).isFinite) : unpack spec (pack spec r) = r
```

`Float.Model.UnpackedFloat.isFinite_of_unpack_pack` (theorem, [line 212](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Pack.lean#L212))

> Packing and unpacking keep infinities and `NaN`, so a finite result comes from a finite
> float.

```lean
theorem isFinite_of_unpack_pack (spec : Format) (r : UnpackedFloat)
    (hf : (unpack spec (pack spec r)).isFinite) : r.isFinite
```

## Depends on

Its statements use no other Batteries module's declarations.

## Proof depends on

- [Lemmas/Basic](basic.md)

## Sources

- [Batteries/Data/Float/Lemmas/Pack.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Pack.lean)
- [Declaration ledger](../../../../../../sources/batteries/Batteries.Data.Float.Lemmas.Pack.json)
