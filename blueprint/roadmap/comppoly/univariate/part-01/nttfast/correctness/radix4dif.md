---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Plan.radix4DIFCell, CompPoly.CPolynomial.NTTFast.Plan.size_radix4DIFCell, CompPoly.CPolynomial.NTTFast.Plan.runStagesDIFRadix4WithTwiddles_eq_top, CompPoly.CPolynomial.NTTFast.Plan.runStagesDIFRadix4WithTwiddles_correct
statement: formalized
proof: formalized
---

# Radix-4 DIF NTTFast correctness

`CompPoly.Univariate.NTTFast.Correctness.Radix4DIF`, in [CompPoly/Univariate/NTTFast/Correctness/Radix4DIF.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Correctness/Radix4DIF.lean), by Valerii Huhnin.

> Correctness proofs for the mixed radix-4 decimation-in-frequency stage loop used by `NTTFast`.

`CompPoly.CPolynomial.NTTFast.Plan.radix4DIFCell` (definition, [line 180](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Correctness/Radix4DIF.lean#L180))

```lean
def radix4DIFCell
    (wHigh0 wHigh1 wLow : R) (i0 i1 i2 i3 : Nat) (acc : Array R) : Array R
```

`CompPoly.CPolynomial.NTTFast.Plan.size_radix4DIFCell` (theorem, [line 193](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Correctness/Radix4DIF.lean#L193))

```lean
theorem size_radix4DIFCell
    (wHigh0 wHigh1 wLow : R) (i0 i1 i2 i3 : Nat) (acc : Array R) :
    (radix4DIFCell wHigh0 wHigh1 wLow i0 i1 i2 i3 acc).size = acc.size
```

`CompPoly.CPolynomial.NTTFast.Plan.runStagesDIFRadix4WithTwiddles_eq_top` (theorem, [line 759](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Correctness/Radix4DIF.lean#L759))

> An odd transform may run its radix-two stage first: the top stage, then radix-four passes
> on the remaining stages, is the mixed radix-four loop.

```lean
theorem runStagesDIFRadix4WithTwiddles_eq_top (D : NTT.Domain R) (tw : Array (Array R))
    (a : Array R) (ha : a.size = D.n) (hodd : D.logN % 2 = 1) :
    (List.range (D.logN / 2)).foldl (fun acc pass ↦
      butterflyRadix4StageDIFWithTwiddles D (D.logN - 2 - 2 * pass - 1)
        (tw.getD (D.logN - 2 - 2 * pass) #[]) (tw.getD (D.logN - 2 - 2 * pass - 1) #[]) acc)
      (butterflyStageDIFWithTwiddles D (D.logN - 1) (tw.getD (D.logN - 1) #[]) a) =
      runStagesDIFRadix4WithTwiddles D tw a
```

`CompPoly.CPolynomial.NTTFast.Plan.runStagesDIFRadix4WithTwiddles_correct` (theorem, [line 794](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Correctness/Radix4DIF.lean#L794))

> The mixed radix-4 DIF stage loop computes the bit-reversed forward NTT output.

```lean
theorem runStagesDIFRadix4WithTwiddles_correct (D : NTT.Domain R) (a : Array R) :
    runStagesDIFRadix4WithTwiddles D (twiddleTable D) (NTT.loadNaturalArray D a) =
      NTT.Transform.bitRevPermute D (NTT.Forward.forwardSpec D a)
```

## Depends on

- [Planned NTTFast multiplication](../plan.md)

## Proof depends on

- [DIF NTTFast correctness](dif.md)

## Sources

- [CompPoly/Univariate/NTTFast/Correctness/Radix4DIF.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Correctness/Radix4DIF.lean)
- [Declaration ledger](../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Correctness.Radix4DIF.json)
