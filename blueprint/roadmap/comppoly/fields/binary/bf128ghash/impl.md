---
catalog: module
lean: BF128Ghash.R_val_eq_ghashTail, BF128Ghash.toPoly_split_256, BF128Ghash.poly_reduce_step, BF128Ghash.fold_step_mod_eq, BF128Ghash.reduce_clMul_correct, BF128Ghash.PolyQuot, BF128Ghash.toQuot, BF128Ghash.toQuot_pow_card, BF128Ghash.toQuot_injective, BF128Ghash.toQuot_add, BF128Ghash.toQuot_zero, BF128Ghash.toQuot_one, BF128Ghash.eq_of_toQuot_eq, BF128Ghash.toQuot_ne_zero, BF128Ghash.toQuot_mul, BF128Ghash.mul_assoc, BF128Ghash.one_mul, BF128Ghash.mul_one, BF128Ghash.left_distrib, BF128Ghash.right_distrib, BF128Ghash.zero_mul, BF128Ghash.mul_zero, BF128Ghash.instSemigroupConcreteBF128Ghash, BF128Ghash.npow, BF128Ghash.toQuot_npowGo, BF128Ghash.npowFast, BF128Ghash.npow_eq_npowFast, BF128Ghash.instRingConcreteBF128Ghash, BF128Ghash.toQuot_square, BF128Ghash.toQuot_powTwoPow, BF128Ghash.target_val, BF128Ghash.itoh_tsujii_step, BF128Ghash.toQuot_invItohTsujii, BF128Ghash.pow_2k, BF128Ghash.inv_itoh_tsujii, BF128Ghash.toQuot_pow_2k, BF128Ghash.toQuot_inv_itoh_tsujii, BF128Ghash.exists_pair_ne, BF128Ghash.mul_inv_cancel, BF128Ghash.mul_comm, BF128Ghash.isField_concrete, BF128Ghash.zpowRec_negSucc, BF128Ghash.instFieldConcreteBF128Ghash, BF128Ghash.instDivisionRingConcreteBF128Ghash, BF128Ghash.inv_def, BF128Ghash.div_def, BF128Ghash.npow_def, BF128Ghash.zpow_def, BF128Ghash.toQuot_inv
statement: formalized
proof: formalized
---

# GHASH Polynomial-Basis Field

`CompPoly.Fields.Binary.BF128Ghash.Impl`, in [CompPoly/Fields/Binary/BF128Ghash/Impl.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean), by Chung Thai Nguyen, Quang Dao, Dimitris Mitsios.

> The nominal carrier stores polynomial-basis coordinates as the two `UInt64` limbs of
> `BF128Ghash.Fast.FastBF128Ghash`: bit `i` of the 128-bit coordinate word `toBitVec` is the
> coefficient of `X^i`. Explicit coordinate maps separate this presentation from other binary
> fields. Addition, multiplication, and the named inversion algorithm are executable, with an
> injective interpretation in `GF(2)[X] / (X^128 + X^7 + X^2 + X + 1)` proving their algebraic
> laws.
> The `Field` instance uses the same executable operations, with binary exponentiation for
> natural and integer powers. These coordinates describe polynomial coefficients; they do not
> introduce a byte or wire-format conversion. Import
> `CompPoly.Fields.Binary.BF128Ghash.Arithmetic` for the nominal carrier and executable
> operations without the quotient or irreducibility certificates.
>
> ## Main Definitions
>
> - `ConcreteBF128Ghash`: Nominal elements with two-limb polynomial coordinates
> - `ofBitVec`, `ConcreteBF128Ghash.toBitVec`: Explicit inverse coordinate maps
> - `npow`: Binary exponentiation; compiled code runs `npowFast` on the limbs
> - `instFieldConcreteBF128Ghash`: The field instance for `ConcreteBF128Ghash`
> - `toQuot`: The canonical map from `ConcreteBF128Ghash` to `AdjoinRoot ghashPoly`
> - `reduce_clMul`: The reduction of the carry-less multiplication
> - `powTwoPow`: Repeated squaring in the nominal field
> - `invItohTsujii`: The Itoh-Tsujii inversion algorithm
> - `toQuot_invItohTsujii`: The lemma that `invItohTsujii` computes `a^(2^128 - 2)`
>
> ## References
> * [NIST-SP-800-38D] Dworkin, M. Recommendation for Block Cipher Modes of Operation:
>   Galois/Counter Mode (GCM) and GMAC. NIST Special Publication 800-38D.
>   https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf

`BF128Ghash.R_val_eq_ghashTail` (lemma, [line 63](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L63))

```lean
lemma R_val_eq_ghashTail : toPoly R_val = ghashTail
```

`BF128Ghash.toPoly_split_256` (lemma, [line 73](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L73))

> Decomposition: x = h * X^128 + l where h and l are the high and low 128-bit parts.

```lean
lemma toPoly_split_256 (x : B256) :
    let h := x.extractLsb 255 128
    let l := x.extractLsb 127 0
    toPoly x = (toPoly h) * X^128 + (toPoly l)
```

`BF128Ghash.poly_reduce_step` (lemma, [line 168](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L168))

> The Algebraic Identity: A * X^128 ≡ A * R (mod P)

```lean
lemma poly_reduce_step (A : Polynomial (ZMod 2)) :
    (A * X^128) % ghashPoly = (A * ghashTail) % ghashPoly
```

`BF128Ghash.fold_step_mod_eq` (lemma, [line 187](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L187))

> One fold preserves the value modulo P.

```lean
lemma fold_step_mod_eq (x : B256) :
    toPoly (fold_step x) % ghashPoly = toPoly x % ghashPoly
```

`BF128Ghash.reduce_clMul_correct` (lemma, [line 204](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L204))

> Main Theorem: reduce_clMul correctly computes modulo P.

```lean
lemma reduce_clMul_correct (prod : B256) :
    toPoly (reduce_clMul prod) = toPoly prod % ghashPoly
```

`BF128Ghash.PolyQuot` (abbreviation, [line 343](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L343))

```lean
abbrev PolyQuot
```

`BF128Ghash.toQuot` (definition, [line 346](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L346))

> Interpret polynomial-basis coordinates in the quotient by the defining polynomial.

```lean
noncomputable def toQuot (a : ConcreteBF128Ghash) : PolyQuot
```

`BF128Ghash.toQuot_pow_card` (lemma, [line 350](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L350))

> Frobenius property: a^(2^128) = a in GF(2^128).

```lean
lemma toQuot_pow_card (a : ConcreteBF128Ghash) : (toQuot a)^(2^128) = toQuot a
```

`BF128Ghash.toQuot_injective` (lemma, [line 356](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L356))

> The quotient interpretation is injective: coordinate polynomials have degree below 128,
> whereas the defining polynomial has degree 128.

```lean
lemma toQuot_injective : Function.Injective toQuot
```

`BF128Ghash.toQuot_add` (lemma, [line 387](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L387))

```lean
lemma toQuot_add (a b : ConcreteBF128Ghash) : toQuot (a + b) = toQuot a + toQuot b
```

`BF128Ghash.toQuot_zero` (lemma, [line 392](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L392))

```lean
lemma toQuot_zero : toQuot 0 = 0
```

`BF128Ghash.toQuot_one` (lemma, [line 395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L395))

```lean
lemma toQuot_one : toQuot 1 = 1
```

`BF128Ghash.eq_of_toQuot_eq` (lemma, [line 399](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L399))

```lean
lemma eq_of_toQuot_eq {a b : ConcreteBF128Ghash} (h : toQuot a = toQuot b) : a = b
```

`BF128Ghash.toQuot_ne_zero` (lemma, [line 402](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L402))

```lean
lemma toQuot_ne_zero (a : ConcreteBF128Ghash) (h_a_ne_zero : a ≠ 0) : toQuot a ≠ 0
```

`BF128Ghash.toQuot_mul` (lemma, [line 409](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L409))

> Interpreting a reduced carry-less product agrees with multiplication in the quotient.

```lean
lemma toQuot_mul (a b : ConcreteBF128Ghash) : toQuot (a * b) = toQuot a * toQuot b
```

`BF128Ghash.mul_assoc` (lemma, [line 422](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L422))

```lean
lemma mul_assoc (a b c : ConcreteBF128Ghash) : a * b * c = a * (b * c)
```

`BF128Ghash.one_mul` (lemma, [line 427](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L427))

```lean
lemma one_mul (a : ConcreteBF128Ghash) : 1 * a = a
```

`BF128Ghash.mul_one` (lemma, [line 432](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L432))

```lean
lemma mul_one (a : ConcreteBF128Ghash) : a * 1 = a
```

`BF128Ghash.left_distrib` (lemma, [line 437](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L437))

```lean
lemma left_distrib (a b c : ConcreteBF128Ghash) : a * (b + c) = a * b + a * c
```

`BF128Ghash.right_distrib` (lemma, [line 442](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L442))

```lean
lemma right_distrib (a b c : ConcreteBF128Ghash) : (a + b) * c = a * c + b * c
```

`BF128Ghash.zero_mul` (lemma, [line 447](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L447))

```lean
lemma zero_mul (a : ConcreteBF128Ghash) : 0 * a = 0
```

`BF128Ghash.mul_zero` (lemma, [line 452](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L452))

```lean
lemma mul_zero (a : ConcreteBF128Ghash) : a * 0 = 0
```

`BF128Ghash.instSemigroupConcreteBF128Ghash` (instance, [line 456](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L456))

```lean
instance instSemigroupConcreteBF128Ghash : Semigroup ConcreteBF128Ghash
```

`BF128Ghash.npow` (definition, [line 460](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L460))

> Binary exponentiation, `a ^ n`. Compiled code runs `npowFast` instead.

```lean
def npow (a : ConcreteBF128Ghash) (n : ℕ) : ConcreteBF128Ghash
```

`BF128Ghash.toQuot_npowGo` (theorem, [line 473](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L473))

> The kernel's binary exponentiation computes `acc * base ^ n`.

```lean
theorem toQuot_npowGo (acc base : Fast.FastBF128Ghash) (n : ℕ) :
    toQuot (ofFast (Fast.FastBF128Ghash.npowGo acc base n)) =
      toQuot (ofFast acc) * toQuot (ofFast base) ^ n
```

`BF128Ghash.npowFast` (definition, [line 497](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L497))

> Binary exponentiation on the two-limb kernel. Compiled code runs this in place of
> `npow`.

```lean
def npowFast (a : ConcreteBF128Ghash) (n : ℕ) : ConcreteBF128Ghash
```

`BF128Ghash.npow_eq_npowFast` (theorem, [line 500](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L500))

```lean
theorem npow_eq_npowFast : @npow = @npowFast
```

`BF128Ghash.instRingConcreteBF128Ghash` (instance, [line 506](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L506))

```lean
instance instRingConcreteBF128Ghash : Ring ConcreteBF128Ghash
```

`BF128Ghash.toQuot_square` (lemma, [line 528](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L528))

```lean
lemma toQuot_square (a : ConcreteBF128Ghash) : toQuot (square a) = (toQuot a)^2
```

`BF128Ghash.toQuot_powTwoPow` (lemma, [line 532](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L532))

```lean
lemma toQuot_powTwoPow (a : ConcreteBF128Ghash) (k : Nat) :
    toQuot (powTwoPow a k) = (toQuot a)^(2^k)
```

`BF128Ghash.target_val` (definition, [line 543](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L543))

> The target value for step k: a^(2^k - 1)

```lean
noncomputable def target_val (a : PolyQuot) (k : ℕ) : PolyQuot
```

`BF128Ghash.itoh_tsujii_step` (lemma, [line 548](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L548))

> Fundamental Itoh-Tsujii Step Lemma:
> If `x = a^(2^n - 1)` and `y = a^(2^m - 1)`, then `(x^(2^m)) * y = a^(2^(n+m) - 1)`.
> This corresponds to the code `(powTwoPow u_n m) * u_m`.

```lean
lemma itoh_tsujii_step {a x y : PolyQuot} {n m : ℕ}
    (hn : n > 0) (hm : m > 0) (hx : x = target_val a n) (hy : y = target_val a m) :
    x^(2^m) * y = target_val a (n + m)
```

`BF128Ghash.toQuot_invItohTsujii` (lemma, [line 592](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L592))

```lean
lemma toQuot_invItohTsujii (a : ConcreteBF128Ghash) (h_ne : a ≠ 0) :
    toQuot (invItohTsujii a) = (toQuot a)^(2^128 - 2)
```

`BF128Ghash.pow_2k` (alias, [line 659](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L659))

```lean
alias pow_2k
```

`BF128Ghash.inv_itoh_tsujii` (alias, [line 660](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L660))

```lean
alias inv_itoh_tsujii
```

`BF128Ghash.toQuot_pow_2k` (alias, [line 661](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L661))

```lean
alias toQuot_pow_2k
```

`BF128Ghash.toQuot_inv_itoh_tsujii` (alias, [line 662](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L662))

```lean
alias toQuot_inv_itoh_tsujii
```

`BF128Ghash.exists_pair_ne` (lemma, [line 668](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L668))

```lean
lemma exists_pair_ne : ∃ x y : ConcreteBF128Ghash, x ≠ y
```

`BF128Ghash.mul_inv_cancel` (lemma, [line 671](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L671))

```lean
lemma mul_inv_cancel (a : ConcreteBF128Ghash) (h : a ≠ 0) : a * a⁻¹ = 1
```

`BF128Ghash.mul_comm` (lemma, [line 689](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L689))

```lean
lemma mul_comm (a b : ConcreteBF128Ghash) : a * b = b * a
```

> ### Field instance
>
> The field structure retains the explicit arithmetic, including the total inversion chain.
> Both natural and integer powers use binary exponentiation.

`BF128Ghash.isField_concrete` (theorem, [line 700](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L700))

```lean
theorem isField_concrete : IsField ConcreteBF128Ghash
```

`BF128Ghash.zpowRec_negSucc` (theorem, [line 708](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L708))

> `zpowRec` at a negative exponent, for any `Inv`. The field instance proves `zpow_neg'` with
> this lemma: with `rfl`, the kernel check of that field does not finish in reasonable time. This
> lemma's own `rfl` proof never meets `invItohTsujii`.

```lean
theorem zpowRec_negSucc {G : Type*} [One G] [Mul G] [Inv G] (f : ℕ → G → G) (n : ℕ)
    (a : G) : zpowRec f (Int.negSucc n) a = (f n.succ a)⁻¹
```

`BF128Ghash.instFieldConcreteBF128Ghash` (instance, [line 712](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L712))

> The GHASH field with executable inversion, division, and binary exponentiation.

```lean
instance instFieldConcreteBF128Ghash : Field ConcreteBF128Ghash
```

`BF128Ghash.instDivisionRingConcreteBF128Ghash` (abbreviation, [line 729](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L729))

> Compatibility name for the division ring inherited from the field.

```lean
abbrev instDivisionRingConcreteBF128Ghash : DivisionRing ConcreteBF128Ghash
```

`BF128Ghash.inv_def` (theorem, [line 733](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L733))

> Inversion is the total Itoh-Tsujii algorithm, including at zero.

```lean
theorem inv_def (a : ConcreteBF128Ghash) : a⁻¹ = invItohTsujii a
```

`BF128Ghash.div_def` (theorem, [line 736](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L736))

> Division multiplies by the total Itoh-Tsujii inverse of the denominator.

```lean
theorem div_def (a b : ConcreteBF128Ghash) : a / b = a * invItohTsujii b
```

`BF128Ghash.npow_def` (theorem, [line 739](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L739))

> Natural powers use binary exponentiation.

```lean
theorem npow_def (a : ConcreteBF128Ghash) (n : ℕ) : a ^ n = npowBinRec n a
```

`BF128Ghash.zpow_def` (theorem, [line 742](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L742))

> Integer powers use binary exponentiation and invert the result for negative exponents.

```lean
theorem zpow_def (a : ConcreteBF128Ghash) (n : ℤ) :
    a ^ n = zpowRec npowBinRecAuto n a
```

`BF128Ghash.toQuot_inv` (theorem, [line 746](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean#L746))

> The quotient interpretation preserves inversion, including at zero.

```lean
theorem toQuot_inv (a : ConcreteBF128Ghash) : toQuot a⁻¹ = (toQuot a)⁻¹
```

## Depends on

- [GHASH polynomial-basis arithmetic](arithmetic.md)
- [BinaryField128Ghash](basic.md)

## Sources

- [CompPoly/Fields/Binary/BF128Ghash/Impl.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Impl.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Binary.BF128Ghash.Impl.json)
