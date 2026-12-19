---
catalog: module
lean: Cslib.Crypto.Protocols.SecretSharing.Shamir.Params, Cslib.Crypto.Protocols.SecretSharing.Shamir.Randomness, Cslib.Crypto.Protocols.SecretSharing.Shamir.authorized, Cslib.Crypto.Protocols.SecretSharing.Shamir.authorized_univ, Cslib.Crypto.Protocols.SecretSharing.Shamir.share, Cslib.Crypto.Protocols.SecretSharing.Shamir.share_add, Cslib.Crypto.Protocols.SecretSharing.Shamir.reconstruct, Cslib.Crypto.Protocols.SecretSharing.Shamir.reconstruct_share_eq_secret, Cslib.Crypto.Protocols.SecretSharing.Shamir.TailSampler, Cslib.Crypto.Protocols.SecretSharing.Shamir.uniformTailSampler, Cslib.Crypto.Protocols.SecretSharing.Shamir.view_indist_of_tailSampler, Cslib.Crypto.Protocols.SecretSharing.Shamir.schemeWith, Cslib.Crypto.Protocols.SecretSharing.Shamir.scheme, Cslib.Crypto.Protocols.SecretSharing.Shamir.schemeWith_authorized_iff, Cslib.Crypto.Protocols.SecretSharing.Shamir.scheme_authorized_iff, Cslib.Crypto.Protocols.SecretSharing.Shamir.schemeWith_share_eq, Cslib.Crypto.Protocols.SecretSharing.Shamir.reconstruct_view_eq_secret
statement: formalized
proof: formalized
---

# Shamir Secret Sharing

`Cslib.Crypto.Protocols.SecretSharing.Shamir`, in [Cslib/Crypto/Protocols/SecretSharing/Shamir.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean), by Samuel Schlesinger.

> This module presents a secure-by-construction API for finite-party Shamir secret
> sharing through the abstract `SecretSharing.Scheme` interface.
>
> The public constructors require two pieces of data:
>
> - public parameters consisting of a threshold together with distinct, nonzero
>   evaluation points for a finite party set
> - a translation-invariant sampler on the tail coefficients
>
> Translation invariance is exactly the symmetry used in the privacy proof. The
> canonical finite-field instance is obtained by taking the sampler to be uniform.
>
> ## Main definitions
>
> - `Cslib.Crypto.Protocols.SecretSharing.Shamir.Params`:
>   the threshold and public evaluation points
> - `Cslib.Crypto.Protocols.SecretSharing.Shamir.Randomness`:
>   the vector of tail coefficients
> - `Cslib.Crypto.Protocols.SecretSharing.Shamir.TailSampler`:
>   a translation-invariant distribution on tail coefficients
> - `Cslib.Crypto.Protocols.SecretSharing.Shamir.schemeWith`:
>   Shamir's scheme with a privacy-preserving tail sampler
> - `Cslib.Crypto.Protocols.SecretSharing.Shamir.scheme`:
>   the corresponding finite-field scheme with uniform randomness
>
> ## Main results
>
> - `Cslib.Crypto.Protocols.SecretSharing.Shamir.reconstruct_share_eq_secret`:
>   any authorized coalition reconstructs the secret, for any tail coefficients
> - `Cslib.Crypto.Protocols.SecretSharing.Shamir.reconstruct_view_eq_secret`:
>   any authorized coalition reconstructs the secret
> - `Cslib.Crypto.Protocols.SecretSharing.Shamir.authorized_univ`:
>   the full party set is always authorized
> - `Cslib.Crypto.Protocols.SecretSharing.Shamir.share_add`:
>   sharing is linear: the sum of two sharings is a sharing of the sum
>
> ## Notes
>
> The public share type is just the field `F`: the evaluation points are fixed in
> `Params`, so one share consists only of the corresponding field value.
>
> ## References
>
> * [Adi Shamir, *How to Share a Secret*][Shamir1979]
> * [J. Katz, Y. Lindell, *Introduction to Modern Cryptography*][KatzLindell2020]

`Cslib.Crypto.Protocols.SecretSharing.Shamir.Params` (structure, [line 76](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L76))

> Public parameters for a finite Shamir secret-sharing instance. The threshold
> is bundled with the evaluation points so the API can enforce the standard
> non-vacuous `threshold < number of parties` side condition.

```lean
structure Params (F : Type*) [Zero F] (Party : Type*) [Fintype Party] where
  /-- A coalition of size `threshold + 1` is the first authorized size. -/
  threshold : ℕ
  /-- Standard Shamir sharing requires `threshold < number of parties`. -/
  threshold_lt_card : threshold < Fintype.card Party
  /-- The public evaluation point assigned to each party. -/
  point : Party → F
  /-- Distinct parties receive distinct evaluation points. -/
  point_injective : Function.Injective point
  /-- Standard Shamir sharing forbids the point `0`, which would reveal the
  secret directly. -/
  point_nonzero : ∀ i : Party, point i ≠ 0
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.Randomness` (abbreviation, [line 90](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L90))

> The random coefficients of the degree-`threshold - 1` tail polynomial.

```lean
abbrev Randomness (params : Params F Party)
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.authorized` (definition, [line 94](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L94))

> A coalition is authorized exactly when it contains at least
> `params.threshold + 1` parties.

```lean
def authorized (params : Params F Party) (s : Finset Party) : Prop
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.authorized_univ` (theorem, [line 99](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L99))

> Because `params.threshold < |Party|`, the full party set can always
> reconstruct the secret.

```lean
theorem authorized_univ {F Party : Type*} [Field F] [Fintype Party]
    (params : Params F Party) :
    authorized params (Finset.univ : Finset Party)
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.share` (definition, [line 105](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L105))

> The Shamir share value sent to one party.

```lean
noncomputable def share (params : Params F Party)
    (coeffs : Randomness params) (secretValue : F) (i : Party) : F
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.share_add` (theorem, [line 112](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L112))

> Shamir sharing is linear: adding two sharings, secrets and tail coefficients
> alike, gives a sharing of the sum of the secrets.

```lean
theorem share_add (params : Params F Party) (coeffs₁ coeffs₂ : Randomness params)
    (secret₁ secret₂ : F) (i : Party) :
    share params (coeffs₁ + coeffs₂) (secret₁ + secret₂) i =
      share params coeffs₁ secret₁ i + share params coeffs₂ secret₂ i
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.reconstruct` (definition, [line 121](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L121))

> Reconstruct the secret from one coalition's Shamir shares.

```lean
noncomputable def reconstruct (params : Params F Party)
    (s : Finset Party) (σ : s → F) : F
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.reconstruct_share_eq_secret` (theorem, [line 127](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L127))

> Any authorized coalition reconstructs the secret from its Shamir shares, whatever the
> tail coefficients are.

```lean
theorem reconstruct_share_eq_secret (params : Params F Party)
    (coeffs : Randomness params) (secretValue : F) {s : Finset Party}
    (hs : authorized params s) :
    reconstruct params s (fun i => share params coeffs secretValue i) = secretValue
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.TailSampler` (structure, [line 139](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L139))

> A sampler on Shamir tail coefficients is privacy-compatible when its
> distribution is invariant under translation by any coefficient vector. This is
> the exact symmetry needed in the privacy proof.

```lean
structure TailSampler (params : Params F Party) where
  /-- The underlying coefficient distribution. -/
  gen : PMF (Randomness params)
  /-- Translating the coefficients does not change the distribution. -/
  map_add_eq_self : ∀ δ : Randomness params, gen.map (fun coeffs => coeffs + δ) = gen
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.uniformTailSampler` (definition, [line 146](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L146))

> Uniform tail coefficients form the canonical privacy-compatible sampler.

```lean
noncomputable def uniformTailSampler (params : Params F Party)
    [Fintype F] [Nonempty F] : TailSampler params
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.view_indist_of_tailSampler` (theorem, [line 232](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L232))

> Translation-invariant Shamir tail samplers induce secret-independent views
> for unauthorized coalitions.

```lean
theorem view_indist_of_tailSampler (params : Params F Party)
    (sampler : TailSampler params) :
    ∀ (s : Finset Party), ¬ authorized params s → ∀ secret₀ secret₁ : F,
      viewDistOf sampler.gen (share params) s secret₀ =
        viewDistOf sampler.gen (share params) s secret₁
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.schemeWith` (definition, [line 267](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L267))

> Shamir's scheme built from a privacy-compatible tail sampler.

```lean
noncomputable def schemeWith (params : Params F Party) (sampler : TailSampler params)
    :
    SecretSharing.Scheme F (Randomness params) Party F
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.scheme` (definition, [line 281](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L281))

> The canonical finite-field Shamir scheme with uniformly sampled tail
> coefficients.

```lean
noncomputable def scheme (params : Params F Party)
    [Fintype F] [Nonempty F] :
    SecretSharing.Scheme F (Randomness params) Party F
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.schemeWith_authorized_iff` (theorem, [line 287](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L287))

```lean
theorem schemeWith_authorized_iff (params : Params F Party)
    (sampler : TailSampler params) (s : Finset Party) :
    (schemeWith params sampler).authorized s ↔ params.threshold + 1 ≤ s.card
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.scheme_authorized_iff` (theorem, [line 293](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L293))

```lean
theorem scheme_authorized_iff (params : Params F Party)
    [Fintype F] [Nonempty F] (s : Finset Party) :
    (scheme params).authorized s ↔ params.threshold + 1 ≤ s.card
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.schemeWith_share_eq` (theorem, [line 299](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L299))

```lean
theorem schemeWith_share_eq (params : Params F Party)
    (sampler : TailSampler params) (coeffs : Randomness params)
    (secretValue : F) (i : Party) :
    (schemeWith params sampler).share coeffs secretValue i =
      share params coeffs secretValue i
```

`Cslib.Crypto.Protocols.SecretSharing.Shamir.reconstruct_view_eq_secret` (theorem, [line 307](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean#L307))

> Any authorized coalition reconstructs the secret from the shares it sees.

```lean
theorem reconstruct_view_eq_secret
    (params : Params F Party) (sampler : TailSampler params)
    (coeffs : Randomness params) (secretValue : F) {s : Finset Party}
    (hs : (schemeWith params sampler).authorized s) :
    (schemeWith params sampler).reconstruct s
      ((schemeWith params sampler).view s coeffs secretValue) = secretValue
```

## Depends on

- [Secret Sharing Schemes](scheme.md)
- [Shamir Secret Sharing: Polynomial Utilities](shamir-2/polynomial.md)
- [PMF Utilities](../../../probability/pmf.md)

## Sources

- [Cslib/Crypto/Protocols/SecretSharing/Shamir.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/SecretSharing/Shamir.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Crypto.Protocols.SecretSharing.Shamir.json)
