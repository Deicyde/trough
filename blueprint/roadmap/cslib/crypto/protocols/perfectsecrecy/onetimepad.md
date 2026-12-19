---
catalog: module
lean: Cslib.Crypto.Protocols.PerfectSecrecy.otp, Cslib.Crypto.Protocols.PerfectSecrecy.otp_ciphertextDist_eq_uniform, Cslib.Crypto.Protocols.PerfectSecrecy.otp_perfectlySecret
statement: formalized
proof: formalized
---

# One-Time Pad

`Cslib.Crypto.Protocols.PerfectSecrecy.OneTimePad`, in [Cslib/Crypto/Protocols/PerfectSecrecy/OneTimePad.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/PerfectSecrecy/OneTimePad.lean), by Samuel Schlesinger.

> The one-time pad (Vernam cipher) over `BitVec l`
> ([KatzLindell2020], Construction 2.9).
>
> ## Main definitions
>
> - `Cslib.Crypto.Protocols.PerfectSecrecy.otp`: the one-time pad encryption scheme
>
> ## Main results
>
> - `Cslib.Crypto.Protocols.PerfectSecrecy.otp_perfectlySecret`:
>   the one-time pad is perfectly secret ([KatzLindell2020], Theorem 2.10)
>
> ## References
>
> * [J. Katz, Y. Lindell, *Introduction to Modern Cryptography*][KatzLindell2020]

`Cslib.Crypto.Protocols.PerfectSecrecy.otp` (definition, [line 43](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/PerfectSecrecy/OneTimePad.lean#L43))

> The one-time pad over `l`-bit strings. Encryption and decryption
> are XOR ([KatzLindell2020], Construction 2.9).

```lean
noncomputable def otp (l : ℕ) :
    EncScheme (BitVec l) (BitVec l) (BitVec l)
```

`Cslib.Crypto.Protocols.PerfectSecrecy.otp_ciphertextDist_eq_uniform` (theorem, [line 51](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/PerfectSecrecy/OneTimePad.lean#L51))

> The ciphertext distribution of the OTP is uniform, regardless of the
> message: masking with a uniform key is the permutation `Equiv.xor` of the
> uniform distribution.

```lean
theorem otp_ciphertextDist_eq_uniform (l : ℕ) (m : BitVec l) :
    (otp l).ciphertextDist m = uniformOfFintype (BitVec l)
```

`Cslib.Crypto.Protocols.PerfectSecrecy.otp_perfectlySecret` (theorem, [line 59](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/PerfectSecrecy/OneTimePad.lean#L59))

> The one-time pad is perfectly secret ([KatzLindell2020], Theorem 2.10).

```lean
theorem otp_perfectlySecret (l : ℕ) : (otp l).PerfectlySecret
```

## Depends on

- [Perfect Secrecy: Definitions](defs.md)

## Proof depends on

- [Perfect Secrecy](basic.md)

## Sources

- [Cslib/Crypto/Protocols/PerfectSecrecy/OneTimePad.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Crypto/Protocols/PerfectSecrecy/OneTimePad.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Crypto.Protocols.PerfectSecrecy.OneTimePad.json)
