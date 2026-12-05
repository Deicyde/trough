---
catalog: module
lean: ENat.le_floor_NNReal_iff, ENNReal.mul_inv_rev_ENNReal, ENNReal.coe_le_of_NNRat, ENNReal.coe_NNRat_coe_NNReal, ENNReal.coe_div_of_NNRat, ENNReal.coe_Nat_coe_NNRat, ENNReal.coe_NNRat_eq_coe_NNRat, Nat.max_eq_add_sub, Nat.sub_add_eq_sub_sub_rev, Nat.cast_gt_Real_one, Nat.sub_div_two_add_one_le, Nat.lt_add_of_pos_right_of_le, Nat.cast_div_le_div_cast_NNReal, Nat.two_mul_lt_iff_le_half_of_sub_one, Nat.dvd_of_pow_sub_one_dvd_pow_sub_one, Nat.getBit, Nat.testBit_true_eq_getBit_eq_1, Nat.testBit_eq_getBit, Nat.testBit_false_eq_getBit_eq_0, Nat.popCount, Nat.getBit_lt_2, Nat.getBit_eq_testBit, Nat.getBit_zero_eq_zero, Nat.getBit_eq_zero_or_one, Nat.getBit_zero_eq_self, Nat.getBit_zero_of_two_mul, Nat.getLowBits, Nat.getLowBits_zero_eq_zero, Nat.getLowBits_eq_mod_two_pow, Nat.getLowBits_lt_two_pow, Nat.getLowBits_le_self, Nat.and_eq_zero_iff, Nat.eq_iff_eq_all_getBits, Nat.shiftRight_and_one_distrib, Nat.and_eq_zero_iff_and_each_getBit_eq_zero, Nat.ge_two_pow_of_getBit_1, Nat.exists_ge_and_getBit_1_of_ge_two_pow, Nat.getBit_1_of_ge_two_pow_and_lt_two_pow_succ, Nat.getBit_two_pow, Nat.and_two_pow_eq_zero_of_getBit_0, Nat.and_two_pow_eq_two_pow_of_getBit_1, Nat.and_two_pow_eq_two_pow_of_getBit_eq_one, Nat.and_one_eq_of_eq, Nat.eq_zero_or_eq_one_of_lt_two, Nat.div_2_form, Nat.and_by_split_lowBits, Nat.xor_by_split_lowBits, Nat.or_by_split_lowBits, Nat.sum_eq_xor_plus_twice_and, Nat.add_shiftRight_distrib, Nat.sum_of_and_eq_zero_is_xor, Nat.xor_of_and_eq_zero_is_or, Nat.sum_of_and_eq_zero_is_or, Nat.xor_eq_sub_iff_submask, Nat.getBit_of_add_distrib, Nat.add_two_pow_of_getBit_eq_zero_lt_two_pow, Nat.getBit_of_multiple_of_power_of_two, Nat.getBit_of_shiftLeft, Nat.getBit_of_shiftRight, Nat.getBit_of_or, Nat.getBit_of_xor, Nat.getBit_of_and, Nat.getBit_of_two_pow_sub_one, Nat.getBit_of_sub_two_pow_of_bit_1, Nat.getBit_of_lowBits, Nat.getBit_eq_succ_getBit_of_mul_two, Nat.getBit_eq_succ_getBit_of_mul_two_add_one, Nat.getBit_eq_pred_getBit_of_div_two, Nat.getBit_repr, Nat.getBit_repr_univ, Nat.getBit_injective, Nat.getBit_repr_unique, Nat.getLowBits_succ, Nat.getHighBits_no_shl, Nat.getHighBits, Nat.and_highBits_lowBits_eq_zero, Nat.num_eq_highBits_add_lowBits, Nat.num_eq_highBits_xor_lowBits, Nat.getBit_of_highBits, Nat.getBit_of_highBits_no_shl, Nat.getBit_of_lt_two_pow, Nat.exist_bit_diff_if_diff, Nat.binaryFinMapToNat, Nat.getBit_of_binaryFinMapToNat, Nat.getMiddleBits, Nat.getBit_of_middleBits, Nat.getMiddleBits_lt_two_pow, Nat.getMiddleBits_eq_mod, Nat.and_shl_eq_zero_of_lt_two_pow, Nat.joinBits, Nat.getBit_joinBits, Nat.getLowBits_joinBits, Nat.getHighBits_no_shl_joinBits
statement: formalized
proof: formalized
---

# Bit operations on natural numbers

`CompPoly.Data.Nat.Bitwise`, in [CompPoly/Data/Nat/Bitwise.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean), by Chung Thai Nguyen, Quang Dao.

> Naming convention:
> - ..._getBit_1 or _eq_one : the value of getBit is 1 at the specified bit(s)
> - getBit_of_... : the value of getBit is the value of the specified bit(s), under some preconditions

`ENat.le_floor_NNReal_iff` (lemma, [line 40](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L40))

```lean
lemma ENat.le_floor_NNReal_iff (x : ENat) (y : ℝ≥0) (hx_ne_top : x ≠ ⊤) :
    (x : ENat) ≤ ((Nat.floor y) : ENat) ↔ x.toNat ≤ Nat.floor y
```

`ENNReal.mul_inv_rev_ENNReal` (theorem, [line 58](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L58))

```lean
theorem ENNReal.mul_inv_rev_ENNReal {a b : ℕ} (ha : a ≠ 0) :
    ((a : ENNReal)⁻¹ * (b : ENNReal)⁻¹) = ((a : ENNReal) * (b : ENNReal))⁻¹
```

`ENNReal.coe_le_of_NNRat` (lemma, [line 64](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L64))

```lean
lemma ENNReal.coe_le_of_NNRat {a b : ℚ≥0} : ((a : ENNReal)) ≤ (b) ↔ a ≤ b
```

`ENNReal.coe_NNRat_coe_NNReal` (lemma, [line 67](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L67))

```lean
lemma ENNReal.coe_NNRat_coe_NNReal (x : ℚ≥0) : (x : ENNReal) = ((x : ℝ≥0) : ENNReal)
```

`ENNReal.coe_div_of_NNRat` (lemma, [line 70](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L70))

```lean
lemma ENNReal.coe_div_of_NNRat {a b : ℚ≥0} (hb : b ≠ 0) :
    ((a : ENNReal) / (b : ENNReal)) = (((a / b) : ℚ≥0) : ENNReal)
```

`ENNReal.coe_Nat_coe_NNRat` (lemma, [line 78](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L78))

```lean
lemma ENNReal.coe_Nat_coe_NNRat (x : ℕ) : (x : ENNReal) = ((x : ℚ≥0) : ENNReal)
```

`ENNReal.coe_NNRat_eq_coe_NNRat` (lemma, [line 81](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L81))

```lean
lemma ENNReal.coe_NNRat_eq_coe_NNRat (x y : ℚ≥0) : (x : ENNReal) = (y : ENNReal) ↔ x = y
```

`Nat.max_eq_add_sub` (theorem, [line 96](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L96))

```lean
theorem max_eq_add_sub {m n : Nat} : Nat.max m n = m + (n - m)
```

`Nat.sub_add_eq_sub_sub_rev` (theorem, [line 101](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L101))

```lean
theorem sub_add_eq_sub_sub_rev (a b c : Nat) (h1 : c ≤ b) (h2 : b ≤ a) :
    a - b + c = a - (b - c)
```

`Nat.cast_gt_Real_one` (lemma, [line 109](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L109))

```lean
lemma cast_gt_Real_one (a : ℕ) (ha : a > 1) : (a : ℝ) > 1
```

`Nat.sub_div_two_add_one_le` (lemma, [line 115](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L115))

```lean
lemma sub_div_two_add_one_le (n k : ℕ) [NeZero n] [NeZero k] (hkn : k ≤ n) :
    (n - k) / 2 + 1 ≤ n
```

`Nat.lt_add_of_pos_right_of_le` (lemma, [line 128](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L128))

```lean
lemma lt_add_of_pos_right_of_le (a b c : ℕ) [NeZero c] (h : a ≤ b) : a < b + c
```

`Nat.cast_div_le_div_cast_NNReal` (lemma, [line 133](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L133))

```lean
lemma cast_div_le_div_cast_NNReal (x y : ℕ) :
    ((x / y : ℕ) : ℝ≥0) ≤ (x : ℝ≥0) / (y : ℝ≥0)
```

`Nat.two_mul_lt_iff_le_half_of_sub_one` (theorem, [line 144](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L144))

```lean
theorem two_mul_lt_iff_le_half_of_sub_one (a b : ℕ) (h_b_pos : b > 0) :
    2 * a < b ↔ a ≤ (b - 1) / 2
```

`Nat.dvd_of_pow_sub_one_dvd_pow_sub_one` (lemma, [line 162](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L162))

> **Reverse Divisibility of Powers:**
> If `q > 1` and `q^d - 1` divides `q^n - 1`, then `d` must divide `n`.
> (This corresponds to the fact that cyclic subgroups are unique).

```lean
lemma dvd_of_pow_sub_one_dvd_pow_sub_one {q n d : ℕ} (hq : 1 < q)
    (h_dvd : q ^ d - 1 ∣ q ^ n - 1) : d ∣ n
```

`Nat.getBit` (definition, [line 186](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L186))

> Returns the `k`-th least significant bit of a natural number `n` as a natural number (in `{0, 1}`).
>
> We decompose each number `j < 2^ℓ` into its binary representation : `j = Σ k ∈ Fin ℓ, jₖ * 2ᵏ`

```lean
def getBit (k n : Nat) : Nat
```

`Nat.testBit_true_eq_getBit_eq_1` (lemma, [line 188](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L188))

```lean
lemma testBit_true_eq_getBit_eq_1 (k n : Nat) : n.testBit k = ((Nat.getBit k n) = 1)
```

`Nat.testBit_eq_getBit` (lemma, [line 193](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L193))

```lean
lemma testBit_eq_getBit (k n : Nat) : (n.testBit k : Bool) = ((Nat.getBit k n) = 1)
```

`Nat.testBit_false_eq_getBit_eq_0` (lemma, [line 196](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L196))

```lean
lemma testBit_false_eq_getBit_eq_0 (k n : Nat) :
    (n.testBit k = false) = ((Nat.getBit k n) = 0)
```

`Nat.popCount` (definition, [line 203](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L203))

```lean
def popCount (n : Nat)
```

`Nat.getBit_lt_2` (lemma, [line 207](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L207))

```lean
lemma getBit_lt_2 {k n : Nat} : getBit k n < 2
```

`Nat.getBit_eq_testBit` (lemma, [line 212](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L212))

```lean
lemma getBit_eq_testBit (k n : Nat) : getBit k n = if n.testBit k then 1 else 0
```

`Nat.getBit_zero_eq_zero` (lemma, [line 224](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L224))

```lean
lemma getBit_zero_eq_zero {k : Nat} : getBit k 0 = 0
```

`Nat.getBit_eq_zero_or_one` (lemma, [line 229](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L229))

```lean
lemma getBit_eq_zero_or_one {k n : Nat} :
    getBit k n = 0 ∨ getBit k n = 1
```

`Nat.getBit_zero_eq_self` (lemma, [line 235](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L235))

```lean
lemma getBit_zero_eq_self {n : ℕ} (h_n : n < 2) : getBit 0 n = n
```

`Nat.getBit_zero_of_two_mul` (lemma, [line 241](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L241))

```lean
lemma getBit_zero_of_two_mul {n : ℕ} : getBit 0 (2*n) = 0
```

`Nat.getLowBits` (definition, [line 246](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L246))

> Get the `numLowBits` least significant bits of `n`.

```lean
def getLowBits (numLowBits : ℕ) (n : ℕ)
```

`Nat.getLowBits_zero_eq_zero` (lemma, [line 248](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L248))

```lean
lemma getLowBits_zero_eq_zero {n : ℕ} : getLowBits 0 n = 0
```

`Nat.getLowBits_eq_mod_two_pow` (lemma, [line 252](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L252))

```lean
lemma getLowBits_eq_mod_two_pow {numLowBits : ℕ} (n : ℕ) :
    getLowBits numLowBits n = n % (2 ^ numLowBits)
```

`Nat.getLowBits_lt_two_pow` (lemma, [line 258](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L258))

```lean
lemma getLowBits_lt_two_pow {n : ℕ} (numLowBits : ℕ) :
    getLowBits numLowBits n < 2 ^ numLowBits
```

`Nat.getLowBits_le_self` (lemma, [line 263](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L263))

```lean
lemma getLowBits_le_self {n : ℕ} (numLowBits : ℕ) : getLowBits numLowBits n ≤ n
```

`Nat.and_eq_zero_iff` (lemma, [line 267](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L267))

```lean
lemma and_eq_zero_iff {n m : ℕ} : n &&& m = 0 ↔ ∀ k, (n >>> k) &&& (m >>> k) = 0
```

`Nat.eq_iff_eq_all_getBits` (lemma, [line 278](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L278))

```lean
lemma eq_iff_eq_all_getBits {n m : ℕ} : n = m ↔ ∀ k, getBit k n = getBit k m
```

`Nat.shiftRight_and_one_distrib` (lemma, [line 290](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L290))

```lean
lemma shiftRight_and_one_distrib {n m k : ℕ} :
    Nat.getBit k (n &&& m) = Nat.getBit k n &&& Nat.getBit k m
```

`Nat.and_eq_zero_iff_and_each_getBit_eq_zero` (lemma, [line 301](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L301))

```lean
lemma and_eq_zero_iff_and_each_getBit_eq_zero {n m : ℕ} :
    n &&& m = 0 ↔ ∀ k, Nat.getBit k n &&& Nat.getBit k m = 0
```

`Nat.ge_two_pow_of_getBit_1` (lemma, [line 320](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L320))

```lean
lemma ge_two_pow_of_getBit_1 {n i : ℕ} (h_getBit : Nat.getBit i n = 1) : n ≥ 2^i
```

`Nat.exists_ge_and_getBit_1_of_ge_two_pow` (lemma, [line 327](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L327))

```lean
lemma exists_ge_and_getBit_1_of_ge_two_pow {n x : Nat} (p : x ≥ 2 ^ n) :
    ∃ (i : Nat), i ≥ n ∧ Nat.getBit i x = 1
```

`Nat.getBit_1_of_ge_two_pow_and_lt_two_pow_succ` (lemma, [line 333](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L333))

```lean
lemma getBit_1_of_ge_two_pow_and_lt_two_pow_succ {x i : ℕ}
    (h_ge_two_pow : x ≥ 2 ^ i) (h_lt_two_pow_succ : x < 2 ^ (i + 1)) : Nat.getBit i x = 1
```

`Nat.getBit_two_pow` (lemma, [line 349](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L349))

```lean
lemma getBit_two_pow {i k : ℕ} : (getBit k (2^i) = if i == k then 1 else 0)
```

`Nat.and_two_pow_eq_zero_of_getBit_0` (lemma, [line 400](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L400))

```lean
lemma and_two_pow_eq_zero_of_getBit_0 {n i : ℕ} (h_getBit : getBit i n = 0) :
    n &&& (2 ^ i) = 0
```

`Nat.and_two_pow_eq_two_pow_of_getBit_1` (lemma, [line 416](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L416))

```lean
lemma and_two_pow_eq_two_pow_of_getBit_1 {n i : ℕ} (h_getBit: getBit i n = 1) :
    n &&& (2 ^ i) = 2 ^ i
```

`Nat.and_two_pow_eq_two_pow_of_getBit_eq_one` (lemma, [line 425](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L425))

```lean
lemma and_two_pow_eq_two_pow_of_getBit_eq_one {n i : ℕ} (h_getBit: getBit i n = 1) :
    n &&& (2 ^ i) = 2 ^ i
```

`Nat.and_one_eq_of_eq` (lemma, [line 445](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L445))

```lean
lemma and_one_eq_of_eq {a b : ℕ} : a = b → a &&& 1 = b &&& 1
```

`Nat.eq_zero_or_eq_one_of_lt_two` (lemma, [line 449](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L449))

```lean
lemma eq_zero_or_eq_one_of_lt_two {n : ℕ} (h_lt : n < 2) : n = 0 ∨ n = 1
```

`Nat.div_2_form` (lemma, [line 454](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L454))

```lean
lemma div_2_form {nD2 b : ℕ} (h_b : b < 2) :
    (nD2 * 2 + b) / 2 = nD2
```

`Nat.and_by_split_lowBits` (lemma, [line 458](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L458))

```lean
lemma and_by_split_lowBits {n m n1 m1 bn bm : ℕ} (h_bn : bn < 2) (h_bm : bm < 2)
    (h_n : n = n1 * 2 + bn) (h_m : m = m1 * 2 + bm) :
    n &&& m = (n1 &&& m1) * 2 + (bn &&& bm)
```

`Nat.xor_by_split_lowBits` (lemma, [line 487](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L487))

```lean
lemma xor_by_split_lowBits {n m n1 m1 bn bm : ℕ} (h_bn : bn < 2) (h_bm : bm < 2)
    (h_n : n = n1 * 2 + bn) (h_m : m = m1 * 2 + bm) :
    n ^^^ m = (n1 ^^^ m1) * 2 + (bn ^^^ bm)
```

`Nat.or_by_split_lowBits` (lemma, [line 518](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L518))

```lean
lemma or_by_split_lowBits {n m n1 m1 bn bm : ℕ} (h_bn : bn < 2) (h_bm : bm < 2)
    (h_n : n = n1 * 2 + bn) (h_m : m = m1 * 2 + bm) :
    n ||| m = (n1 ||| m1) * 2 + (bn ||| bm)
```

`Nat.sum_eq_xor_plus_twice_and` (lemma, [line 549](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L549))

```lean
lemma sum_eq_xor_plus_twice_and (n : Nat) : ∀ m : ℕ, n + m = (n ^^^ m) + 2 * (n &&& m)
```

`Nat.add_shiftRight_distrib` (lemma, [line 685](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L685))

```lean
lemma add_shiftRight_distrib {n m k : ℕ} (h_and_zero : n &&& m = 0) :
    (n + m) >>> k = (n >>> k) + (m >>> k)
```

`Nat.sum_of_and_eq_zero_is_xor` (lemma, [line 695](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L695))

```lean
lemma sum_of_and_eq_zero_is_xor {n m : ℕ} (h_n_AND_m : n &&& m = 0) : n + m = n ^^^ m
```

`Nat.xor_of_and_eq_zero_is_or` (lemma, [line 699](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L699))

```lean
lemma xor_of_and_eq_zero_is_or {n m : ℕ} (h_n_AND_m : n &&& m = 0) : n ^^^ m = n ||| m
```

`Nat.sum_of_and_eq_zero_is_or` (lemma, [line 725](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L725))

```lean
lemma sum_of_and_eq_zero_is_or {n m : ℕ} (h_n_AND_m : n &&& m = 0) : n + m = n ||| m
```

`Nat.xor_eq_sub_iff_submask` (lemma, [line 729](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L729))

```lean
lemma xor_eq_sub_iff_submask {n m : ℕ} (h: m ≤ n) : n ^^^ m = n - m ↔ n &&& m = m
```

`Nat.getBit_of_add_distrib` (lemma, [line 758](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L758))

```lean
lemma getBit_of_add_distrib {n m k : ℕ}
    (h_n_AND_m : n &&& m = 0) : getBit k (n + m) = getBit k n + getBit k m
```

`Nat.add_two_pow_of_getBit_eq_zero_lt_two_pow` (lemma, [line 775](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L775))

```lean
lemma add_two_pow_of_getBit_eq_zero_lt_two_pow {n m i : ℕ} (h_n: n < 2^m) (h_i: i < m)
    (h_getBit_at_i_eq_zero: getBit i n = 0) :
    n + 2^i < 2^m
```

`Nat.getBit_of_multiple_of_power_of_two` (lemma, [line 787](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L787))

```lean
lemma getBit_of_multiple_of_power_of_two {n p : ℕ} : ∀ k,
    getBit (k) (2^p * n) = if k < p then 0 else getBit (k-p) n
```

`Nat.getBit_of_shiftLeft` (lemma, [line 817](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L817))

```lean
lemma getBit_of_shiftLeft {n p : ℕ} :
    ∀ k, getBit (k) (n <<< p) = if k < p then 0 else getBit (k - p) n
```

`Nat.getBit_of_shiftRight` (lemma, [line 824](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L824))

```lean
lemma getBit_of_shiftRight {n p : ℕ} :
    ∀ k, getBit k (n >>> p) = getBit (k+p) n
```

`Nat.getBit_of_or` (lemma, [line 831](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L831))

```lean
lemma getBit_of_or {n m k: ℕ} : getBit k (n ||| m) = getBit k n ||| getBit k m
```

`Nat.getBit_of_xor` (lemma, [line 837](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L837))

```lean
lemma getBit_of_xor {n m k: ℕ} : getBit k (n ^^^ m) = getBit k n ^^^ getBit k m
```

`Nat.getBit_of_and` (lemma, [line 843](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L843))

```lean
lemma getBit_of_and {n m k: ℕ} : getBit k (n &&& m) = getBit k n &&& getBit k m
```

`Nat.getBit_of_two_pow_sub_one` (lemma, [line 850](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L850))

```lean
lemma getBit_of_two_pow_sub_one {i k: ℕ} :
    getBit k (2^i - 1) = if k < i then 1 else 0
```

`Nat.getBit_of_sub_two_pow_of_bit_1` (lemma, [line 864](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L864))

```lean
lemma getBit_of_sub_two_pow_of_bit_1 {n i j: ℕ} (h_getBit_eq_1: getBit i n = 1) :
    getBit j (n - 2^i) = (if j = i then 0 else getBit j n)
```

`Nat.getBit_of_lowBits` (lemma, [line 886](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L886))

```lean
lemma getBit_of_lowBits {n: ℕ} (numLowBits : ℕ) : ∀ k, getBit k (getLowBits numLowBits n) =
    if k < numLowBits then getBit k n else 0
```

`Nat.getBit_eq_succ_getBit_of_mul_two` (lemma, [line 913](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L913))

```lean
lemma getBit_eq_succ_getBit_of_mul_two {n k : ℕ} : getBit (k+1) (2*n) = getBit k n
```

`Nat.getBit_eq_succ_getBit_of_mul_two_add_one` (lemma, [line 919](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L919))

```lean
lemma getBit_eq_succ_getBit_of_mul_two_add_one {n k : ℕ} : getBit (k+1) (2*n + 1) = getBit k n
```

`Nat.getBit_eq_pred_getBit_of_div_two` (lemma, [line 925](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L925))

```lean
lemma getBit_eq_pred_getBit_of_div_two {n k : ℕ} (h_k: k > 0) :
    getBit k (n) = getBit (k-1) (n/2)
```

`Nat.getBit_repr` (theorem, [line 932](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L932))

```lean
theorem getBit_repr {ℓ : Nat} :
    ∀ j, j < 2^ℓ → j = ∑ k ∈ Finset.Icc 0 (ℓ-1), (getBit k j) * 2^k
```

`Nat.getBit_repr_univ` (theorem, [line 1057](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1057))

```lean
theorem getBit_repr_univ {ℓ : Nat} :
    ∀ j, j < 2^ℓ → j = ∑ k ∈ Finset.univ (α:=Fin ℓ), (getBit k j) * 2^k.val
```

`Nat.getBit_injective` (theorem, [line 1084](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1084))

> Two natural numbers with identical bits at every position are equal.

```lean
theorem getBit_injective (a b : ℕ) (h : ∀ k, getBit k a = getBit k b) : a = b
```

`Nat.getBit_repr_unique` (theorem, [line 1094](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1094))

> The binary representation of a number via `getBit` is unique: any sequence of
> 0/1 coefficients that sums to `j` must agree with `getBit` at each position.

```lean
theorem getBit_repr_unique {ℓ : ℕ} {j : ℕ} (h_j : j < 2 ^ ℓ)
    (c : ℕ → ℕ) (h_bin : ∀ k, k < ℓ → c k = 0 ∨ c k = 1)
    (h_sum : j = ∑ k ∈ Finset.Icc 0 (ℓ - 1), c k * 2 ^ k) :
    ∀ k, k < ℓ → c k = getBit k j
```

`Nat.getLowBits_succ` (lemma, [line 1155](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1155))

```lean
lemma getLowBits_succ {n: ℕ} (numLowBits: ℕ) :
    getLowBits (numLowBits + 1) n = getLowBits numLowBits n
    + (getBit numLowBits n) <<< numLowBits
```

`Nat.getHighBits_no_shl` (definition, [line 1223](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1223))

> This takes a argument for the number of lowBitss to remove from the number

```lean
def getHighBits_no_shl (numLowBits : ℕ) (n : ℕ) : ℕ
```

`Nat.getHighBits` (definition, [line 1225](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1225))

```lean
def getHighBits (numLowBits : ℕ) (n : ℕ) : ℕ
```

`Nat.and_highBits_lowBits_eq_zero` (theorem, [line 1228](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1228))

```lean
theorem and_highBits_lowBits_eq_zero {n : ℕ} (numLowBits : ℕ) :
    getHighBits numLowBits n &&& getLowBits numLowBits n = 0
```

`Nat.num_eq_highBits_add_lowBits` (lemma, [line 1252](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1252))

```lean
lemma num_eq_highBits_add_lowBits {n: ℕ} (numLowBits: ℕ) :
    n = getHighBits numLowBits n + getLowBits numLowBits n
```

`Nat.num_eq_highBits_xor_lowBits` (lemma, [line 1279](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1279))

```lean
lemma num_eq_highBits_xor_lowBits {n: ℕ} (numLowBits: ℕ) :
    n = getHighBits numLowBits n ^^^ getLowBits numLowBits n
```

`Nat.getBit_of_highBits` (lemma, [line 1285](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1285))

```lean
lemma getBit_of_highBits {n: ℕ} (numLowBits : ℕ) :
    ∀ k, getBit k (getHighBits numLowBits n) = if k < numLowBits then 0 else getBit (k) (n)
```

`Nat.getBit_of_highBits_no_shl` (lemma, [line 1297](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1297))

```lean
lemma getBit_of_highBits_no_shl {n: ℕ} (numLowBits : ℕ) :
    ∀ k, getBit k (getHighBits_no_shl numLowBits n) = getBit (k + numLowBits) (n)
```

`Nat.getBit_of_lt_two_pow` (lemma, [line 1303](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1303))

```lean
lemma getBit_of_lt_two_pow {n: ℕ} (a: Fin (2^n)) (k: ℕ) :
    getBit k a = if k < n then getBit k a else 0
```

`Nat.exist_bit_diff_if_diff` (lemma, [line 1317](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1317))

```lean
lemma exist_bit_diff_if_diff {n: ℕ} (a: Fin (2^n)) (b: Fin (2^n)) (h_a_ne_b: a ≠ b) :
    ∃ k: Fin n, getBit k a ≠ getBit k b
```

`Nat.binaryFinMapToNat` (definition, [line 1339](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1339))

```lean
def binaryFinMapToNat {n : ℕ} (m : Fin n → ℕ) (h_binary : ∀ j: Fin n, m j ≤ 1) : Fin (2^n)
```

`Nat.getBit_of_binaryFinMapToNat` (lemma, [line 1366](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1366))

```lean
lemma getBit_of_binaryFinMapToNat {n : ℕ} (m : Fin n → ℕ) (h_binary: ∀ j: Fin n, m j ≤ 1) :
    ∀ k: ℕ, Nat.getBit k (binaryFinMapToNat m h_binary).val
      = if h_k: k < n then m ⟨k, by omega⟩ else 0
```

`Nat.getMiddleBits` (definition, [line 1455](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1455))

> Middle bits: take `len` bits starting at `offset` from `n`.

```lean
def getMiddleBits (offset len n : ℕ) : ℕ
```

`Nat.getBit_of_middleBits` (lemma, [line 1459](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1459))

> Bit-level characterization of middle bits.

```lean
lemma getBit_of_middleBits {n offset len k : ℕ} :
    getBit k (getMiddleBits offset len n) = if k < len then getBit (k + offset) n else 0
```

`Nat.getMiddleBits_lt_two_pow` (lemma, [line 1466](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1466))

> Middle bits are strictly less than `2^len`.

```lean
lemma getMiddleBits_lt_two_pow {n offset len : ℕ} :
    getMiddleBits offset len n < 2 ^ len
```

`Nat.getMiddleBits_eq_mod` (lemma, [line 1472](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1472))

> Middle bits as a modulus form.

```lean
lemma getMiddleBits_eq_mod {n offset len : ℕ} :
    getMiddleBits offset len n = (n >>> offset) % (2 ^ len)
```

`Nat.and_shl_eq_zero_of_lt_two_pow` (lemma, [line 1477](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1477))

```lean
lemma and_shl_eq_zero_of_lt_two_pow {a n b : ℕ} (hb : b < 2 ^ n) : (a <<< n) &&& b = 0
```

`Nat.joinBits` (definition, [line 1487](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1487))

> Concatenate high (length m) and low (length n) using shifts.

```lean
def joinBits {n m : ℕ} (low : Fin (2 ^ n)) (high : Fin (2 ^ m)) : Fin (2 ^ (m+n))
```

`Nat.getBit_joinBits` (lemma, [line 1503](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1503))

> Bit characterization: below cut use low, above cut use high.

```lean
lemma getBit_joinBits {n m k : ℕ} (low : Fin (2 ^ n)) (high : Fin (2 ^ m)) :
    getBit k (joinBits low high).val = if k < n then getBit k low.val
      else getBit (k - n) high.val
```

`Nat.getLowBits_joinBits` (lemma, [line 1516](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1516))

> Low n bits of joinBits are exactly low.

```lean
lemma getLowBits_joinBits {n m : ℕ} (low : Fin (2 ^ n)) (high : Fin (2 ^ m)) :
    getLowBits n (joinBits low high).val = low.val
```

`Nat.getHighBits_no_shl_joinBits` (lemma, [line 1528](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean#L1528))

> Dropping low n bits by shifting right recovers high.

```lean
lemma getHighBits_no_shl_joinBits {n m : ℕ} (low : Fin (2 ^ n)) (high : Fin (2 ^ m)) :
    getHighBits_no_shl n (joinBits low high).val = high.val
```

## Depends on

Its statements use no other CompPoly module's declarations.

## Proof depends on

- [More lemmas about Fin and big operators](../fin/bigoperators.md)

## Sources

- [CompPoly/Data/Nat/Bitwise.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Nat/Bitwise.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Data.Nat.Bitwise.json)
