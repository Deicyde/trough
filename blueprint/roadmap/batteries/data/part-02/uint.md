---
catalog: module
lean: UInt8.ext, UInt8.toUInt16_toNat, UInt8.toUInt32_toNat, UInt8.toUInt64_toNat, UInt8.le_iff_toNat_le_toNat, UInt8.lt_iff_toNat_lt_toNat, UInt8.compare_eq_toNat_compare_toNat, UInt8.toNat_max, UInt8.toNat_min, UInt16.ext, UInt16.toUInt8_toNat, UInt16.toUInt32_toNat, UInt16.toUInt64_toNat, UInt16.le_iff_toNat_le_toNat, UInt16.lt_iff_toNat_lt_toNat, UInt16.compare_eq_toNat_compare_toNat, UInt16.toNat_max, UInt16.toNat_min, UInt32.ext, UInt32.toUInt8_toNat, UInt32.toUInt16_toNat, UInt32.toUInt64_toNat, UInt32.le_iff_toNat_le_toNat, UInt32.lt_iff_toNat_lt_toNat, UInt32.compare_eq_toNat_compare_toNat, UInt32.toNat_max, UInt32.toNat_min, UInt64.ext, UInt64.toUInt8_toNat, UInt64.toUInt16_toNat, UInt64.toUInt32_toNat, UInt64.le_iff_toNat_le_toNat, UInt64.lt_iff_toNat_lt_toNat, UInt64.compare_eq_toNat_compare_toNat, UInt64.toNat_max, UInt64.toNat_min, USize.ext, USize.toUInt64_toNat, UInt32.toUSize_toNat, USize.toNat_ofNat_of_le_of_lt, USize.pred_toNat
statement: formalized
proof: formalized
---

# Lemmas about fixed-width unsigned integers

`Batteries.Data.UInt`, in [Batteries/Data/UInt.lean](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean), by François G. Dorais, Mario Carneiro.

> ## UInt8

`UInt8.ext` (theorem, [line 18](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L18))

```lean
theorem UInt8.ext : {x y : UInt8} → x.toNat = y.toNat → x = y
```

`UInt8.toUInt16_toNat` (theorem, [line 21](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L21))

```lean
theorem UInt8.toUInt16_toNat (x : UInt8) : x.toUInt16.toNat = x.toNat
```

`UInt8.toUInt32_toNat` (theorem, [line 23](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L23))

```lean
theorem UInt8.toUInt32_toNat (x : UInt8) : x.toUInt32.toNat = x.toNat
```

`UInt8.toUInt64_toNat` (theorem, [line 25](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L25))

```lean
theorem UInt8.toUInt64_toNat (x : UInt8) : x.toUInt64.toNat = x.toNat
```

`UInt8.le_iff_toNat_le_toNat` (theorem, [line 31](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L31))

```lean
theorem UInt8.le_iff_toNat_le_toNat {x y : UInt8} : x ≤ y ↔ x.toNat ≤ y.toNat
```

`UInt8.lt_iff_toNat_lt_toNat` (theorem, [line 33](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L33))

```lean
theorem UInt8.lt_iff_toNat_lt_toNat {x y : UInt8} : x < y ↔ x.toNat < y.toNat
```

`UInt8.compare_eq_toNat_compare_toNat` (theorem, [line 35](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L35))

```lean
theorem UInt8.compare_eq_toNat_compare_toNat (x y : UInt8) :
    compare x y = compare x.toNat y.toNat
```

`UInt8.toNat_max` (theorem, [line 39](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L39))

```lean
theorem UInt8.toNat_max (x y : UInt8) : (max x y).toNat = max x.toNat y.toNat
```

`UInt8.toNat_min` (theorem, [line 49](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L49))

```lean
theorem UInt8.toNat_min (x y : UInt8) : (min x y).toNat = min x.toNat y.toNat
```

> ## UInt16

`UInt16.ext` (theorem, [line 61](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L61))

```lean
theorem UInt16.ext : {x y : UInt16} → x.toNat = y.toNat → x = y
```

`UInt16.toUInt8_toNat` (theorem, [line 64](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L64))

```lean
theorem UInt16.toUInt8_toNat (x : UInt16) : x.toUInt8.toNat = x.toNat % 2 ^ 8
```

`UInt16.toUInt32_toNat` (theorem, [line 66](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L66))

```lean
theorem UInt16.toUInt32_toNat (x : UInt16) : x.toUInt32.toNat = x.toNat
```

`UInt16.toUInt64_toNat` (theorem, [line 68](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L68))

```lean
theorem UInt16.toUInt64_toNat (x : UInt16) : x.toUInt64.toNat = x.toNat
```

`UInt16.le_iff_toNat_le_toNat` (theorem, [line 74](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L74))

```lean
theorem UInt16.le_iff_toNat_le_toNat {x y : UInt16} : x ≤ y ↔ x.toNat ≤ y.toNat
```

`UInt16.lt_iff_toNat_lt_toNat` (theorem, [line 76](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L76))

```lean
theorem UInt16.lt_iff_toNat_lt_toNat {x y : UInt16} : x < y ↔ x.toNat < y.toNat
```

`UInt16.compare_eq_toNat_compare_toNat` (theorem, [line 78](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L78))

```lean
theorem UInt16.compare_eq_toNat_compare_toNat (x y : UInt16) :
    compare x y = compare x.toNat y.toNat
```

`UInt16.toNat_max` (theorem, [line 82](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L82))

```lean
theorem UInt16.toNat_max (x y : UInt16) : (max x y).toNat = max x.toNat y.toNat
```

`UInt16.toNat_min` (theorem, [line 92](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L92))

```lean
theorem UInt16.toNat_min (x y : UInt16) : (min x y).toNat = min x.toNat y.toNat
```

> ## UInt32

`UInt32.ext` (theorem, [line 104](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L104))

```lean
theorem UInt32.ext : {x y : UInt32} → x.toNat = y.toNat → x = y
```

`UInt32.toUInt8_toNat` (theorem, [line 107](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L107))

```lean
theorem UInt32.toUInt8_toNat (x : UInt32) : x.toUInt8.toNat = x.toNat % 2 ^ 8
```

`UInt32.toUInt16_toNat` (theorem, [line 109](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L109))

```lean
theorem UInt32.toUInt16_toNat (x : UInt32) : x.toUInt16.toNat = x.toNat % 2 ^ 16
```

`UInt32.toUInt64_toNat` (theorem, [line 111](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L111))

```lean
theorem UInt32.toUInt64_toNat (x : UInt32) : x.toUInt64.toNat = x.toNat
```

`UInt32.le_iff_toNat_le_toNat` (theorem, [line 117](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L117))

```lean
theorem UInt32.le_iff_toNat_le_toNat {x y : UInt32} : x ≤ y ↔ x.toNat ≤ y.toNat
```

`UInt32.lt_iff_toNat_lt_toNat` (theorem, [line 119](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L119))

```lean
theorem UInt32.lt_iff_toNat_lt_toNat {x y : UInt32} : x < y ↔ x.toNat < y.toNat
```

`UInt32.compare_eq_toNat_compare_toNat` (theorem, [line 121](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L121))

```lean
theorem UInt32.compare_eq_toNat_compare_toNat (x y : UInt32) :
    compare x y = compare x.toNat y.toNat
```

`UInt32.toNat_max` (theorem, [line 125](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L125))

```lean
theorem UInt32.toNat_max (x y : UInt32) : (max x y).toNat = max x.toNat y.toNat
```

`UInt32.toNat_min` (theorem, [line 135](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L135))

```lean
theorem UInt32.toNat_min (x y : UInt32) : (min x y).toNat = min x.toNat y.toNat
```

> ## UInt64

`UInt64.ext` (theorem, [line 147](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L147))

```lean
theorem UInt64.ext : {x y : UInt64} → x.toNat = y.toNat → x = y
```

`UInt64.toUInt8_toNat` (theorem, [line 150](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L150))

```lean
theorem UInt64.toUInt8_toNat (x : UInt64) : x.toUInt8.toNat = x.toNat % 2 ^ 8
```

`UInt64.toUInt16_toNat` (theorem, [line 152](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L152))

```lean
theorem UInt64.toUInt16_toNat (x : UInt64) : x.toUInt16.toNat = x.toNat % 2 ^ 16
```

`UInt64.toUInt32_toNat` (theorem, [line 154](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L154))

```lean
theorem UInt64.toUInt32_toNat (x : UInt64) : x.toUInt32.toNat = x.toNat % 2 ^ 32
```

`UInt64.le_iff_toNat_le_toNat` (theorem, [line 160](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L160))

```lean
theorem UInt64.le_iff_toNat_le_toNat {x y : UInt64} : x ≤ y ↔ x.toNat ≤ y.toNat
```

`UInt64.lt_iff_toNat_lt_toNat` (theorem, [line 162](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L162))

```lean
theorem UInt64.lt_iff_toNat_lt_toNat {x y : UInt64} : x < y ↔ x.toNat < y.toNat
```

`UInt64.compare_eq_toNat_compare_toNat` (theorem, [line 164](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L164))

```lean
theorem UInt64.compare_eq_toNat_compare_toNat (x y : UInt64) :
    compare x y = compare x.toNat y.toNat
```

`UInt64.toNat_max` (theorem, [line 168](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L168))

```lean
theorem UInt64.toNat_max (x y : UInt64) : (max x y).toNat = max x.toNat y.toNat
```

`UInt64.toNat_min` (theorem, [line 178](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L178))

```lean
theorem UInt64.toNat_min (x y : UInt64) : (min x y).toNat = min x.toNat y.toNat
```

> ## USize

`USize.ext` (theorem, [line 190](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L190))

```lean
theorem USize.ext : {x y : USize} → x.toNat = y.toNat → x = y
```

`USize.toUInt64_toNat` (theorem, [line 193](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L193))

```lean
theorem USize.toUInt64_toNat (x : USize) : x.toUInt64.toNat = x.toNat
```

`UInt32.toUSize_toNat` (theorem, [line 195](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L195))

```lean
theorem UInt32.toUSize_toNat (x : UInt32) : x.toUSize.toNat = x.toNat
```

`USize.toNat_ofNat_of_le_of_lt` (theorem, [line 201](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L201))

```lean
theorem USize.toNat_ofNat_of_le_of_lt (h : n < USize.size) (hn : i ≤ n) :
    (USize.ofNat i).toNat = i
```

`USize.pred_toNat` (theorem, [line 205](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean#L205))

```lean
theorem USize.pred_toNat {i : USize} (h_gt : 0 < i) :
    (i - 1).toNat = i.toNat - 1
```

## Depends on

- [Order](../../classes/order.md)

## Sources

- [Batteries/Data/UInt.lean at 5da06888](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/UInt.lean)
- [Declaration ledger](../../../../sources/batteries/Batteries.Data.UInt.json)
