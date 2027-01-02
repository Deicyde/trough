---
catalog: module
lean: Float.Model.UnpackedFloat.ExtendedMantissa.shiftRight_zero, Float.Model.UnpackedFloat.ExtendedMantissa.shiftRight_succ, Float.Model.UnpackedFloat.ExtendedMantissa.mantissa_shiftRight, Float.Model.UnpackedFloat.ExtendedMantissa.roundBit_shiftRight_succ, Float.Model.UnpackedFloat.ExtendedMantissa.stickyBit_shiftRight_succ_exact, Float.Model.UnpackedFloat.ExtendedMantissa.roundedMantissa_shiftRight_exact, Float.Model.UnpackedFloat.ExtendedMantissa.div_le_roundedMantissa_shiftRight_exact, Float.Model.UnpackedFloat.ExtendedMantissa.shiftRight_succ', Float.Model.UnpackedFloat.ExtendedMantissa.shiftRight_add_two, Float.Model.UnpackedFloat.Accuracy.offset, Float.Model.UnpackedFloat.Accuracy.offset_lt, Float.Model.UnpackedFloat.ExtendedMantissa.ofMantissaAndAccuracy_eq_shiftRight_two, Float.Model.UnpackedFloat.ExtendedMantissa.roundedMantissa_shiftRight_eq, Float.Model.Format.two_le_mantissaBits, Float.Model.Format.minExponent_le_targetExponent, Float.Model.UnpackedFloat.roundWithAccuracy_exact, Float.Model.UnpackedFloat.totalExponent_shiftLeft, Float.Model.UnpackedFloat.round_eq, Float.Model.UnpackedFloat.log2_four_mul_add, Float.Model.UnpackedFloat.targetExponent_four_mul_add, Float.Model.UnpackedFloat.roundWithAccuracy_eq_exact
statement: formalized
proof: formalized
---

# Rounding in `Float.Model`

`Batteries.Data.Float.Lemmas.Round`, in [Batteries/Data/Float/Lemmas/Round.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean), by François G. Dorais.

> ## Shifting extended mantissas
>
> Core's `Float.Model` rounds by shifting an `ExtendedMantissa` right one bit at a time, keeping a
> round bit and a sticky bit. Starting from an exact mantissa `M`, after `k` shifts the mantissa is
> `M / 2 ^ k`, the round bit is bit `k - 1` of `M`, and the sticky bit says whether a lower bit is
> set. The rounded mantissa `R` is then within half a unit of `M / 2 ^ k`:
> `R * 2 ^ k ≤ M + 2 ^ k / 2` and `M ≤ R * 2 ^ k + 2 ^ k / 2`.
>
> ## Rounding an exact mantissa
>
> `roundWithAccuracy spec s M e .exact` rounds `M * 2 ^ e` to the format `spec`. With `t` the target
> exponent of `M * 2 ^ e` and `R` the mantissa rounded at `t`, the result has the value `R * 2 ^ t`
> and is in canonical form, provided `e ≤ t` (the rounding only drops bits). `round` first shifts the
> mantissa left so that `e ≤ t` always holds.

`Float.Model.UnpackedFloat.ExtendedMantissa.shiftRight_zero` (theorem, [line 32](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L32))

> Shifting by zero bits does nothing.

```lean
theorem shiftRight_zero (em : ExtendedMantissa) : em >>> 0 = em
```

`Float.Model.UnpackedFloat.ExtendedMantissa.shiftRight_succ` (theorem, [line 35](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L35))

> Shifting by `n + 1` bits shifts by `n` bits, then by one more.

```lean
theorem shiftRight_succ (em : ExtendedMantissa) (n : Nat) :
    em >>> (n + 1) = shiftRightOne (em >>> n)
```

`Float.Model.UnpackedFloat.ExtendedMantissa.mantissa_shiftRight` (theorem, [line 39](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L39))

> After `n` shifts the mantissa is the old one divided by `2 ^ n`.

```lean
theorem mantissa_shiftRight (em : ExtendedMantissa) (n : Nat) :
    (em >>> n).mantissa = em.mantissa / 2 ^ n
```

`Float.Model.UnpackedFloat.ExtendedMantissa.roundBit_shiftRight_succ` (theorem, [line 48](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L48))

> After `n + 1` shifts the round bit is bit `n` of the old mantissa.

```lean
theorem roundBit_shiftRight_succ (em : ExtendedMantissa) (n : Nat) :
    (em >>> (n + 1)).roundBit = (em.mantissa / 2 ^ n % 2 != 0)
```

`Float.Model.UnpackedFloat.ExtendedMantissa.stickyBit_shiftRight_succ_exact` (theorem, [line 54](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L54))

> Starting from an exact mantissa `M`, after `n + 1` shifts the sticky bit says whether
> `M % 2 ^ n ≠ 0`.

```lean
theorem stickyBit_shiftRight_succ_exact (M n : Nat) :
    (ofMantissaAndAccuracy M .exact >>> (n + 1)).stickyBit = (M % 2 ^ n != 0)
```

`Float.Model.UnpackedFloat.ExtendedMantissa.roundedMantissa_shiftRight_exact` (theorem, [line 68](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L68))

> Starting from an exact mantissa `M`, after `k` shifts the rounded mantissa `R` is within half
> a unit of `M / 2 ^ k`.

```lean
theorem roundedMantissa_shiftRight_exact (M k : Nat) :
    ((ofMantissaAndAccuracy M .exact) >>> k).roundedMantissa * 2 ^ k ≤ M + 2 ^ k / 2 ∧
    M ≤ ((ofMantissaAndAccuracy M .exact) >>> k).roundedMantissa * 2 ^ k + 2 ^ k / 2
```

`Float.Model.UnpackedFloat.ExtendedMantissa.div_le_roundedMantissa_shiftRight_exact` (theorem, [line 101](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L101))

> Rounding after `k` shifts gives `M / 2 ^ k` or one more.

```lean
theorem div_le_roundedMantissa_shiftRight_exact (M k : Nat) :
    M / 2 ^ k ≤ ((ofMantissaAndAccuracy M .exact) >>> k).roundedMantissa ∧
    ((ofMantissaAndAccuracy M .exact) >>> k).roundedMantissa ≤ M / 2 ^ k + 1
```

`Float.Model.UnpackedFloat.ExtendedMantissa.shiftRight_succ'` (theorem, [line 122](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L122))

> Shifting by `n + 1` bits shifts by one bit, then by `n` more.

```lean
theorem shiftRight_succ' (em : ExtendedMantissa) (n : Nat) :
    em >>> (n + 1) = shiftRightOne em >>> n
```

`Float.Model.UnpackedFloat.ExtendedMantissa.shiftRight_add_two` (theorem, [line 129](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L129))

> Shifting by `n + 2` bits shifts by two bits, then by `n` more.

```lean
theorem shiftRight_add_two (em : ExtendedMantissa) (n : Nat) :
    em >>> (n + 2) = (em >>> 2) >>> n
```

`Float.Model.UnpackedFloat.Accuracy.offset` (definition, [line 136](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L136))

> The offset that encodes an accuracy in two extra exact bits: an approximation `M` with
> accuracy `acc` has the same residual bits as the exact mantissa `4 * M + acc.offset` shifted right
> by two.

```lean
def _root_.Float.Model.UnpackedFloat.Accuracy.offset : Accuracy → Nat
```

`Float.Model.UnpackedFloat.Accuracy.offset_lt` (theorem, [line 143](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L143))

> The offset is less than `4`.

```lean
theorem _root_.Float.Model.UnpackedFloat.Accuracy.offset_lt (acc : Accuracy) : acc.offset < 4
```

`Float.Model.UnpackedFloat.ExtendedMantissa.ofMantissaAndAccuracy_eq_shiftRight_two` (theorem, [line 148](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L148))

> An inexact accuracy is two more exact bits: `M` with accuracy `acc` is the exact mantissa
> `4 * M + acc.offset` shifted right by two.

```lean
theorem ofMantissaAndAccuracy_eq_shiftRight_two (M : Nat) (acc : Accuracy) :
    ofMantissaAndAccuracy M acc = ofMantissaAndAccuracy (4 * M + acc.offset) .exact >>> 2
```

`Float.Model.UnpackedFloat.ExtendedMantissa.roundedMantissa_shiftRight_eq` (theorem, [line 156](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L156))

> After `k` shifts of `M` with accuracy `acc`, the rounded mantissa is that of the exact
> mantissa `4 * M + acc.offset` after `k + 2` shifts.

```lean
theorem roundedMantissa_shiftRight_eq (M : Nat) (acc : Accuracy) (k : Nat) :
    (ofMantissaAndAccuracy M acc >>> k).roundedMantissa =
      (ofMantissaAndAccuracy (4 * M + acc.offset) .exact >>> (k + 2)).roundedMantissa
```

`Float.Model.Format.two_le_mantissaBits` (theorem, [line 166](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L166))

> A format has at least two mantissa bits, counting the implicit one.

```lean
theorem Format.two_le_mantissaBits (spec : Format) : 2 ≤ spec.mantissaBits
```

`Float.Model.Format.minExponent_le_targetExponent` (theorem, [line 170](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L170))

> The target exponent is never below the minimum exponent.

```lean
theorem Format.minExponent_le_targetExponent (spec : Format) (T : Int) :
    spec.minExponent ≤ spec.targetExponent T
```

`Float.Model.UnpackedFloat.roundWithAccuracy_exact` (theorem, [line 179](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L179))

> Rounding `M * 2 ^ e` with `e ≤ t`, where `t` is the target exponent: with `R` the mantissa
> rounded after `k = t - e` shifts, the result is the zero of sign `s` when `R = 0`, and otherwise a
> canonical finite float of sign `s` whose value `F * 2 ^ E` is `R * 2 ^ t`.

```lean
theorem roundWithAccuracy_exact (spec : Format) (s : Sign) (M : Nat) (e : Int) (hM : 0 < M)
    (t : Int) (ht : spec.targetExponent (totalExponent M e) = t) (he : e ≤ t)
    (k : Nat) (hk : (t - e).toNat = k)
    (R : Nat) (hR : (ofMantissaAndAccuracy M .exact >>> k).roundedMantissa = R) :
    match roundWithAccuracy spec s M e .exact with
    | .zero s' => s' = s ∧ R = 0
    | .finite s' F E _ => s' = s ∧ t ≤ E ∧ F * 2 ^ (E - t).toNat = R ∧
        E = spec.targetExponent (totalExponent F E)
    | _ => False
```

`Float.Model.UnpackedFloat.totalExponent_shiftLeft` (theorem, [line 248](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L248))

> The left shift in `round` keeps the total exponent, so the target exponent is unchanged.

```lean
theorem totalExponent_shiftLeft (M d : Nat) (e : Int) (hM : 0 < M) :
    totalExponent (M <<< d) (e - d) = totalExponent M e
```

`Float.Model.UnpackedFloat.round_eq` (theorem, [line 265](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L265))

> `round` is `roundWithAccuracy` after a left shift that brings the exponent down to the target
> exponent, when it is above it.

```lean
theorem round_eq (spec : Format) (s : Sign) (M : Nat) (e : Int) :
    round spec s M e = roundWithAccuracy spec s (M <<< (e - spec.targetExponent
      (totalExponent M e)).toNat) (e - (e - spec.targetExponent (totalExponent M e)).toNat)
      .exact
```

`Float.Model.UnpackedFloat.log2_four_mul_add` (theorem, [line 271](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L271))

> `4 * M + c` with `c < 4` has two more bits than a positive `M`.

```lean
theorem log2_four_mul_add (M c : Nat) (hM : 0 < M) (hc : c < 4) :
    (4 * M + c).log2 = M.log2 + 2
```

`Float.Model.UnpackedFloat.targetExponent_four_mul_add` (theorem, [line 284](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L284))

> Two extra exact bits leave the target exponent unchanged, as long as rounding only drops
> bits.

```lean
theorem targetExponent_four_mul_add (spec : Format) (M c : Nat) (e : Int) (hc : c < 4)
    (hN : 0 < 4 * M + c) (he : e ≤ spec.targetExponent (totalExponent M e)) :
    spec.targetExponent (totalExponent (4 * M + c) (e - 2)) =
      spec.targetExponent (totalExponent M e)
```

`Float.Model.UnpackedFloat.roundWithAccuracy_eq_exact` (theorem, [line 301](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean#L301))

> Rounding `M` with accuracy `acc` is rounding the exact mantissa `4 * M + acc.offset` two bits
> further down, as long as rounding only drops bits.

```lean
theorem roundWithAccuracy_eq_exact (spec : Format) (s : Sign) (M : Nat) (e : Int) (acc : Accuracy)
    (hN : 0 < 4 * M + acc.offset) (he : e ≤ spec.targetExponent (totalExponent M e)) :
    roundWithAccuracy spec s M e acc =
      roundWithAccuracy spec s (4 * M + acc.offset) (e - 2) .exact
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Data/Float/Lemmas/Round.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/Lemmas/Round.lean)
- [Declaration ledger](../../../../../../sources/batteries/Batteries.Data.Float.Lemmas.Round.json)
