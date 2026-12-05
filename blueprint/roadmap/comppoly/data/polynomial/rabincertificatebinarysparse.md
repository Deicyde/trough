---
catalog: module
lean: CompPoly.RabinCert.BinarySparse.modulus, CompPoly.RabinCert.BinarySparse.forceNat, CompPoly.RabinCert.BinarySparse.spreadBits, CompPoly.RabinCert.BinarySparse.addShifts, CompPoly.RabinCert.BinarySparse.reduceHigh, CompPoly.RabinCert.BinarySparse.sqMod, CompPoly.RabinCert.BinarySparse.frobIter, CompPoly.RabinCert.BinarySparse.isInverse, CompPoly.RabinCert.BinarySparse.coversPrimeFactors, CompPoly.RabinCert.BinarySparse.check, CompPoly.RabinCert.BinarySparse.degree_modulus, CompPoly.RabinCert.BinarySparse.natDegree_modulus, CompPoly.RabinCert.BinarySparse.monic_modulus, CompPoly.RabinCert.BinarySparse.irreducible_of_check
statement: formalized
proof: formalized
---

# Kernel-checked irreducibility of sparse polynomials over `𝔽₂`

`CompPoly.Data.Polynomial.RabinCertificateBinarySparse`, in [CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean), by Alex Ozdemir.

> `CompPoly.RabinCert.BinarySparse.check n es certs` is a Boolean that implies that the polynomial
> `X ^ n + ∑ e ∈ es, X ^ e` over `ZMod 2` is irreducible
> (`CompPoly.RabinCert.BinarySparse.irreducible_of_check`). The checker itself tests every parameter
> condition.
>
> The checker runs Rabin's test (`Polynomial.irreducible_of_rabin`). It checks that `X ^ (2 ^ n) = X`
> modulo `f` by `n` squarings. For each prime `ℓ ∣ n`, it takes a cofactor `c` from `certs` and checks
> that `c * (X ^ (2 ^ (n / ℓ)) + X) = 1` modulo `f`, which makes `f` coprime to
> `X ^ (2 ^ (n / ℓ)) - X`. The checker also tests that every prime `ℓ ∣ n` has its cofactor in
> `certs`. The cofactors are untrusted certificates, and
> `scripts/gen_rabin_certificate_binary_sparse.py` computes them. `check` and the definitions that it
> uses are `@[expose]`, so that the kernel can evaluate them from another module.
>
> ## Why the kernel checks it quickly
>
> The checker reads a `ℕ` as a polynomial by its bits. Addition is `^^^`, a shift is `<<<`, and a
> reduction modulo `f` is a few shifted additions. `forceNat` makes the kernel reduce a `ℕ` to a
> literal before the next step uses it, so that the kernel does not evaluate a shared term again.
> Squaring spreads the bits (`spreadBits`, ten shift-and-mask steps) and then reduces twice
> (`reduceHigh`).
>
> ## Generality against cost
>
> This file trades generality for cost. `CompPoly/Data/Polynomial/RabinCertificateBinary.lean`
> checks a chain that stores a quotient and a remainder for every step, with a carry-less product
> that accepts any modulus. This checker stores only the cofactors, and it accepts a modulus
> `X ^ n + ∑ e ∈ es, X ^ e` only when `2 ≤ n ≤ 1024` and `e ≤ n / 2` for every `e ∈ es`. The bound
> on `n` holds because `spreadBits` handles inputs below `2 ^ 1024`. The bound on `e` holds because
> two reductions then bring a square fully below degree `n`. For any other modulus, use
> `CompPoly/Data/Polynomial/RabinCertificateBinary.lean`. A modulus outside these limits makes
> `check` return `false`, and no irreducibility proof follows. `check` can also return `false` for
> an irreducible polynomial that meets the limits, if `certs` is wrong or incomplete.
>
> The cofactor check uses the carry-less product `CompPoly.RabinCert.Binary.clmul`, and the proofs
> read a bitmask as a polynomial with `CompPoly.RabinCert.Binary.toPoly`. Both come from
> `CompPoly/Data/Polynomial/RabinCertificateBinary.lean`, together with their lemmas.
>
> ## Main definitions
>
> * `modulus n es` — the polynomial `X ^ n + ∑ e ∈ es, X ^ e` over `ZMod 2`.
> * `check n es certs` — the Boolean test.
>
> ## Main statements
>
> * `irreducible_of_check` — `check n es certs = true` implies `Irreducible (modulus n es)`.
> * `degree_modulus`, `natDegree_modulus`, `monic_modulus` — if every `e ∈ es` is below `n`, then
>   `modulus n es` is monic of degree `n`.
>
> ## References
>
> * [Rabin80] Michael O. Rabin, *Probabilistic Algorithms in Finite Fields*,
>   SIAM Journal on Computing 9(2), 1980.

`CompPoly.RabinCert.BinarySparse.modulus` (definition, [line 81](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L81))

> The modulus `X ^ n + ∑ e ∈ es, X ^ e` over `𝔽₂`.

```lean
noncomputable def modulus (n : ℕ) (es : List ℕ) : (ZMod 2)[X]
```

> ### The checker

`CompPoly.RabinCert.BinarySparse.forceNat` (definition, [line 87](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L87))

> Evaluate a natural number before passing it on.

```lean
def forceNat {α : Type} (n : ℕ) (k : ℕ → α) : α
```

`CompPoly.RabinCert.BinarySparse.spreadBits` (definition, [line 93](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L93))

> Spread the bits of `x`, inserting a zero after each bit. Valid for `x < 2 ^ 1024`.

```lean
def spreadBits (x : ℕ) : ℕ
```

`CompPoly.RabinCert.BinarySparse.addShifts` (definition, [line 103](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L103))

> `acc ⊕ ⨁_{e ∈ es} h <<< e`.

```lean
def addShifts (h : ℕ) : List ℕ → ℕ → ℕ
```

`CompPoly.RabinCert.BinarySparse.reduceHigh` (definition, [line 109](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L109))

> One reduction step modulo `X ^ n + ∑ e ∈ es, X ^ e`: the high part `s >>> n` is added back
> at the positions `es`.

```lean
def reduceHigh (n : ℕ) (es : List ℕ) (s : ℕ) : ℕ
```

`CompPoly.RabinCert.BinarySparse.sqMod` (definition, [line 113](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L113))

> Squaring modulo `f`, for `x < 2 ^ n`.

```lean
def sqMod (n : ℕ) (es : List ℕ) (x : ℕ) : ℕ
```

`CompPoly.RabinCert.BinarySparse.frobIter` (definition, [line 117](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L117))

> `k` squarings of `x` modulo `f`.

```lean
def frobIter (n : ℕ) (es : List ℕ) : ℕ → ℕ → ℕ
```

`CompPoly.RabinCert.BinarySparse.isInverse` (definition, [line 122](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L122))

> Check that `c * (r + z) = 1` modulo `f`, where `z` is the class of `X`.

```lean
def isInverse (n : ℕ) (es : List ℕ) (c r : ℕ) : Bool
```

`CompPoly.RabinCert.BinarySparse.coversPrimeFactors` (definition, [line 127](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L127))

> Check that every prime divisor `ℓ` of `n` has the cofactor for `n / ℓ` in `ms`. A number `ℓ`
> with a divisor `d` where `2 ≤ d < ℓ` is not prime and is skipped.

```lean
def coversPrimeFactors (n : ℕ) (ms : List ℕ) : Bool
```

`CompPoly.RabinCert.BinarySparse.check` (definition, [line 137](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L137))

> The Boolean test of Rabin's criterion for `modulus n es`.
>
> * `2 ≤ n ≤ 1024`, and `2 * e ≤ n` for every `e ∈ es`.
> * `X ^ (2 ^ n) = X` modulo `modulus n es`.
> * Each `(m, c) ∈ certs` has `c * (X ^ (2 ^ m) + X) = 1` modulo `modulus n es`.
> * Each prime divisor `ℓ` of `n` has `n / ℓ` among the `m` of `certs`.

```lean
def check (n : ℕ) (es : List ℕ) (certs : List (ℕ × ℕ)) : Bool
```

> ### Bits as polynomials

> ### Degree of the modulus

`CompPoly.RabinCert.BinarySparse.degree_modulus` (theorem, [line 186](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L186))

> `modulus n es` has degree `n` if every `e ∈ es` is below `n`.

```lean
theorem degree_modulus {n : ℕ} {es : List ℕ} (h : ∀ e ∈ es, e < n) :
    (modulus n es).degree = n
```

`CompPoly.RabinCert.BinarySparse.natDegree_modulus` (theorem, [line 192](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L192))

> `modulus n es` has `natDegree` equal to `n` if every `e ∈ es` is below `n`.

```lean
theorem natDegree_modulus {n : ℕ} {es : List ℕ} (h : ∀ e ∈ es, e < n) :
    (modulus n es).natDegree = n
```

`CompPoly.RabinCert.BinarySparse.monic_modulus` (theorem, [line 197](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L197))

> `modulus n es` is monic if every `e ∈ es` is below `n`.

```lean
theorem monic_modulus {n : ℕ} {es : List ℕ} (h : ∀ e ∈ es, e < n) : (modulus n es).Monic
```

> ### The quotient ring

> ### The squaring step

> ### Reduction

> ### Multiplication and coprimality

> ### Primes and soundness

`CompPoly.RabinCert.BinarySparse.irreducible_of_check` (theorem, [line 502](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean#L502))

> **Soundness of `check`.** If `check n es certs` holds, then `X ^ n + ∑ e ∈ es, X ^ e` is
> irreducible over `𝔽₂`.

```lean
theorem irreducible_of_check {n : ℕ} {es : List ℕ} {certs : List (ℕ × ℕ)}
    (h : check n es certs = true) : Irreducible (modulus n es)
```

## Depends on

- [Rabin certificates over `GF(2)` on `ℕ` bitmasks](rabincertificatebinary.md)

## Proof depends on

- [Splitting a natural number at a bit](../nat/bitsplit.md)

## Sources

- [CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Data.Polynomial.RabinCertificateBinarySparse.json)
