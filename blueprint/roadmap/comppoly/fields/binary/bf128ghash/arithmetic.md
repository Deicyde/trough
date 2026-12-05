---
catalog: module
lean: BF128Ghash.ConcreteBF128Ghash, BF128Ghash.ConcreteBF128Ghash.toBitVec, BF128Ghash.ofBitVec, BF128Ghash.toNat_toBitVec, BF128Ghash.toNat_ofFast, BF128Ghash.toFast_ofBitVec, BF128Ghash.toNat_toFast, BF128Ghash.toBitVec_ofBitVec, BF128Ghash.ofBitVec_toBitVec, BF128Ghash.ofFast_toFast, BF128Ghash.toFast_ofFast, BF128Ghash.toFast_injective, BF128Ghash.toBitVec_injective, BF128Ghash.ConcreteBF128Ghash.ext, BF128Ghash.equivBitVec, BF128Ghash.R_val, BF128Ghash.fold_step, BF128Ghash.reduce_clMul, BF128Ghash.toNat_fold_step, BF128Ghash.toNat_reduce_clMul, BF128Ghash.toFast_eq_ofNat, BF128Ghash.ofFast_eq_iff, BF128Ghash.toBitVec_zero, BF128Ghash.toBitVec_one, BF128Ghash.toFast_add, BF128Ghash.toBitVec_add, BF128Ghash.add_eq_ofBitVec, BF128Ghash.mul, BF128Ghash.mulFast, BF128Ghash.ofFast_mul, BF128Ghash.mul_eq_mulFast, BF128Ghash.toBitVec_mul, BF128Ghash.toFast_mul, BF128Ghash.add_assoc, BF128Ghash.add_comm, BF128Ghash.add_zero, BF128Ghash.zero_add, BF128Ghash.neg_add_cancel, BF128Ghash.add_self_cancel, BF128Ghash.nsmul_succ, BF128Ghash.zsmul_succ, BF128Ghash.int_neg_mod_two, BF128Ghash.zsmul_neg, BF128Ghash.natCast, BF128Ghash.natCast_eq, BF128Ghash.natCast_zero, BF128Ghash.natCast_succ, BF128Ghash.intCast, BF128Ghash.intCast_ofNat, BF128Ghash.intCast_negSucc, BF128Ghash.square, BF128Ghash.squareFast, BF128Ghash.ofFast_square, BF128Ghash.square_eq_squareFast, BF128Ghash.powTwoPow, BF128Ghash.ofFast_powTwoPow, BF128Ghash.powTwoPowFast, BF128Ghash.powTwoPow_eq_powTwoPowFast, BF128Ghash.invItohTsujii, BF128Ghash.invFast, BF128Ghash.ofFast_inv, BF128Ghash.invItohTsujii_eq_invFast, BF128Ghash.inv_zero, BF128Ghash.instDivConcreteBF128Ghash, BF128Ghash.instHDivConcreteBF128Ghash, BF128Ghash.div_eq_mul_inv
statement: formalized
proof: formalized
---

# GHASH polynomial-basis arithmetic

`CompPoly.Fields.Binary.BF128Ghash.Arithmetic`, in [CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean), by Chung Thai Nguyen, Quang Dao, Dimitris Mitsios.

> The nominal carrier stores 128 polynomial coefficients, with bit `i` representing `X^i`, in
> the two `UInt64` limbs of `Fast.FastBF128Ghash`: `ofFast` is its constructor and `toFast` its
> projection. Compiled code therefore passes an element as one object with two machine words,
> not as a 128-bit bignum. `ConcreteBF128Ghash.toBitVec` and `ofBitVec` read and write the
> coordinates as a `BitVec 128`, and the specification operations are stated on those bit
> vectors. Multiplication folds the full carry-less product modulo
> `X^128 + X^7 + X^2 + X + 1`. Inversion uses repeated squaring and a fixed addition chain,
> sending zero to zero. These operations and the explicit word maps require no irreducibility
> certificate.
>
> Addition is limbwise exclusive-or. Compiled code computes multiplication, squaring, repeated
> squaring and inversion on the two-limb kernel of `CompPoly.Fields.Binary.BF128Ghash.Fast.Defs`.
> The `@[csimp]` lemmas `mul_eq_mulFast`, `square_eq_squareFast`, `powTwoPow_eq_powTwoPowFast`
> and `invItohTsujii_eq_invFast` replace each specification operation by the kernel applied to
> the stored limbs, so compiled code converts nothing. Each lemma precedes the first definition
> or instance that calls its operation, so the compiled instances call the kernel too. A
> function that reaches these operations through an instance, or through a generic function
> specialized at `ConcreteBF128Ghash`, therefore runs the kernel. The kernel's correctness
> proofs (`BF128Ghash.Fast.FastBF128Ghash.toNat_mul` and
> `BF128Ghash.Fast.FastBF128Ghash.toNat_square`) import no polynomial ring.
> `CompPoly.Fields.Binary.BF128Ghash.Impl` routes natural and integer powers in the same way.
>
> `CompPoly.Fields.Binary.BF128Ghash.Impl` proves correspondence with the polynomial quotient
> and supplies the canonical ring and field instances. The coordinates here describe
> polynomial coefficients; byte and wire formats require an explicit conversion.
>
> ## References
>
> * Dworkin, M., *Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode
>   (GCM) and GMAC*, NIST SP 800-38D.
>   https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf

`BF128Ghash.ConcreteBF128Ghash` (structure, [line 59](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L59))

> An element of `GF(2)[X] / (X^128 + X^7 + X^2 + X + 1)` in a polynomial basis, stored as
> the two limbs of `Fast.FastBF128Ghash`: bit `i` of `lo` is the coefficient of `X^i`, and bit
> `i` of `hi` is the coefficient of `X^(64 + i)`.

```lean
structure ConcreteBF128Ghash where
  /-- The element with the given two polynomial-basis limbs. -/
  ofFast ::
  /-- The two polynomial-basis limbs, low limb first. -/
  toFast : Fast.FastBF128Ghash
  deriving DecidableEq, BEq
```

`BF128Ghash.ConcreteBF128Ghash.toBitVec` (definition, [line 69](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L69))

> The polynomial-basis coordinates: bit `i` is the coefficient of `X^i`.

```lean
def ConcreteBF128Ghash.toBitVec (a : ConcreteBF128Ghash) : BitVec 128
```

`BF128Ghash.ofBitVec` (definition, [line 73](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L73))

> Construct a field element from its polynomial-basis coordinates.

```lean
def ofBitVec (a : BitVec 128) : ConcreteBF128Ghash
```

`BF128Ghash.toNat_toBitVec` (theorem, [line 76](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L76))

> The coordinates and the limbs denote the same natural number.

```lean
theorem toNat_toBitVec (a : ConcreteBF128Ghash) : a.toBitVec.toNat = a.toFast.toNat
```

`BF128Ghash.toNat_ofFast` (theorem, [line 80](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L80))

> The coordinates of an element built from limbs.

```lean
theorem toNat_ofFast (v : Fast.FastBF128Ghash) : (ofFast v).toBitVec.toNat = v.toNat
```

`BF128Ghash.toFast_ofBitVec` (theorem, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L83))

> The limbs of an element built from its coordinates.

```lean
theorem toFast_ofBitVec (a : BitVec 128) :
    (ofBitVec a).toFast = Fast.FastBF128Ghash.ofNat a.toNat
```

`BF128Ghash.toNat_toFast` (theorem, [line 87](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L87))

> The limbs of an element, as a natural number, are its coordinates.

```lean
theorem toNat_toFast (a : ConcreteBF128Ghash) : (toFast a).toNat = a.toBitVec.toNat
```

`BF128Ghash.toBitVec_ofBitVec` (theorem, [line 90](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L90))

> Reading the coordinates of a constructed element recovers the input word.

```lean
theorem toBitVec_ofBitVec (a : BitVec 128) : (ofBitVec a).toBitVec = a
```

`BF128Ghash.ofBitVec_toBitVec` (theorem, [line 96](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L96))

> Reconstructing an element from its coordinates recovers that element.

```lean
theorem ofBitVec_toBitVec (a : ConcreteBF128Ghash) : ofBitVec a.toBitVec = a
```

`BF128Ghash.ofFast_toFast` (theorem, [line 99](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L99))

```lean
theorem ofFast_toFast (a : ConcreteBF128Ghash) : ofFast (toFast a) = a
```

`BF128Ghash.toFast_ofFast` (theorem, [line 101](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L101))

```lean
theorem toFast_ofFast (v : Fast.FastBF128Ghash) : toFast (ofFast v) = v
```

`BF128Ghash.toFast_injective` (theorem, [line 104](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L104))

> The limbs uniquely determine a field element.

```lean
theorem toFast_injective : Function.Injective toFast
```

`BF128Ghash.toBitVec_injective` (theorem, [line 108](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L108))

> Polynomial-basis coordinates uniquely determine a field element.

```lean
theorem toBitVec_injective : Function.Injective ConcreteBF128Ghash.toBitVec
```

`BF128Ghash.ConcreteBF128Ghash.ext` (theorem, [line 112](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L112))

> Elements with equal polynomial-basis coordinates are equal.

```lean
theorem ConcreteBF128Ghash.ext {a b : ConcreteBF128Ghash}
    (h : a.toBitVec = b.toBitVec) : a = b
```

`BF128Ghash.equivBitVec` (definition, [line 116](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L116))

> The equivalence between field elements and their polynomial-basis coordinates.

```lean
def equivBitVec : ConcreteBF128Ghash ≃ BitVec 128
```

`BF128Ghash.R_val` (definition, [line 132](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L132))

> Folding Constant R = X^7 + X^2 + X + 1.
> Since P = X^128 + R, we have X^128 ≡ R (mod P).

```lean
def R_val : B128
```

`BF128Ghash.fold_step` (definition, [line 136](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L136))

> Replace the high half of a 256-bit polynomial word by its product with
> `X^7 + X^2 + X + 1`, then XOR the low half into the result.

```lean
def fold_step (prod : B256) : B256
```

`BF128Ghash.reduce_clMul` (definition, [line 143](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L143))

> Reduce a 256-bit polynomial word modulo `X^128 + X^7 + X^2 + X + 1` using two
> folds, then retain its low 128 bits.

```lean
def reduce_clMul (prod : B256) : B128
```

> ### The two-limb kernel

`BF128Ghash.toNat_fold_step` (theorem, [line 151](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L151))

> One fold is `Fast.ghashFoldNat` of the high half, added to the low half.

```lean
theorem toNat_fold_step (V : B256) :
    (fold_step V).toNat = Fast.ghashFoldNat (V.toNat >>> 128) ^^^ V.toNat % 2 ^ 128
```

`BF128Ghash.toNat_reduce_clMul` (theorem, [line 162](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L162))

> The reduction is `Fast.ghashReduceNat` on the word's natural number.

```lean
theorem toNat_reduce_clMul (V : B256) : (reduce_clMul V).toNat = Fast.ghashReduceNat V.toNat
```

`BF128Ghash.toFast_eq_ofNat` (theorem, [line 167](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L167))

> The limbs are the truncating split of the coordinates.

```lean
theorem toFast_eq_ofNat (a : ConcreteBF128Ghash) :
    toFast a = Fast.FastBF128Ghash.ofNat a.toBitVec.toNat
```

`BF128Ghash.ofFast_eq_iff` (theorem, [line 171](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L171))

```lean
theorem ofFast_eq_iff (v : Fast.FastBF128Ghash) (a : ConcreteBF128Ghash) :
    ofFast v = a ↔ v.toNat = a.toBitVec.toNat
```

`BF128Ghash.toBitVec_zero` (theorem, [line 196](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L196))

> Zero has every polynomial-basis coefficient equal to zero.

```lean
theorem toBitVec_zero : (0 : ConcreteBF128Ghash).toBitVec = 0#128
```

`BF128Ghash.toBitVec_one` (theorem, [line 199](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L199))

> One has only its constant coefficient equal to one.

```lean
theorem toBitVec_one : (1 : ConcreteBF128Ghash).toBitVec = 1#128
```

`BF128Ghash.toFast_add` (theorem, [line 202](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L202))

> The limbs of a sum are the limbwise exclusive-or of the limbs.

```lean
theorem toFast_add (a b : ConcreteBF128Ghash) :
    (a + b).toFast = Fast.FastBF128Ghash.add a.toFast b.toFast
```

`BF128Ghash.toBitVec_add` (theorem, [line 206](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L206))

> Addition is coefficientwise exclusive-or in the polynomial basis.

```lean
theorem toBitVec_add (a b : ConcreteBF128Ghash) :
    (a + b).toBitVec = a.toBitVec ^^^ b.toBitVec
```

`BF128Ghash.add_eq_ofBitVec` (theorem, [line 213](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L213))

> Addition is the exclusive-or of the coordinates.

```lean
theorem add_eq_ofBitVec (a b : ConcreteBF128Ghash) :
    a + b = ofBitVec (a.toBitVec ^^^ b.toBitVec)
```

`BF128Ghash.mul` (definition, [line 218](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L218))

> Multiply by reducing the carry-less product of the polynomial-basis words.

```lean
def mul (a b : ConcreteBF128Ghash) : ConcreteBF128Ghash
```

`BF128Ghash.mulFast` (definition, [line 222](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L222))

> Multiplication on the two-limb kernel. Compiled code runs this in place of `mul`.

```lean
def mulFast (a b : ConcreteBF128Ghash) : ConcreteBF128Ghash
```

`BF128Ghash.ofFast_mul` (theorem, [line 226](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L226))

> The kernel multiplies as the specification does.

```lean
theorem ofFast_mul (u v : Fast.FastBF128Ghash) :
    ofFast (Fast.FastBF128Ghash.mul u v) = mul (ofFast u) (ofFast v)
```

`BF128Ghash.mul_eq_mulFast` (theorem, [line 231](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L231))

```lean
theorem mul_eq_mulFast : @mul = @mulFast
```

`BF128Ghash.toBitVec_mul` (theorem, [line 238](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L238))

> The product coordinates are the reduced carry-less product of the input coordinates.

```lean
theorem toBitVec_mul (a b : ConcreteBF128Ghash) :
    (a * b).toBitVec = reduce_clMul (clMul a.toBitVec b.toBitVec)
```

`BF128Ghash.toFast_mul` (theorem, [line 242](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L242))

> The limbs of a product are the kernel's product of the limbs.

```lean
theorem toFast_mul (a b : ConcreteBF128Ghash) :
    (a * b).toFast = Fast.FastBF128Ghash.mul a.toFast b.toFast
```

`BF128Ghash.add_assoc` (lemma, [line 251](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L251))

```lean
lemma add_assoc (a b c : ConcreteBF128Ghash) : a + b + c = a + (b + c)
```

`BF128Ghash.add_comm` (lemma, [line 256](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L256))

```lean
lemma add_comm (a b : ConcreteBF128Ghash) : a + b = b + a
```

`BF128Ghash.add_zero` (lemma, [line 261](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L261))

```lean
lemma add_zero (a : ConcreteBF128Ghash) : a + 0 = a
```

`BF128Ghash.zero_add` (lemma, [line 266](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L266))

```lean
lemma zero_add (a : ConcreteBF128Ghash) : 0 + a = a
```

`BF128Ghash.neg_add_cancel` (lemma, [line 270](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L270))

```lean
lemma neg_add_cancel (a : ConcreteBF128Ghash) : -a + a = 0
```

`BF128Ghash.add_self_cancel` (lemma, [line 275](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L275))

```lean
lemma add_self_cancel (a : ConcreteBF128Ghash) : a + a = 0
```

`BF128Ghash.nsmul_succ` (lemma, [line 280](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L280))

```lean
lemma nsmul_succ (n : ℕ) (x : ConcreteBF128Ghash) :
    (if (n + 1) % 2 = 0 then (0 : ConcreteBF128Ghash) else x)
    = (if n % 2 = 0 then (0 : ConcreteBF128Ghash) else x) + x
```

`BF128Ghash.zsmul_succ` (lemma, [line 298](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L298))

```lean
lemma zsmul_succ (n : ℕ) (x : ConcreteBF128Ghash) :
    (if (n + 1 : ℤ) % 2 = 0 then (0 : ConcreteBF128Ghash) else x)
    = (if (n : ℤ) % 2 = 0 then (0 : ConcreteBF128Ghash) else x) + x
```

`BF128Ghash.int_neg_mod_two` (lemma, [line 304](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L304))

```lean
lemma int_neg_mod_two (n : ℤ) : (-n) % 2 = n % 2
```

`BF128Ghash.zsmul_neg` (lemma, [line 307](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L307))

```lean
lemma zsmul_neg (n : ℕ) (x : ConcreteBF128Ghash) :
    (if (Int.negSucc n) % 2 = 0 then (0 : ConcreteBF128Ghash) else x)
    = -(if (n + 1 : ℤ) % 2 = 0 then (0 : ConcreteBF128Ghash) else x)
```

`BF128Ghash.natCast` (definition, [line 336](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L336))

```lean
def natCast (n : ℕ) : ConcreteBF128Ghash
```

`BF128Ghash.natCast_eq` (lemma, [line 341](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L341))

```lean
lemma natCast_eq (n : ℕ) : (↑n : ConcreteBF128Ghash) = natCast n
```

`BF128Ghash.natCast_zero` (lemma, [line 343](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L343))

```lean
lemma natCast_zero : natCast 0 = 0
```

`BF128Ghash.natCast_succ` (lemma, [line 345](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L345))

```lean
lemma natCast_succ (n : ℕ) : natCast (n + 1) = natCast n + 1
```

`BF128Ghash.intCast` (definition, [line 357](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L357))

```lean
def intCast (n : ℤ) : ConcreteBF128Ghash
```

`BF128Ghash.intCast_ofNat` (lemma, [line 362](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L362))

```lean
lemma intCast_ofNat (n : ℕ) : intCast (n : ℤ) = natCast n
```

`BF128Ghash.intCast_negSucc` (lemma, [line 366](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L366))

```lean
lemma intCast_negSucc (n : ℕ) : intCast (Int.negSucc n) = -(↑(n + 1) : ConcreteBF128Ghash)
```

`BF128Ghash.square` (definition, [line 384](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L384))

> Squaring in GF(2^128).

```lean
def square (a : ConcreteBF128Ghash) : ConcreteBF128Ghash
```

`BF128Ghash.squareFast` (definition, [line 387](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L387))

> Squaring on the two-limb kernel. Compiled code runs this in place of `square`.

```lean
def squareFast (a : ConcreteBF128Ghash) : ConcreteBF128Ghash
```

`BF128Ghash.ofFast_square` (theorem, [line 391](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L391))

> The kernel squares as the specification does.

```lean
theorem ofFast_square (v : Fast.FastBF128Ghash) :
    ofFast (Fast.FastBF128Ghash.square v) = square (ofFast v)
```

`BF128Ghash.square_eq_squareFast` (theorem, [line 396](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L396))

```lean
theorem square_eq_squareFast : @square = @squareFast
```

`BF128Ghash.powTwoPow` (definition, [line 401](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L401))

> Computes a^(2^k) by repeated squaring.

```lean
def powTwoPow (a : ConcreteBF128Ghash) (k : Nat) : ConcreteBF128Ghash
```

`BF128Ghash.ofFast_powTwoPow` (theorem, [line 407](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L407))

> The kernel's repeated squaring agrees with the specification's.

```lean
theorem ofFast_powTwoPow (v : Fast.FastBF128Ghash) (k : Nat) :
    ofFast (Fast.FastBF128Ghash.powTwoPow v k) = powTwoPow (ofFast v) k
```

`BF128Ghash.powTwoPowFast` (definition, [line 415](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L415))

> Repeated squaring on the two-limb kernel. Compiled code runs this in place of
> `powTwoPow`.

```lean
def powTwoPowFast (a : ConcreteBF128Ghash) (k : Nat) : ConcreteBF128Ghash
```

`BF128Ghash.powTwoPow_eq_powTwoPowFast` (theorem, [line 418](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L418))

```lean
theorem powTwoPow_eq_powTwoPowFast : @powTwoPow = @powTwoPowFast
```

`BF128Ghash.invItohTsujii` (definition, [line 424](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L424))

> Invert using repeated squaring and a fixed addition chain for 127.
> Zero maps to zero; a nonzero element `a` maps to `a^(2^128 - 2)`.

```lean
def invItohTsujii (a : ConcreteBF128Ghash) : ConcreteBF128Ghash
```

`BF128Ghash.invFast` (definition, [line 444](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L444))

> Inversion on the two-limb kernel. Compiled code runs this in place of `invItohTsujii`.

```lean
def invFast (a : ConcreteBF128Ghash) : ConcreteBF128Ghash
```

`BF128Ghash.ofFast_inv` (theorem, [line 448](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L448))

> The kernel inverts as the specification does.

```lean
theorem ofFast_inv (v : Fast.FastBF128Ghash) :
    ofFast (Fast.FastBF128Ghash.inv v) = invItohTsujii (ofFast v)
```

`BF128Ghash.invItohTsujii_eq_invFast` (theorem, [line 467](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L467))

```lean
theorem invItohTsujii_eq_invFast : @invItohTsujii = @invFast
```

`BF128Ghash.inv_zero` (lemma, [line 474](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L474))

```lean
lemma inv_zero : (0 : ConcreteBF128Ghash)⁻¹ = 0
```

`BF128Ghash.instDivConcreteBF128Ghash` (instance, [line 479](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L479))

```lean
instance instDivConcreteBF128Ghash : Div (ConcreteBF128Ghash)
```

`BF128Ghash.instHDivConcreteBF128Ghash` (abbreviation, [line 484](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L484))

> Compatibility name for division inherited from the homogeneous division instance.

```lean
abbrev instHDivConcreteBF128Ghash :
    HDiv ConcreteBF128Ghash ConcreteBF128Ghash ConcreteBF128Ghash
```

`BF128Ghash.div_eq_mul_inv` (lemma, [line 487](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean#L487))

```lean
lemma div_eq_mul_inv (a b : ConcreteBF128Ghash) : a / b = a * b⁻¹
```

## Depends on

- [Correctness of the fast GHASH multiplication kernel](fast/kernel.md)

## Proof depends on

- [Correctness of the fast GHASH squaring](fast/square.md)

## Sources

- [CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Arithmetic.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Binary.BF128Ghash.Arithmetic.json)
