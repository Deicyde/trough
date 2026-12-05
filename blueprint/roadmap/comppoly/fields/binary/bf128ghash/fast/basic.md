---
catalog: module
lean: BF128Ghash.Fast.FastBF128Ghash.toBitVec, BF128Ghash.Fast.FastBF128Ghash.ofBitVec, BF128Ghash.Fast.FastBF128Ghash.toNat_toBitVec, BF128Ghash.Fast.FastBF128Ghash.ofBitVec_toBitVec, BF128Ghash.Fast.FastBF128Ghash.toBitVec_ofBitVec, BF128Ghash.Fast.FastBF128Ghash.toConcrete, BF128Ghash.Fast.FastBF128Ghash.ofConcrete, BF128Ghash.Fast.FastBF128Ghash.toNat_toConcrete, BF128Ghash.Fast.FastBF128Ghash.toConcrete_ofConcrete, BF128Ghash.Fast.FastBF128Ghash.ofConcrete_toConcrete, BF128Ghash.Fast.FastBF128Ghash.toConcrete_injective, BF128Ghash.Fast.FastBF128Ghash.toConcrete_eq_iff, BF128Ghash.Fast.FastBF128Ghash.zero_def, BF128Ghash.Fast.FastBF128Ghash.one_def, BF128Ghash.Fast.FastBF128Ghash.add_def, BF128Ghash.Fast.FastBF128Ghash.neg_def, BF128Ghash.Fast.FastBF128Ghash.sub_def, BF128Ghash.Fast.FastBF128Ghash.mul_def, BF128Ghash.Fast.FastBF128Ghash.inv_def, BF128Ghash.Fast.FastBF128Ghash.toConcrete_zero, BF128Ghash.Fast.FastBF128Ghash.toConcrete_one, BF128Ghash.Fast.FastBF128Ghash.toConcrete_add, BF128Ghash.Fast.FastBF128Ghash.toConcrete_neg, BF128Ghash.Fast.FastBF128Ghash.toConcrete_sub, BF128Ghash.Fast.FastBF128Ghash.toConcrete_mul, BF128Ghash.Fast.FastBF128Ghash.toConcrete_square, BF128Ghash.Fast.FastBF128Ghash.toConcrete_powTwoPow, BF128Ghash.Fast.FastBF128Ghash.toConcrete_inv, BF128Ghash.Fast.FastBF128Ghash.toConcrete_npowGo, BF128Ghash.Fast.FastBF128Ghash.toConcrete_npow, BF128Ghash.Fast.FastBF128Ghash.toConcrete_ite_zero, BF128Ghash.Fast.FastBF128Ghash.toConcrete_nsmul, BF128Ghash.Fast.FastBF128Ghash.toConcrete_zsmul, BF128Ghash.Fast.FastBF128Ghash.toConcrete_natCast, BF128Ghash.Fast.FastBF128Ghash.toConcrete_intCast, BF128Ghash.Fast.FastBF128Ghash.pow_def, BF128Ghash.Fast.FastBF128Ghash.toConcrete_pow, BF128Ghash.Fast.FastBF128Ghash.instCommRing, BF128Ghash.Fast.FastBF128Ghash.instField, BF128Ghash.Fast.FastBF128Ghash.zpow_def, BF128Ghash.Fast.FastBF128Ghash.ringEquiv, BF128Ghash.Fast.FastBF128Ghash.ringEquiv_apply, BF128Ghash.Fast.FastBF128Ghash.ringEquiv_symm_apply
statement: formalized
proof: formalized
---

# The fast GHASH carrier as a field

`CompPoly.Fields.Binary.BF128Ghash.Fast.Basic`, in [CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean), by Quang Dao.

> This module relates `FastBF128Ghash` to the specification `ConcreteBF128Ghash` and
> transports the field structure. `toConcrete` is `BF128Ghash.ofFast`, which reads the two
> limbs as one 128-bit word. Each operation commutes with it (`toConcrete_mul`,
> `toConcrete_inv`, and so on), the `Field` instance is pulled back along it, and `ringEquiv`
> is the ring isomorphism. The multiplication and inversion lemmas restate
> `BF128Ghash.ofFast_mul` and `BF128Ghash.ofFast_inv` from
> `CompPoly.Fields.Binary.BF128Ghash.Arithmetic`.
>
> Natural and integer powers use the binary exponentiation `FastBF128Ghash.npow`, and
> inversion uses the Itoh–Tsujii chain of the specification.

> ### Words

`BF128Ghash.Fast.FastBF128Ghash.toBitVec` (definition, [line 43](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L43))

> The two limbs read as one 128-bit word, `lo` first.

```lean
def toBitVec (v : FastBF128Ghash) : BitVec 128
```

`BF128Ghash.Fast.FastBF128Ghash.ofBitVec` (definition, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L46))

> Split a 128-bit word into two limbs.

```lean
def ofBitVec (b : BitVec 128) : FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.toNat_toBitVec` (theorem, [line 48](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L48))

```lean
theorem toNat_toBitVec (v : FastBF128Ghash) : v.toBitVec.toNat = v.toNat
```

`BF128Ghash.Fast.FastBF128Ghash.ofBitVec_toBitVec` (theorem, [line 51](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L51))

```lean
theorem ofBitVec_toBitVec (v : FastBF128Ghash) : ofBitVec (toBitVec v) = v
```

`BF128Ghash.Fast.FastBF128Ghash.toBitVec_ofBitVec` (theorem, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L54))

```lean
theorem toBitVec_ofBitVec (b : BitVec 128) : toBitVec (ofBitVec b) = b
```

> ### The bridge to the specification

`BF128Ghash.Fast.FastBF128Ghash.toConcrete` (definition, [line 61](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L61))

> The specification element with the same polynomial-basis word: `BF128Ghash.ofFast`.

```lean
def toConcrete (v : FastBF128Ghash) : ConcreteBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.ofConcrete` (definition, [line 64](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L64))

> The fast element with the same polynomial-basis word: `BF128Ghash.toFast`.

```lean
def ofConcrete (x : ConcreteBF128Ghash) : FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.toNat_toConcrete` (theorem, [line 66](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L66))

```lean
theorem toNat_toConcrete (v : FastBF128Ghash) :
    (toConcrete v).toBitVec.toNat = v.toNat
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_ofConcrete` (theorem, [line 69](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L69))

```lean
theorem toConcrete_ofConcrete (x : ConcreteBF128Ghash) : toConcrete (ofConcrete x) = x
```

`BF128Ghash.Fast.FastBF128Ghash.ofConcrete_toConcrete` (theorem, [line 72](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L72))

```lean
theorem ofConcrete_toConcrete (v : FastBF128Ghash) : ofConcrete (toConcrete v) = v
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_injective` (theorem, [line 75](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L75))

```lean
theorem toConcrete_injective : Function.Injective toConcrete
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_eq_iff` (theorem, [line 78](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L78))

```lean
theorem toConcrete_eq_iff (v : FastBF128Ghash) (x : ConcreteBF128Ghash) :
    toConcrete v = x ↔ v.toNat = x.toBitVec.toNat
```

> ### Operations

`BF128Ghash.Fast.FastBF128Ghash.zero_def` (theorem, [line 96](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L96))

```lean
theorem zero_def : (0 : FastBF128Ghash) = zero
```

`BF128Ghash.Fast.FastBF128Ghash.one_def` (theorem, [line 97](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L97))

```lean
theorem one_def : (1 : FastBF128Ghash) = one
```

`BF128Ghash.Fast.FastBF128Ghash.add_def` (theorem, [line 98](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L98))

```lean
theorem add_def (a b : FastBF128Ghash) : a + b = add a b
```

`BF128Ghash.Fast.FastBF128Ghash.neg_def` (theorem, [line 99](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L99))

```lean
theorem neg_def (a : FastBF128Ghash) : -a = a
```

`BF128Ghash.Fast.FastBF128Ghash.sub_def` (theorem, [line 100](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L100))

```lean
theorem sub_def (a b : FastBF128Ghash) : a - b = a + b
```

`BF128Ghash.Fast.FastBF128Ghash.mul_def` (theorem, [line 101](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L101))

```lean
theorem mul_def (a b : FastBF128Ghash) : a * b = mul a b
```

`BF128Ghash.Fast.FastBF128Ghash.inv_def` (theorem, [line 102](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L102))

```lean
theorem inv_def (a : FastBF128Ghash) : a⁻¹ = inv a
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_zero` (theorem, [line 104](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L104))

```lean
theorem toConcrete_zero : toConcrete 0 = 0
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_one` (theorem, [line 105](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L105))

```lean
theorem toConcrete_one : toConcrete 1 = 1
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_add` (theorem, [line 107](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L107))

```lean
theorem toConcrete_add (a b : FastBF128Ghash) :
    toConcrete (a + b) = toConcrete a + toConcrete b
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_neg` (theorem, [line 113](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L113))

> Not a simp lemma: `neg_def` rewrites `-a` to `a` first.

```lean
theorem toConcrete_neg (a : FastBF128Ghash) : toConcrete (-a) = -toConcrete a
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_sub` (theorem, [line 115](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L115))

```lean
theorem toConcrete_sub (a b : FastBF128Ghash) :
    toConcrete (a - b) = toConcrete a - toConcrete b
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_mul` (theorem, [line 119](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L119))

```lean
theorem toConcrete_mul (a b : FastBF128Ghash) :
    toConcrete (a * b) = toConcrete a * toConcrete b
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_square` (theorem, [line 123](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L123))

```lean
theorem toConcrete_square (a : FastBF128Ghash) :
    toConcrete (square a) = BF128Ghash.square (toConcrete a)
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_powTwoPow` (theorem, [line 127](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L127))

```lean
theorem toConcrete_powTwoPow (a : FastBF128Ghash) (k : ℕ) :
    toConcrete (powTwoPow a k) = BF128Ghash.powTwoPow (toConcrete a) k
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_inv` (theorem, [line 131](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L131))

```lean
theorem toConcrete_inv (a : FastBF128Ghash) : toConcrete a⁻¹ = (toConcrete a)⁻¹
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_npowGo` (theorem, [line 134](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L134))

```lean
theorem toConcrete_npowGo (acc base : FastBF128Ghash) (n : ℕ) :
    toConcrete (npowGo acc base n) = toConcrete acc * toConcrete base ^ n
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_npow` (theorem, [line 152](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L152))

```lean
theorem toConcrete_npow (a : FastBF128Ghash) (n : ℕ) :
    toConcrete (npow a n) = toConcrete a ^ n
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_ite_zero` (theorem, [line 156](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L156))

```lean
theorem toConcrete_ite_zero {p : Prop} [Decidable p] (x : FastBF128Ghash) :
    toConcrete (if p then 0 else x) = if p then 0 else toConcrete x
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_nsmul` (theorem, [line 160](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L160))

```lean
theorem toConcrete_nsmul (n : ℕ) (x : FastBF128Ghash) : toConcrete (n • x) = n • toConcrete x
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_zsmul` (theorem, [line 163](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L163))

```lean
theorem toConcrete_zsmul (n : ℤ) (x : FastBF128Ghash) : toConcrete (n • x) = n • toConcrete x
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_natCast` (theorem, [line 166](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L166))

```lean
theorem toConcrete_natCast (n : ℕ) :
    toConcrete (n : FastBF128Ghash) = (n : ConcreteBF128Ghash)
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_intCast` (theorem, [line 172](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L172))

```lean
theorem toConcrete_intCast (n : ℤ) :
    toConcrete (n : FastBF128Ghash) = (n : ConcreteBF128Ghash)
```

> ### The field

`BF128Ghash.Fast.FastBF128Ghash.pow_def` (theorem, [line 182](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L182))

```lean
theorem pow_def (a : FastBF128Ghash) (n : ℕ) : a ^ n = npow a n
```

`BF128Ghash.Fast.FastBF128Ghash.toConcrete_pow` (theorem, [line 184](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L184))

```lean
theorem toConcrete_pow (a : FastBF128Ghash) (n : ℕ) :
    toConcrete (a ^ n) = toConcrete a ^ n
```

`BF128Ghash.Fast.FastBF128Ghash.instCommRing` (instance, [line 188](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L188))

```lean
instance instCommRing : CommRing FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.instField` (instance, [line 194](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L194))

> The GHASH field on two limbs, with binary exponentiation and Itoh–Tsujii inversion.

```lean
instance instField : Field FastBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.zpow_def` (theorem, [line 214](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L214))

```lean
theorem zpow_def (a : FastBF128Ghash) (n : ℤ) : a ^ n = zpowRec (fun n a ↦ npow a n) n a
```

`BF128Ghash.Fast.FastBF128Ghash.ringEquiv` (definition, [line 224](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L224))

> The fast carrier is ring-isomorphic to the specification field.

```lean
def ringEquiv : FastBF128Ghash ≃+* ConcreteBF128Ghash
```

`BF128Ghash.Fast.FastBF128Ghash.ringEquiv_apply` (theorem, [line 232](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L232))

```lean
theorem ringEquiv_apply (a : FastBF128Ghash) : ringEquiv a = toConcrete a
```

`BF128Ghash.Fast.FastBF128Ghash.ringEquiv_symm_apply` (theorem, [line 234](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean#L234))

```lean
theorem ringEquiv_symm_apply (x : ConcreteBF128Ghash) : ringEquiv.symm x = ofConcrete x
```

## Depends on

- [GHASH Polynomial-Basis Field](../impl.md)

## Sources

- [CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Fast/Basic.lean)
- [Declaration ledger](../../../../../../sources/comppoly/CompPoly.Fields.Binary.BF128Ghash.Fast.Basic.json)
