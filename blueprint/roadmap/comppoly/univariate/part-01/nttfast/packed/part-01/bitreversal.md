---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.bitRevNat_concat
statement: formalized
proof: formalized
---

# Bit-reversal identities for interleaving reversed blocks

`CompPoly.Univariate.NTTFast.Packed.BitReversal`, in [CompPoly/Univariate/NTTFast/Packed/BitReversal.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/BitReversal.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.bitRevNat_concat` (theorem, [line 17](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/BitReversal.lean#L17))

> Reversing concatenated low and high bit groups reverses each group and swaps their positions.

```lean
theorem bitRevNat_concat (high low x y : Nat) (hy : y < 2 ^ low) :
    NTT.Transform.bitRevNat (high + low) (2 ^ low * x + y) =
      2 ^ high * NTT.Transform.bitRevNat low y + NTT.Transform.bitRevNat high x
```

## Depends on

- [Shared radix-2 NTT transform](../../../ntt/transform.md)

## Proof depends on

- [Thirty-two-bit word reversal for bit-reversed indexing](../../reverse32.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/BitReversal.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/BitReversal.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.BitReversal.json)
