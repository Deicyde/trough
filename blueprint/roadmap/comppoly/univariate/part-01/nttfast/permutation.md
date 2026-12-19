---
catalog: module
lean: CompPoly.CPolynomial.NTT.Transform.bitRevNat_testBit, CompPoly.CPolynomial.NTT.Transform.bitRevNat_involutive
statement: formalized
proof: formalized
---

# Bit reversal as an array index involution

`CompPoly.Univariate.NTTFast.Permutation`, in [CompPoly/Univariate/NTTFast/Permutation.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Permutation.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTT.Transform.bitRevNat_testBit` (theorem, [line 18](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Permutation.lean#L18))

> Reversal reads bit positions in the opposite order within the selected width.

```lean
theorem bitRevNat_testBit (bits i j : Nat) :
    (bitRevNat bits i).testBit j = (decide (j < bits) && i.testBit (bits - 1 - j))
```

`CompPoly.CPolynomial.NTT.Transform.bitRevNat_involutive` (theorem, [line 44](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Permutation.lean#L44))

> Reversing twice restores every index within the selected width.

```lean
theorem bitRevNat_involutive (bits i : Nat) (hi : i < 2 ^ bits) :
    bitRevNat bits (bitRevNat bits i) = i
```

## Depends on

- [Shared radix-2 NTT transform](../ntt/transform.md)

## Sources

- [CompPoly/Univariate/NTTFast/Permutation.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Permutation.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Permutation.json)
