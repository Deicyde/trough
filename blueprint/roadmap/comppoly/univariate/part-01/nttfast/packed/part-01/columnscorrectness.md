---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.copySlice_encode_fields, CompPoly.CPolynomial.NTTFast.Packed.foldl_copySlice_encode, CompPoly.CPolynomial.NTTFast.Packed.appendRows_spec, CompPoly.CPolynomial.NTTFast.Packed.Native.gatherWords_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.columnWords_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leafWords_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.leafStages_eq_leafPasses, CompPoly.CPolynomial.NTTFast.Packed.Native.runColumns_encode, CompPoly.CPolynomial.NTTFast.Packed.Native.run_dft
statement: formalized
proof: formalized
---

# Correctness of the packed column-parallel transform

`CompPoly.Univariate.NTTFast.Packed.ColumnsCorrectness`, in [CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean), by Gregor Mitscha-Baude.

> Every stage of `runColumns` packs a stage of the field-level column transform: column tasks
> pack `Columns.columnTask`, a leaf's words pack its block of the top two passes, and a leaf task
> packs the natural-order read of that block of the DIF transform. The interleave then packs the
> natural-order DFT.

`CompPoly.CPolynomial.NTTFast.Packed.copySlice_encode_fields` (theorem, [line 35](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean#L35))

> Appending a range of a packed field array copies its coordinates.

```lean
theorem copySlice_encode_fields (a o : Array F) (i c : Nat) :
    (encode a).copySlice (4 * i) (encode o) (encode o).size (4 * c) =
      encode (o ++ a.extract i (i + c))
```

`CompPoly.CPolynomial.NTTFast.Packed.foldl_copySlice_encode` (theorem, [line 41](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean#L41))

> A fold of slot-range copies packs the fold of the element ranges.

```lean
theorem foldl_copySlice_encode {ι : Type*} (f : ι → Array F) (g : ι → Nat) (cs : Nat)
    (L : List ι) (o : Array F) :
    L.foldl (fun out k ↦ (encode (f k)).copySlice (4 * g k) out out.size (4 * cs)) (encode o) =
      encode (L.foldl (fun acc k ↦ acc ++ (f k).extract (g k) (g k + cs)) o)
```

`CompPoly.CPolynomial.NTTFast.Packed.appendRows_spec` (theorem, [line 53](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean#L53))

> Appended ranges of `cs` entries form a row-major matrix.

```lean
theorem appendRows_spec (f : Nat → Array F) (g : Nat → Nat) (cs r : Nat)
    (h : ∀ k < r, g k + cs ≤ (f k).size) :
    ((List.range r).foldl (fun acc k ↦ acc ++ (f k).extract (g k) (g k + cs)) #[]).size =
        r * cs ∧
      ∀ k < r, ∀ c < cs,
        ((List.range r).foldl (fun acc k ↦ acc ++ (f k).extract (g k) (g k + cs)) #[]).getD
          (k * cs + c) 0 = (f k).getD (g k + c) 0
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.gatherWords_encode` (theorem, [line 89](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean#L89))

> Gathered words pack the gathered rows.

```lean
theorem gatherWords_encode (src : Array F) (M j0 cs r : Nat)
    (hsrc : ∀ k < r, k * M + j0 + cs ≤ src.size)
    (hu : src.size < USize.size ∧ r * cs < USize.size) :
    gatherWords (encode src) M j0 cs r = encode (Columns.gatherRows src M j0 cs r)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.columnWords_encode` (theorem, [line 109](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean#L109))

> A packed column task packs the field-level column task.

```lean
theorem columnWords_encode (x : Array F) (tw : Array (Array F)) (logN cs j0 : Nat)
    (h4 : 4 ≤ logN) (hx : x.size = 2 ^ logN) (htw : ∀ s < logN, (tw.getD s #[]).size = 2 ^ s)
    (hu : 4 * 2 ^ logN < USize.size) (hj : j0 + cs ≤ 2 ^ (logN - 4)) :
    columnWords p (tw.map encode) logN (2 ^ (logN - 4)) cs j0 (encode x) =
      encode (Columns.columnTask x tw logN (2 ^ (logN - 4)) cs j0)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafWords_encode` (theorem, [line 172](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean#L172))

> A leaf's words pack the concatenated row ranges of the column results.

```lean
theorem leafWords_encode (C : Nat → Array F) (S cs l : Nat) :
    leafWords ((Array.range S).map fun s ↦ encode (C s)) cs l =
      encode ((List.range S).foldl (fun acc s ↦ acc ++ (C s).extract (l * cs) (l * cs + cs))
        #[])
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafStages_eq_leafPasses` (theorem, [line 182](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean#L182))

> A leaf's DIF stages are the column transform's leaf layers.

```lean
theorem leafStages_eq_leafPasses (D : NTT.Domain F) (h4 : 4 ≤ D.logN) (tw : Array (Array F))
    (X : Array F) (hX : X.size = 2 ^ (D.logN - 4)) :
    Plan.runStagesDIFRadix4WithTwiddles (powDomain D 4 h4) tw X =
      Columns.leafPasses tw ((Parallel.forwardPasses D).drop 2) (D.logN % 2 == 1) X
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.runColumns_encode` (theorem, [line 205](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean#L205))

> The packed column transform packs the natural-order read of the DIF transform.

```lean
theorem runColumns_encode (D : NTT.Domain F) (S : Nat) (factor : F) (a : Array F)
    (inverse : Bool) (hs : a.size = D.n) (h15 : 15 ≤ D.logN) (h32 : D.logN ≤ 32)
    (hu : 4 * D.n < USize.size) (hS : 0 < S) (hdiv : S ∣ 2 ^ (D.logN - 4)) :
    runColumns p ((Plan.twiddleTable D).map encode) D.logN S factor.val inverse (encode a) =
      encode (decodedFields D.logN (difSpec D a) factor inverse)
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.run_dft` (theorem, [line 308](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean#L308))

> The packed transform computes the DFT, scaled for an inverse transform.

```lean
theorem run_dft (D : NTT.Domain F) (parallel : Bool) (factor : F) (a : Array F)
    (inverse : Bool) (hs : a.size = D.n) (h32 : D.logN ≤ 32) (hu : 4 * D.n < USize.size) :
    run p ((Plan.twiddleTable D).map encode) D.logN parallel factor.val inverse (encode a) =
      encode (if inverse then (NTT.Forward.forwardSpec D a).map (fun x ↦ factor * x)
        else NTT.Forward.forwardSpec D a)
```

## Depends on

- [The packed column-parallel transform](columns.md)
- [The bit-reversed DFT](difspec.md)

## Proof depends on

- [Correctness of the column-parallel transform](../../columnscorrectness.md)
- [Correctness of the fused final leaf layers](../part-02/nativelastcorrectness.md)
- [Correctness of the parallel natural-order output](../part-02/nativeordercorrectness.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/ColumnsCorrectness.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.ColumnsCorrectness.json)
