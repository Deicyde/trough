---
catalog: module
lean: BF128Ghash.ghashPoly_irreducible, BF128Ghash.BF128Ghash, BF128Ghash.instFieldBF128Ghash, BF128Ghash.instCommRingBF128Ghash, BF128Ghash.instNontrivialBF128Ghash, BF128Ghash.ofGF2, BF128Ghash.root, BF128Ghash.root_satisfies_poly, BF128Ghash.BF128Ghash_card
statement: formalized
proof: formalized
---

# BinaryField128Ghash

`CompPoly.Fields.Binary.BF128Ghash.Basic`, in [CompPoly/Fields/Binary/BF128Ghash/Basic.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Basic.lean), by Chung Thai Nguyen, Quang Dao.

> Define `GF(2^128)` as a single field extension over `GF(2)` using the GHASH polynomial
> from AES-GCM: `P(X) = X^128 + X^7 + X^2 + X + 1`.
>
> ## Main Definitions
>
> - `ghashPoly`: The defining polynomial `X^128 + X^7 + X^2 + X + 1` over `GF(2)`
> - `BF128Ghash`: The field `GF(2^128)` defined as `GF(2)[X]/(ghashPoly)`
> - `ghashPoly_irreducible`: The irreducibility of the GHASH polynomial
>
> ## Proof Strategy (Rabin's Irreducibility Test)
>
> For a polynomial `P` of degree `n` over `GF(q)`, `P` is irreducible iff:
> 1. `P` divides `X^(q^n) - X`
> 2. `EuclideanDomain.gcd(P, X^(q^(n/l)) - X) = 1` for all prime factors `l` of `n`.
>
> For GHASH (`n=128`, `q=2`), the only prime factor of `128` is `2`.
> Thus, we only need to check:
> 1. `P | (X^(2^128) + X)`   (Note: `-X = +X` in `GF(2)`)
> 2. `EuclideanDomain.gcd(P, X^(2^64) + X) = 1`
>
> `ghashPoly_irreducible` discharges both conditions with one kernel evaluation of
> `CompPoly.RabinCert.BinarySparse.check`
> (`CompPoly/Data/Polynomial/RabinCertificateBinarySparse.lean`), with `ghashPoly` written as
> `modulus 128 [0, 1, 2, 7]` and one cofactor for `X^(2^64) + X`.
>
> ## References
> * [NIST-SP-800-38D] Dworkin, M. Recommendation for Block Cipher Modes of Operation:
>   Galois/Counter Mode (GCM) and GMAC. NIST Special Publication 800-38D.
>   https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf
>
> * [Rabin80] Michael O. Rabin. Probabilistic Algorithms in Finite Fields.
>   SIAM Journal on Computing, 9(2):273-280, 1980. https://doi.org/10.1137/0209024

`BF128Ghash.ghashPoly_irreducible` (theorem, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Basic.lean#L60))

> `ghashPoly` is irreducible. It is `modulus 128 [0, 1, 2, 7]`, and the kernel evaluates the
> Boolean `CompPoly.RabinCert.BinarySparse.check` with the single cofactor for `128 / 2 = 64`, which
> `scripts/gen_rabin_certificate_binary_sparse.py 128 0 1 2 7` produces.

```lean
theorem ghashPoly_irreducible : Irreducible ghashPoly
```

`BF128Ghash.BF128Ghash` (abbreviation, [line 74](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Basic.lean#L74))

> GF(2^128) as the quotient field GF(2)[X]/(P(X)) where P is the GHASH polynomial.

```lean
abbrev BF128Ghash : Type
```

`BF128Ghash.instFieldBF128Ghash` (instance, [line 77](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Basic.lean#L77))

> BF128Ghash is a field.

```lean
instance instFieldBF128Ghash : Field BF128Ghash
```

`BF128Ghash.instCommRingBF128Ghash` (instance, [line 80](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Basic.lean#L80))

> BF128Ghash is a commutative ring.

```lean
instance instCommRingBF128Ghash : CommRing BF128Ghash
```

`BF128Ghash.instNontrivialBF128Ghash` (instance, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Basic.lean#L83))

> BF128Ghash is nontrivial.

```lean
instance instNontrivialBF128Ghash : Nontrivial BF128Ghash
```

`BF128Ghash.ofGF2` (definition, [line 97](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Basic.lean#L97))

> The canonical embedding of GF(2) into BF128Ghash.

```lean
def ofGF2 : ZMod 2 →+* BF128Ghash
```

`BF128Ghash.root` (definition, [line 100](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Basic.lean#L100))

> The generator of the field (root of the GHASH polynomial).

```lean
def root : BF128Ghash
```

`BF128Ghash.root_satisfies_poly` (theorem, [line 104](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Basic.lean#L104))

> The root satisfies the GHASH polynomial equation:
> root^128 + root^7 + root^2 + root + 1 = 0

```lean
theorem root_satisfies_poly : root^128 + root^7 + root^2 + root + 1 = 0
```

`BF128Ghash.BF128Ghash_card` (theorem, [line 127](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Basic.lean#L127))

> The cardinality of BF128Ghash is 2^128.

```lean
theorem BF128Ghash_card : Fintype.card BF128Ghash = 2^128
```

## Depends on

- [BinaryField128Ghash Prelude](prelude.md)

## Proof depends on

- [Kernel-checked irreducibility of sparse polynomials over `𝔽₂`](../../../data/polynomial/rabincertificatebinarysparse.md)

## Sources

- [CompPoly/Fields/Binary/BF128Ghash/Basic.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF128Ghash/Basic.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Binary.BF128Ghash.Basic.json)
