---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.PackedNTT, CompPoly.CPolynomial.NTTFast.Packed.Plan, CompPoly.CPolynomial.NTTFast.Packed.Plan.ofDomain, CompPoly.CPolynomial.NTTFast.Packed.Plan.forwardPacked, CompPoly.CPolynomial.NTTFast.Packed.Plan.inversePacked, CompPoly.CPolynomial.NTTFast.Packed.Plan.forwardPacked_correct, CompPoly.CPolynomial.NTTFast.Packed.Plan.inversePacked_correct
statement: formalized
proof: formalized
---

# Proved parallel transforms with packed native storage

`CompPoly.Univariate.NTTFast.Packed.Plan`, in [CompPoly/Univariate/NTTFast/Packed/Plan.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Plan.lean), by Gregor Mitscha-Baude.

> The transforms work over the fast carrier `FastField p` of any `Mont32Field p`. The kernels are
> generic and `@[specialize]`d; `PackedNTT p` holds the kernel compiled for one modulus, so that a
> field's instance in the native library (`Packed/Instances.lean`) runs loops with the modulus as
> constants, whatever module calls the transform.
>
> The correctness theorems cover the complete Lean pipeline. Packed words are read and written
> with the `ByteArray` word accessors proposed for Lean core (`CompPoly.Data.ByteArray.Pack`),
> whose inline C remains a runtime trust assumption; arithmetic, tasks and ordering are Lean.
> `forwardPacked`/`inversePacked` take and return packed Montgomery words: `encode` packs a field
> array and `decode` reads one back.

`CompPoly.CPolynomial.NTTFast.Packed.PackedNTT` (class, [line 34](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Plan.lean#L34))

> The packed transform `Native.run p` as compiled for one modulus: an instance sets `run` to
> `Native.run p` at its concrete `p`, where the compiler specializes the kernels.

```lean
class PackedNTT (p : ℕ) [Mont32Field p] where
  /-- The compiled transform. -/
  run : Array ByteArray → Nat → Bool → UInt32 → Bool → ByteArray → ByteArray
  run_eq : run = Native.run p := by rfl
```

`CompPoly.CPolynomial.NTTFast.Packed.Plan` (structure, [line 41](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Plan.lean#L41))

> Precomputed data for packed transforms of one size: the domain, `1/n` and both twiddle tables
> in packed words, with the bounds that the kernels' machine-word indices need.

```lean
structure Plan (p : ℕ) [Mont32Field p] where
  domain : NTT.Domain (FastField p)
  log_bound : domain.logN ≤ 32
  byte_bound : 4 * domain.n < USize.size
  nInv : FastField p
  nInv_eq : nInv = domain.nInv
  forwardTwiddles : Array ByteArray
  inverseTwiddles : Array ByteArray
  forward_eq : forwardTwiddles = (NTTFast.Plan.twiddleTable domain).map encode
  inverse_eq : inverseTwiddles = (NTTFast.Plan.twiddleTable domain.inverse).map encode
```

`CompPoly.CPolynomial.NTTFast.Packed.Plan.ofDomain` (definition, [line 55](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Plan.lean#L55))

> Precompute the data for transforms over `D`, encoding both twiddle tables once.

```lean
def ofDomain (D : NTT.Domain (FastField p)) (h32 : D.logN ≤ 32)
    (hu : 4 * D.n < USize.size) : Plan p
```

`CompPoly.CPolynomial.NTTFast.Packed.Plan.forwardPacked` (definition, [line 76](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Plan.lean#L76))

> Natural-order forward transform of `n` packed Montgomery words: if `parallel`, from `2 ^ 15`
> words, column tasks run the top two radix-four passes and sixteen leaf tasks the rest; otherwise,
> and for smaller transforms, one leaf runs on the calling thread.

```lean
def forwardPacked [PackedNTT p] (P : Plan p) (a : ByteArray) (parallel : Bool := true) :
    ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Plan.inversePacked` (definition, [line 81](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Plan.lean#L81))

> Natural-order inverse transform of `n` packed Montgomery words, including normalization.

```lean
def inversePacked [PackedNTT p] (P : Plan p) (a : ByteArray) (parallel : Bool := true) :
    ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Plan.forwardPacked_correct` (theorem, [line 104](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Plan.lean#L104))

> The packed forward transform equals the mathematical DFT of every domain-sized input.

```lean
theorem forwardPacked_correct [PackedNTT p] (P : Plan p) (a : Array (FastField p)) (parallel : Bool)
    (hs : a.size = P.domain.n) :
    P.forwardPacked (encode a) parallel = encode (NTT.Forward.forwardSpec P.domain a)
```

`CompPoly.CPolynomial.NTTFast.Packed.Plan.inversePacked_correct` (theorem, [line 111](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Plan.lean#L111))

> The packed inverse transform equals the normalized inverse DFT of every domain-sized input.

```lean
theorem inversePacked_correct [PackedNTT p] (P : Plan p) (a : Array (FastField p)) (parallel : Bool)
    (hs : a.size = P.domain.n) :
    P.inversePacked (encode a) parallel = encode (NTT.Inverse.inverseSpec P.domain a)
```

## Depends on

- [Serialization of the 32-bit Montgomery carrier](../../../../../fields/montgomery/part-01/native32bytes.md)
- [The packed column-parallel transform](../part-01/columns.md)

## Proof depends on

- [Correctness of the packed column-parallel transform](../part-01/columnscorrectness.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Plan.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/Plan.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Plan.json)
