---
catalog: module
lean: Montgomery.Native64x4.Mont64x4Field, Montgomery.Native64x4.Mont64x4Field.modulus_pos, Montgomery.Native64x4.Mont64x4Field.modulus_lt, Montgomery.Native64x4.Mont64x4Field.q_toNat, Montgomery.Native64x4.Mont64x4Field.negInv_mul_q, Montgomery.Native64x4.Mont64x4Field.two_ne_zero, Montgomery.Native64x4.Mont64x4Field.r_ne_zero, Montgomery.Native64x4.FastField, Montgomery.Native64x4.FastField.val_lt, Montgomery.Native64x4.FastField.zero, Montgomery.Native64x4.FastField.one, Montgomery.Native64x4.FastField.add, Montgomery.Native64x4.FastField.sub, Montgomery.Native64x4.FastField.neg, Montgomery.Native64x4.FastField.mulKernel, Montgomery.Native64x4.FastField.squareKernel, Montgomery.Native64x4.FastField.mul, Montgomery.Native64x4.FastField.square, Montgomery.Native64x4.FastField.pow, Montgomery.Native64x4.FastField.squareCached, Montgomery.Native64x4.FastField.powTrimmedGo, Montgomery.Native64x4.FastField.powTrimmedStart, Montgomery.Native64x4.FastField.powTrimmed, Montgomery.Native64x4.FastField.inv, Montgomery.Native64x4.FastField.div, Montgomery.Native64x4.FastField.toLimbs4, Montgomery.Native64x4.FastField.toNat, Montgomery.Native64x4.FastField.toField, Montgomery.Native64x4.FastField.ofCanonicalNat, Montgomery.Native64x4.FastField.ofNat, Montgomery.Native64x4.FastField.ofField, Montgomery.Native64x4.FastField.ofInt, Montgomery.Native64x4.FastField.zero_def, Montgomery.Native64x4.FastField.one_def, Montgomery.Native64x4.FastField.add_def, Montgomery.Native64x4.FastField.neg_def, Montgomery.Native64x4.FastField.sub_def, Montgomery.Native64x4.FastField.mul_def, Montgomery.Native64x4.FastField.inv_def, Montgomery.Native64x4.FastField.div_def, Montgomery.Native64x4.FastField.square_def, Montgomery.Native64x4.FastField.val_mul, Montgomery.Native64x4.FastField.toNat_lt, Montgomery.Native64x4.FastField.toField_ofCanonicalNat, Montgomery.Native64x4.FastField.toNat_ofCanonicalNat, Montgomery.Native64x4.FastField.toField_ofField, Montgomery.Native64x4.FastField.ofField_toField, Montgomery.Native64x4.FastField.toField_injective, Montgomery.Native64x4.FastField.toField_zero, Montgomery.Native64x4.FastField.toField_one, Montgomery.Native64x4.FastField.toField_add, Montgomery.Native64x4.FastField.toField_sub, Montgomery.Native64x4.FastField.toField_neg, Montgomery.Native64x4.FastField.toField_mul, Montgomery.Native64x4.FastField.toField_square, Montgomery.Native64x4.FastField.toField_pow, Montgomery.Native64x4.FastField.toField_inv, Montgomery.Native64x4.FastField.toField_div, Montgomery.Native64x4.FastField.toField_natCast, Montgomery.Native64x4.FastField.toField_intCast, Montgomery.Native64x4.FastField.toField_nsmul, Montgomery.Native64x4.FastField.toField_zsmul, Montgomery.Native64x4.FastField.toField_npow, Montgomery.Native64x4.FastField.toField_zpow, Montgomery.Native64x4.FastField.toField_nnratCast, Montgomery.Native64x4.FastField.toField_ratCast, Montgomery.Native64x4.FastField.toField_nnqsmul, Montgomery.Native64x4.FastField.toField_qsmul, Montgomery.Native64x4.FastField.ringEquiv, Montgomery.Native64x4.FastField.ringEquiv_apply, Montgomery.Native64x4.FastField.ringEquiv_symm_apply, Montgomery.Native64x4.FastField.instField, Montgomery.Native64x4.FastField.pow_eq_powTrimmed, Montgomery.Native64x4.FastField.instNonBinaryField
statement: formalized
proof: formalized
---

# Fast four-limb Montgomery fields

`CompPoly.Fields.Montgomery.Native64x4Field`, in [CompPoly/Fields/Montgomery/Native64x4Field.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean), by Georgios Raikos, Gregor Mitscha-Baude.

> The carrier `{ x : Limbs4 // x.toNat < modulus }` stores the Montgomery residue
> `x * 2 ^ 256 mod modulus` for any prime modulus below `2 ^ 256`; `toField` divides by `2 ^ 256`
> and lands in `ZMod modulus`, and all arithmetic is transported along that ring isomorphism.
>
> ## Main results
>
> * `FastField` — the carrier, `{ x : Limbs4 // x.toNat < modulus }`
> * `toField_add`, `toField_mul`, … — `@[simp]` equivalences with the canonical field
> * `Mont64x4Field` — the per-field constants class
> * `ringEquiv`, `instField` — the ring isomorphism and the transferred `Field` instance

> ## Per-field constants

`Montgomery.Native64x4.Mont64x4Field` (class, [line 37](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L37))

> Per-field data for a fast four-limb Montgomery field with radix `R = 2 ^ 256`.  All side
> conditions are concrete numeral facts, discharged by `decide` at instantiation.

```lean
class Mont64x4Field (modulus : ℕ) where
  /-- `modulus` is prime. -/
  prime : modulus.Prime
  /-- The modulus in four 64-bit limbs. -/
  modulusLimbs : Limbs4
  /-- `2 ^ 256 mod modulus`, the Montgomery representation of one. -/
  rModModulus : Limbs4
  /-- `(2 ^ 256) ^ 2 mod modulus`, used to enter Montgomery form. -/
  r2ModModulus : Limbs4
  /-- `-modulus⁻¹ mod 2 ^ 64`, used by Montgomery reduction. -/
  montgomeryNegInv : UInt64
  modulusLimbs_toNat : modulusLimbs.toNat = modulus := by decide
  two_lt_modulus : 2 < modulus := by decide
  rModModulus_toNat : rModModulus.toNat = 2 ^ 256 % modulus := by decide
  r2ModModulus_toNat : r2ModModulus.toNat = (2 ^ 256) ^ 2 % modulus := by decide
  montgomeryNegInv_mul_modulus_mod_two_pow_64 :
    montgomeryNegInv.toNat * modulus % 2 ^ 64 = 2 ^ 64 - 1 := by decide
```

> ## Modulus facts

`Montgomery.Native64x4.Mont64x4Field.modulus_pos` (theorem, [line 63](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L63))

```lean
theorem modulus_pos : 0 < modulus
```

`Montgomery.Native64x4.Mont64x4Field.modulus_lt` (theorem, [line 65](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L65))

```lean
theorem modulus_lt : modulus < 2 ^ 256
```

`Montgomery.Native64x4.Mont64x4Field.q_toNat` (theorem, [line 69](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L69))

```lean
theorem q_toNat : P.modulusLimbs.toNat = modulus
```

`Montgomery.Native64x4.Mont64x4Field.negInv_mul_q` (theorem, [line 71](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L71))

```lean
theorem negInv_mul_q : P.montgomeryNegInv.toNat * P.modulusLimbs.toNat % 2 ^ 64 = 2 ^ 64 - 1
```

`Montgomery.Native64x4.Mont64x4Field.two_ne_zero` (theorem, [line 77](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L77))

```lean
theorem two_ne_zero : (2 : ZMod modulus) ≠ 0
```

`Montgomery.Native64x4.Mont64x4Field.r_ne_zero` (theorem, [line 82](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L82))

```lean
theorem r_ne_zero : ((2 ^ 256 : ℕ) : ZMod modulus) ≠ 0
```

> ## The carrier

`Montgomery.Native64x4.FastField` (definition, [line 93](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L93))

> The fast carrier: four 64-bit limbs holding a Montgomery residue below `modulus`, erasing
> to `Limbs4` at runtime.

```lean
def FastField (modulus : ℕ) [Mont64x4Field modulus] : Type
```

`Montgomery.Native64x4.FastField.val_lt` (theorem, [line 105](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L105))

```lean
theorem val_lt (x : FastField modulus) : x.val.toNat < P.modulusLimbs.toNat
```

> ### Arithmetic

`Montgomery.Native64x4.FastField.zero` (definition, [line 112](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L112))

> The zero element.

```lean
def zero (modulus : ℕ) [P : Mont64x4Field modulus] : FastField modulus
```

`Montgomery.Native64x4.FastField.one` (definition, [line 118](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L118))

> The one element, the Montgomery residue `2 ^ 256 mod modulus`.

```lean
def one (modulus : ℕ) [P : Mont64x4Field modulus] : FastField modulus
```

`Montgomery.Native64x4.FastField.add` (definition, [line 126](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L126))

> Fast modular addition in Montgomery form. Borrow the second operand so chained additions
> can reuse the first operand's storage. Keep the function specialized rather than inline so
> this ownership boundary survives at call sites.

```lean
def add (x : FastField modulus) (y : @& FastField modulus) : FastField modulus
```

`Montgomery.Native64x4.FastField.sub` (definition, [line 132](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L132))

> Fast modular subtraction in Montgomery form.

```lean
def sub (x y : FastField modulus) : FastField modulus
```

`Montgomery.Native64x4.FastField.neg` (definition, [line 138](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L138))

> Fast modular negation in Montgomery form.

```lean
def neg (x : FastField modulus) : FastField modulus
```

`Montgomery.Native64x4.FastField.mulKernel` (definition, [line 145](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L145))

> Keep modulus words dynamic so clang recognizes widening products. The scalar API
> continues to inline `Native64x4.mul` directly for callers that retain unboxed state.

```lean
def mulKernel (q : Limbs4) (negInv : UInt64) (a b : Limbs4) : Limbs4
```

`Montgomery.Native64x4.FastField.squareKernel` (definition, [line 149](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L149))

> The same code-generation boundary for the dedicated symmetric square.

```lean
def squareKernel (q : Limbs4) (negInv : UInt64) (a : Limbs4) : Limbs4
```

`Montgomery.Native64x4.FastField.mul` (definition, [line 153](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L153))

> Fast Montgomery multiplication.

```lean
def mul (x y : FastField modulus) : FastField modulus
```

`Montgomery.Native64x4.FastField.square` (definition, [line 160](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L160))

> Fast squaring.

```lean
def square (x : FastField modulus) : FastField modulus
```

`Montgomery.Native64x4.FastField.pow` (definition, [line 163](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L163))

> Exponentiation by repeated squaring.

```lean
def pow (x : FastField modulus) (n : ℕ) : FastField modulus
```

`Montgomery.Native64x4.FastField.squareCached` (definition, [line 167](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L167))

> Dedicated square with shared symmetric limb products.

```lean
def squareCached (x : FastField modulus) : FastField modulus
```

`Montgomery.Native64x4.FastField.powTrimmedGo` (definition, [line 178](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L178))

> Binary powering without the final unused square.

```lean
def powTrimmedGo (n : ℕ) (a x : FastField modulus) : FastField modulus
```

`Montgomery.Native64x4.FastField.powTrimmedStart` (definition, [line 184](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L184))

> Start with the first selected power instead of multiplying by one.

```lean
def powTrimmedStart (n : ℕ) (x : FastField modulus) : FastField modulus
```

`Montgomery.Native64x4.FastField.powTrimmed` (definition, [line 191](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L191))

> Exponentiation skipping the initial identity product and final unused square.

```lean
def powTrimmed (x : FastField modulus) (n : ℕ) : FastField modulus
```

`Montgomery.Native64x4.FastField.inv` (definition, [line 195](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L195))

> Inversion by Fermat's little theorem, `x⁻¹ = x ^ (modulus - 2)`.

```lean
def inv (x : FastField modulus) : FastField modulus
```

`Montgomery.Native64x4.FastField.div` (definition, [line 198](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L198))

> Division through inversion.

```lean
def div (x y : FastField modulus) : FastField modulus
```

> ### Conversions

`Montgomery.Native64x4.FastField.toLimbs4` (definition, [line 203](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L203))

> The canonical limb representative of a fast element: one Montgomery reduction.

```lean
def toLimbs4 (x : FastField modulus) : Limbs4
```

`Montgomery.Native64x4.FastField.toNat` (definition, [line 207](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L207))

> The canonical natural representative of a fast element.

```lean
def toNat (x : FastField modulus) : ℕ
```

`Montgomery.Native64x4.FastField.toField` (definition, [line 210](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L210))

> The canonical `ZMod` value of a fast element.

```lean
def toField (x : FastField modulus) : ZMod modulus
```

`Montgomery.Native64x4.FastField.ofCanonicalNat` (definition, [line 219](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L219))

> Build a fast element from a canonical natural representative.

```lean
def ofCanonicalNat (n : ℕ) (h : n < modulus) : FastField modulus
```

`Montgomery.Native64x4.FastField.ofNat` (definition, [line 226](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L226))

> Convert a natural number into fast Montgomery form.

```lean
def ofNat (modulus : ℕ) [P : Mont64x4Field modulus] (n : ℕ) : FastField modulus
```

`Montgomery.Native64x4.FastField.ofField` (definition, [line 230](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L230))

> Convert from the canonical field into fast Montgomery form.

```lean
def ofField (x : ZMod modulus) : FastField modulus
```

`Montgomery.Native64x4.FastField.ofInt` (definition, [line 234](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L234))

> Convert an integer into fast Montgomery form.

```lean
def ofInt (modulus : ℕ) [P : Mont64x4Field modulus] (n : Int) :
    FastField modulus
```

`Montgomery.Native64x4.FastField.zero_def` (theorem, [line 262](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L262))

```lean
theorem zero_def : (0 : FastField modulus) = FastField.zero modulus
```

`Montgomery.Native64x4.FastField.one_def` (theorem, [line 263](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L263))

```lean
theorem one_def : (1 : FastField modulus) = FastField.one modulus
```

`Montgomery.Native64x4.FastField.add_def` (theorem, [line 264](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L264))

```lean
theorem add_def (x y : FastField modulus) : x + y = FastField.add x y
```

`Montgomery.Native64x4.FastField.neg_def` (theorem, [line 265](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L265))

```lean
theorem neg_def (x : FastField modulus) : -x = FastField.neg x
```

`Montgomery.Native64x4.FastField.sub_def` (theorem, [line 266](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L266))

```lean
theorem sub_def (x y : FastField modulus) : x - y = FastField.sub x y
```

`Montgomery.Native64x4.FastField.mul_def` (theorem, [line 267](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L267))

```lean
theorem mul_def (x y : FastField modulus) : x * y = FastField.mul x y
```

`Montgomery.Native64x4.FastField.inv_def` (theorem, [line 268](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L268))

```lean
theorem inv_def (x : FastField modulus) : x⁻¹ = FastField.inv x
```

`Montgomery.Native64x4.FastField.div_def` (theorem, [line 269](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L269))

```lean
theorem div_def (x y : FastField modulus) : x / y = x * y⁻¹
```

`Montgomery.Native64x4.FastField.square_def` (theorem, [line 270](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L270))

```lean
theorem square_def (x : FastField modulus) : FastField.square x = x * x
```

`Montgomery.Native64x4.FastField.val_mul` (theorem, [line 273](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L273))

> The limbs of a product.

```lean
theorem val_mul (x y : FastField modulus) :
    (x * y).val = Native64x4.mul P.modulusLimbs P.montgomeryNegInv x.val y.val
```

> ## Correctness

`Montgomery.Native64x4.FastField.toNat_lt` (theorem, [line 316](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L316))

```lean
theorem toNat_lt (x : FastField modulus) : toNat x < modulus
```

`Montgomery.Native64x4.FastField.toField_ofCanonicalNat` (theorem, [line 335](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L335))

```lean
theorem toField_ofCanonicalNat {n : ℕ} (h : n < modulus) :
    toField (ofCanonicalNat n h) = (n : ZMod modulus)
```

`Montgomery.Native64x4.FastField.toNat_ofCanonicalNat` (theorem, [line 341](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L341))

```lean
theorem toNat_ofCanonicalNat {n : ℕ} (h : n < modulus) : toNat (ofCanonicalNat n h) = n
```

`Montgomery.Native64x4.FastField.toField_ofField` (theorem, [line 346](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L346))

> Converting from the canonical field to fast form and back is the identity.

```lean
theorem toField_ofField (x : ZMod modulus) : toField (ofField x) = x
```

`Montgomery.Native64x4.FastField.ofField_toField` (theorem, [line 351](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L351))

> Converting from fast form to the canonical field and back is the identity.

```lean
theorem ofField_toField (x : FastField modulus) : ofField (toField x) = x
```

`Montgomery.Native64x4.FastField.toField_injective` (theorem, [line 360](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L360))

> The canonical-field interpretation distinguishes fast values.

```lean
theorem toField_injective : Function.Injective (toField (modulus := modulus))
```

> ### Field operations

`Montgomery.Native64x4.FastField.toField_zero` (theorem, [line 366](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L366))

```lean
theorem toField_zero : toField (0 : FastField modulus) = 0
```

`Montgomery.Native64x4.FastField.toField_one` (theorem, [line 371](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L371))

```lean
theorem toField_one : toField (1 : FastField modulus) = 1
```

`Montgomery.Native64x4.FastField.toField_add` (theorem, [line 377](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L377))

```lean
theorem toField_add (x y : FastField modulus) : toField (x + y) = toField x + toField y
```

`Montgomery.Native64x4.FastField.toField_sub` (theorem, [line 384](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L384))

```lean
theorem toField_sub (x y : FastField modulus) : toField (x - y) = toField x - toField y
```

`Montgomery.Native64x4.FastField.toField_neg` (theorem, [line 392](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L392))

```lean
theorem toField_neg (x : FastField modulus) : toField (-x) = -toField x
```

`Montgomery.Native64x4.FastField.toField_mul` (theorem, [line 400](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L400))

```lean
theorem toField_mul (x y : FastField modulus) : toField (x * y) = toField x * toField y
```

`Montgomery.Native64x4.FastField.toField_square` (theorem, [line 417](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L417))

```lean
theorem toField_square (x : FastField modulus) : toField (square x) = toField x * toField x
```

`Montgomery.Native64x4.FastField.toField_pow` (theorem, [line 421](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L421))

```lean
theorem toField_pow (x : FastField modulus) (n : ℕ) : toField (pow x n) = toField x ^ n
```

`Montgomery.Native64x4.FastField.toField_inv` (theorem, [line 447](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L447))

```lean
theorem toField_inv (x : FastField modulus) : toField x⁻¹ = (toField x)⁻¹
```

`Montgomery.Native64x4.FastField.toField_div` (theorem, [line 456](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L456))

```lean
theorem toField_div (x y : FastField modulus) : toField (x / y) = toField x / toField y
```

`Montgomery.Native64x4.FastField.toField_natCast` (theorem, [line 461](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L461))

```lean
theorem toField_natCast (n : ℕ) : toField (n : FastField modulus) = (n : ZMod modulus)
```

`Montgomery.Native64x4.FastField.toField_intCast` (theorem, [line 467](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L467))

```lean
theorem toField_intCast (n : Int) : toField (n : FastField modulus) = (n : ZMod modulus)
```

`Montgomery.Native64x4.FastField.toField_nsmul` (theorem, [line 472](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L472))

```lean
theorem toField_nsmul (n : ℕ) (x : FastField modulus) : toField (n • x) = n • toField x
```

`Montgomery.Native64x4.FastField.toField_zsmul` (theorem, [line 477](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L477))

```lean
theorem toField_zsmul (n : Int) (x : FastField modulus) : toField (n • x) = n • toField x
```

`Montgomery.Native64x4.FastField.toField_npow` (theorem, [line 482](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L482))

```lean
theorem toField_npow (x : FastField modulus) (n : ℕ) : toField (x ^ n) = toField x ^ n
```

`Montgomery.Native64x4.FastField.toField_zpow` (theorem, [line 487](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L487))

```lean
theorem toField_zpow (x : FastField modulus) (n : Int) : toField (x ^ n) = toField x ^ n
```

`Montgomery.Native64x4.FastField.toField_nnratCast` (theorem, [line 501](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L501))

```lean
theorem toField_nnratCast (q : ℚ≥0) : toField (q : FastField modulus) = (q : ZMod modulus)
```

`Montgomery.Native64x4.FastField.toField_ratCast` (theorem, [line 506](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L506))

```lean
theorem toField_ratCast (q : ℚ) : toField (q : FastField modulus) = (q : ZMod modulus)
```

`Montgomery.Native64x4.FastField.toField_nnqsmul` (theorem, [line 511](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L511))

```lean
theorem toField_nnqsmul (q : ℚ≥0) (x : FastField modulus) : toField (q • x) = q • toField x
```

`Montgomery.Native64x4.FastField.toField_qsmul` (theorem, [line 516](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L516))

```lean
theorem toField_qsmul (q : ℚ) (x : FastField modulus) : toField (q • x) = q • toField x
```

> ### Algebraic structure

`Montgomery.Native64x4.FastField.ringEquiv` (definition, [line 523](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L523))

> Ring equivalence between the fast Montgomery representation and the canonical field.

```lean
def ringEquiv (modulus : ℕ) [P : Mont64x4Field modulus] :
    FastField modulus ≃+* ZMod modulus
```

`Montgomery.Native64x4.FastField.ringEquiv_apply` (theorem, [line 533](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L533))

```lean
theorem ringEquiv_apply {x : FastField modulus} : ringEquiv modulus x = toField x
```

`Montgomery.Native64x4.FastField.ringEquiv_symm_apply` (theorem, [line 536](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L536))

```lean
theorem ringEquiv_symm_apply {x : ZMod modulus} : (ringEquiv modulus).symm x = ofField x
```

`Montgomery.Native64x4.FastField.instField` (instance, [line 539](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L539))

> Field instance transferred from the canonical field through `toField`.

```lean
instance instField : _root_.Field (FastField modulus)
```

`Montgomery.Native64x4.FastField.pow_eq_powTrimmed` (theorem, [line 591](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L591))

> The optimized exponentiation implements the original field power.

```lean
theorem pow_eq_powTrimmed : @pow = @powTrimmed
```

`Montgomery.Native64x4.FastField.instNonBinaryField` (instance, [line 597](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean#L597))

> A fast four-limb field is non-binary.

```lean
instance instNonBinaryField : NonBinaryField (FastField modulus)
```

## Depends on

- [Non-binary fields and polynomial utilities](../../basic.md)
- [Four-limb Montgomery arithmetic: runtime definitions (zero-import)](native64x4defs.md)

## Proof depends on

- [Correctness of four-limb CIOS Montgomery multiplication](../part-02/native64x4mul.md)

## Sources

- [CompPoly/Fields/Montgomery/Native64x4Field.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native64x4Field.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Montgomery.Native64x4Field.json)
