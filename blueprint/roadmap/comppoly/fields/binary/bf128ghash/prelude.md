---
catalog: module
lean: BF128Ghash.ghashPoly, BF128Ghash.ghashTail, BF128Ghash.ghashPoly_eq_X_pow_add_tail, BF128Ghash.ghashTail_natDegree, BF128Ghash.ghashPoly_natDegree, BF128Ghash.ghashPoly_monic, BF128Ghash.ghashPoly_ne_zero, BF128Ghash.ghashPoly_degree, BF128Ghash.clMulNat, BF128Ghash.checkDivStep, BF128Ghash.clMulNat_high_bits_zero, BF128Ghash.to256_truncate_128, BF128Ghash.toPoly_truncate_128, BF128Ghash.toPoly_clMul_B256, BF128Ghash.verify_div_step_bounded, BF128Ghash.verify_div_step
statement: formalized
proof: formalized
---

# BinaryField128Ghash Prelude

`CompPoly.Fields.Binary.BF128Ghash.Prelude`, in [CompPoly/Fields/Binary/BF128Ghash/Prelude.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean), by Chung Thai Nguyen, Quang Dao, Dimitris Mitsios.

> Define GF(2^128) as a single field extension over GF(2) using the GHASH polynomial
> from AES-GCM: P(X) = X^128 + X^7 + X^2 + X + 1.
>
> ## Main Definitions
>
> ### Polynomial Definitions
> - `ghashPoly`: The defining polynomial X^128 + X^7 + X^2 + X + 1 over GF(2)
> - `ghashTail`: The tail polynomial X^7 + X^2 + X + 1
>
> ### Verification Functions
> - `checkDivStep`: Verifies a division step
> - `verify_div_step`: Correctness theorem for division step verification
>
> For BitVec operations (`clMul`, `clSq`, `toPoly`) and shared lemmas, see
> `ArkLib.Data.FieldTheory.BinaryField.Common`.

`BF128Ghash.ghashPoly` (definition, [line 47](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L47))

> The GHASH polynomial: P(X) = X^128 + X^7 + X^2 + X + 1 over GF(2).
> This is the irreducible polynomial used in AES-GCM.

```lean
noncomputable def ghashPoly : Polynomial (ZMod 2)
```

`BF128Ghash.ghashTail` (definition, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L54))

> The tail of GHASH poly: T(X) = X^7 + X^2 + X + 1

```lean
noncomputable def ghashTail : Polynomial (ZMod 2)
```

`BF128Ghash.ghashPoly_eq_X_pow_add_tail` (lemma, [line 57](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L57))

```lean
lemma ghashPoly_eq_X_pow_add_tail : ghashPoly = X^128 + ghashTail
```

`BF128Ghash.ghashTail_natDegree` (lemma, [line 62](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L62))

```lean
lemma ghashTail_natDegree : ghashTail.natDegree = 7
```

`BF128Ghash.ghashPoly_natDegree` (lemma, [line 77](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L77))

> The degree of the GHASH polynomial is 128.

```lean
lemma ghashPoly_natDegree : (ghashPoly).natDegree = 128
```

`BF128Ghash.ghashPoly_monic` (lemma, [line 90](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L90))

> The GHASH polynomial is monic.

```lean
lemma ghashPoly_monic : Monic ghashPoly
```

`BF128Ghash.ghashPoly_ne_zero` (lemma, [line 108](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L108))

> The GHASH polynomial is nonzero.

```lean
lemma ghashPoly_ne_zero : ghashPoly ≠ 0
```

`BF128Ghash.ghashPoly_degree` (lemma, [line 110](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L110))

```lean
lemma ghashPoly_degree : (ghashPoly).degree = 128
```

> ### Kernel-Efficient Checkers

`BF128Ghash.clMulNat` (definition, [line 124](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L124))

> Carry-less (polynomial) multiply using structural recursion on `n`,
> iterating over bits `0 .. n-1` of `a`.
> Uses only `Nat.testBit`, `Nat.xor`, `Nat.shiftLeft` —
> no `Finset.fold`, no `BitVec`, no `Nat.mod`.

```lean
def clMulNat (a b : Nat) : Nat → Nat
```

`BF128Ghash.checkDivStep` (definition, [line 133](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L133))

> Kernel-efficient version of `checkDivStep`.
> Preserves the full `B256` semantics of the public checker, but computes via
> `Nat` structural recursion instead of the `BitVec` fold.

```lean
def checkDivStep (a q b r : B256) : Bool
```

`BF128Ghash.clMulNat_high_bits_zero` (theorem, [line 139](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L139))

> If `a < 2^m`, then iterating `clMulNat` beyond bit `m-1` is a no-op,
> because `a.testBit i = false` for all `i ≥ m`.

```lean
theorem clMulNat_high_bits_zero (a b m n : Nat) (hmn : m ≤ n) (ha : a < 2 ^ m) :
    clMulNat a b n = clMulNat a b m
```

`BF128Ghash.to256_truncate_128` (theorem, [line 209](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L209))

```lean
theorem to256_truncate_128 (v : B256) (hv : v.toNat < 2^128) :
    to256 (v.truncate 128) = v
```

`BF128Ghash.toPoly_truncate_128` (theorem, [line 214](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L214))

```lean
theorem toPoly_truncate_128 (v : B256) (hv : v.toNat < 2^128) :
    toPoly (v.truncate 128) = toPoly v
```

`BF128Ghash.toPoly_clMul_B256` (theorem, [line 218](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L218))

```lean
theorem toPoly_clMul_B256 (q b : B256) (hq : q.toNat < 2^128) (hb : b.toNat < 2^128) :
    toPoly (clMul (q.truncate 128) (b.truncate 128)) = toPoly q * toPoly b
```

`BF128Ghash.verify_div_step_bounded` (theorem, [line 223](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L223))

> Soundness of the kernel-efficient division-step checker.

```lean
theorem verify_div_step_bounded (a q b r : B256) (hq : q.toNat < 2 ^ 128)
    (hb : b.toNat < 2 ^ 128) :
    a.toNat = clMulNat q.toNat b.toNat 128 ^^^ r.toNat →
    toPoly a = (toPoly q) * (toPoly b) + (toPoly r)
```

`BF128Ghash.verify_div_step` (theorem, [line 239](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean#L239))

> Soundness of the kernel-efficient division-step checker.

```lean
theorem verify_div_step (a q b r : B256) (hq : q.toNat < 2 ^ 128)
    (hb : b.toNat < 2 ^ 128) :
    checkDivStep a q b r = true →
    toPoly a = (toPoly q) * (toPoly b) + (toPoly r)
```

## Depends on

- [Common Utilities for Binary Fields](../common.md)

## Sources

- [CompPoly/Fields/Binary/BF128Ghash/Prelude.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Prelude.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Binary.BF128Ghash.Prelude.json)
