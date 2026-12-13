---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.reverse32, CompPoly.CPolynomial.NTTFast.reverse32_toBitVec, CompPoly.CPolynomial.NTTFast.bitRevNat_testBit, CompPoly.CPolynomial.NTTFast.reverse32_shift_eq_bitRevNat
statement: formalized
proof: formalized
---

# Thirty-two-bit word reversal for bit-reversed indexing

`CompPoly.Univariate.NTTFast.Reverse32`, in [CompPoly/Univariate/NTTFast/Reverse32.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Reverse32.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.reverse32` (definition, [line 17](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Reverse32.lean#L17))

> Reverse the thirty-two bits of a word.

```lean
def reverse32 (x : UInt32) : UInt32
```

`CompPoly.CPolynomial.NTTFast.reverse32_toBitVec` (theorem, [line 29](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Reverse32.lean#L29))

> The mask-and-shift word permutation reverses exactly thirty-two bits.

```lean
theorem reverse32_toBitVec (x : UInt32) : (reverse32 x).toBitVec = x.toBitVec.reverse
```

`CompPoly.CPolynomial.NTTFast.bitRevNat_testBit` (theorem, [line 47](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Reverse32.lean#L47))

> The low `bits` input bits appear in reversed order and all higher output bits vanish.

```lean
theorem bitRevNat_testBit (bits i k : Nat) :
    (NTT.Transform.bitRevNat bits i).testBit k =
      if k < bits then i.testBit (bits - 1 - k) else false
```

`CompPoly.CPolynomial.NTTFast.reverse32_shift_eq_bitRevNat` (theorem, [line 75](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Reverse32.lean#L75))

> A shifted thirty-two-bit reversal computes the transform's bounded index permutation.

```lean
theorem reverse32_shift_eq_bitRevNat (bits i : Nat) (hb : 0 < bits) (h32 : bits ≤ 32) :
    (reverse32 i.toUInt32 >>> (32 - bits).toUInt32).toNat =
      NTT.Transform.bitRevNat bits i
```

## Depends on

- [Shared radix-2 NTT transform](../ntt/transform.md)

## Sources

- [CompPoly/Univariate/NTTFast/Reverse32.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Reverse32.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Reverse32.json)
