---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.dftValue, CompPoly.CPolynomial.NTTFast.Packed.dftValue_eq_nttAt, CompPoly.CPolynomial.NTTFast.Packed.difSpec, CompPoly.CPolynomial.NTTFast.Packed.size_difSpec, CompPoly.CPolynomial.NTTFast.Packed.getD_difSpec, CompPoly.CPolynomial.NTTFast.Packed.loadNaturalArray_eq_self, CompPoly.CPolynomial.NTTFast.Packed.planStages_eq_difSpec, CompPoly.CPolynomial.NTTFast.Packed.decodedFields_difSpec, CompPoly.CPolynomial.NTTFast.Packed.powDomain
statement: formalized
proof: formalized
---

# The bit-reversed DFT

`CompPoly.Univariate.NTTFast.Packed.DifSpec`, in [CompPoly/Univariate/NTTFast/Packed/DifSpec.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/DifSpec.lean), by Gregor Mitscha-Baude.

> `difSpec` is the output of a DIF transform: the DFT in bit-reversed order. The radix-four transform
> computes it, and its natural-order read `decodedFields` is the DFT, scaled for an inverse
> transform.

`CompPoly.CPolynomial.NTTFast.Packed.dftValue` (definition, [line 28](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/DifSpec.lean#L28))

> The DFT formula with a natural-number evaluation index.

```lean
def dftValue [Field R] (D : NTT.Domain R) (a : Array R) (k : Nat) : R
```

`CompPoly.CPolynomial.NTTFast.Packed.dftValue_eq_nttAt` (theorem, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/DifSpec.lean#L32))

> Natural-number and bounded-index DFT formulas have the same sum.

```lean
theorem dftValue_eq_nttAt [Field R] (D : NTT.Domain R) (a : Array R) (k : D.Idx) :
    dftValue D a k.val = NTT.Forward.nttAt D a k
```

`CompPoly.CPolynomial.NTTFast.Packed.difSpec` (definition, [line 38](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/DifSpec.lean#L38))

> The ordinary bit-reversed mathematical forward output.

```lean
def difSpec [Field R] (D : NTT.Domain R) (a : Array R) : Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.size_difSpec` (theorem, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/DifSpec.lean#L42))

> The mathematical DIF output has one value per domain point.

```lean
theorem size_difSpec [Field R] (D : NTT.Domain R) (a : Array R) :
    (difSpec D a).size = D.n
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_difSpec` (theorem, [line 47](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/DifSpec.lean#L47))

> Reading a bounded DIF output evaluates the DFT at the reversed index.

```lean
theorem getD_difSpec [Field R] (D : NTT.Domain R) (a : Array R) (i : Nat) (hi : i < D.n) :
    (difSpec D a).getD i 0 = dftValue D a (NTT.Transform.bitRevNat D.logN i)
```

`CompPoly.CPolynomial.NTTFast.Packed.loadNaturalArray_eq_self` (theorem, [line 57](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/DifSpec.lean#L57))

> An already domain-sized array is unchanged by zero-padding.

```lean
theorem loadNaturalArray_eq_self [Field R] (D : NTT.Domain R) (a : Array R)
    (hs : a.size = D.n) : NTT.loadNaturalArray D a = a
```

`CompPoly.CPolynomial.NTTFast.Packed.planStages_eq_difSpec` (theorem, [line 65](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/DifSpec.lean#L65))

> The ordinary radix-four pipeline computes the mathematical bit-reversed DFT.

```lean
theorem planStages_eq_difSpec [Field R] (D : NTT.Domain R) (a : Array R) (hs : a.size = D.n) :
    Plan.runStagesDIFRadix4WithTwiddles D (Plan.twiddleTable D) a = difSpec D a
```

`CompPoly.CPolynomial.NTTFast.Packed.decodedFields_difSpec` (theorem, [line 72](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/DifSpec.lean#L72))

> Decoding an unnormalized DIF result restores natural-order DFT evaluations.

```lean
theorem decodedFields_difSpec (D : NTT.Domain (FastField p))
    (a : Array (FastField p)) (factor : FastField p) (inverse : Bool) :
    decodedFields D.logN (difSpec D a) factor inverse =
      if inverse then (NTT.Forward.forwardSpec D a).map (fun x ↦ factor * x)
      else NTT.Forward.forwardSpec D a
```

`CompPoly.CPolynomial.NTTFast.Packed.powDomain` (definition, [line 87](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/DifSpec.lean#L87))

> The domain of `2 ^ k`-th powers of the root, `2 ^ k` times smaller.

```lean
def powDomain [Field R] (D : NTT.Domain R) (k : Nat) (hk : k ≤ D.logN) : NTT.Domain R
```

## Depends on

- [Natural-order reads of a bit-reversed transform](decoder.md)
- [Planned NTTFast multiplication](../../plan.md)

## Proof depends on

- [Radix-4 DIF NTTFast correctness](../../correctness/radix4dif.md)
- [Pointwise equations for packed-kernel array models](arraylemmas.md)
- [Bit reversal as an array index involution](../../permutation.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/DifSpec.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/DifSpec.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.DifSpec.json)
