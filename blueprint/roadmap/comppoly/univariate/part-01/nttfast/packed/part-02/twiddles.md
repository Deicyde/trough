---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.TwiddleSizes, CompPoly.CPolynomial.NTTFast.Packed.TwiddleOnes, CompPoly.CPolynomial.NTTFast.Packed.twiddle_zero_eq_one, CompPoly.CPolynomial.NTTFast.Packed.twiddleTable_invariants
statement: formalized
proof: formalized
---

# Shape and identity invariants of twiddle tables

`CompPoly.Univariate.NTTFast.Packed.Twiddles`, in [CompPoly/Univariate/NTTFast/Packed/Twiddles.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Twiddles.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.TwiddleSizes` (definition, [line 21](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Twiddles.lean#L21))

> Every stored twiddle table has its stage's butterfly width.

```lean
def TwiddleSizes (logN : Nat) (tw : Array (Array (FastField p))) : Prop
```

`CompPoly.CPolynomial.NTTFast.Packed.TwiddleOnes` (definition, [line 25](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Twiddles.lean#L25))

> Every twiddle stage starts at the multiplicative identity.

```lean
def TwiddleOnes (logN : Nat) (tw : Array (Array (FastField p))) : Prop
```

`CompPoly.CPolynomial.NTTFast.Packed.twiddle_zero_eq_one` (theorem, [line 29](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Twiddles.lean#L29))

> A one-coordinate twiddle table beginning at one is the identity table.

```lean
theorem twiddle_zero_eq_one (tw : Array (FastField p))
    (hs : tw.size = 1) (hone : tw.getD 0 0 = 1) : tw = #[1]
```

`CompPoly.CPolynomial.NTTFast.Packed.twiddleTable_invariants` (theorem, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Twiddles.lean#L39))

> Ordinary cached domain twiddles satisfy both packed-stage invariants.

```lean
theorem twiddleTable_invariants (D : NTT.Domain (FastField p)) :
    TwiddleSizes D.logN (Plan.twiddleTable D) ∧
      TwiddleOnes D.logN (Plan.twiddleTable D)
```

## Depends on

- [Fast 32-bit Montgomery Fields](../../../../../fields/montgomery/part-01/native32field.md)
- [Planned NTTFast multiplication](../../plan.md)

## Proof depends on

- [Basic NTTFast correctness facts](../../correctness/basic.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Twiddles.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Twiddles.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Twiddles.json)
