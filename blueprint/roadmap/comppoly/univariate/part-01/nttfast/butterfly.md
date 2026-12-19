---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Plan.boundedDIF, CompPoly.CPolynomial.NTTFast.Plan.boundedDIF_eq, CompPoly.CPolynomial.NTTFast.Plan.usize_add_one, CompPoly.CPolynomial.NTTFast.Plan.boundedUDIF, CompPoly.CPolynomial.NTTFast.Plan.boundedUDIF_eq, CompPoly.CPolynomial.NTTFast.Plan.checkedDIF, CompPoly.CPolynomial.NTTFast.Plan.checkedDIF_eq, CompPoly.CPolynomial.NTTFast.Plan.checkedBlocks, CompPoly.CPolynomial.NTTFast.Plan.checkedBlocks_eq, CompPoly.CPolynomial.NTTFast.Plan.size_boundedUDIF, CompPoly.CPolynomial.NTTFast.Plan.stageUBlocksDIF, CompPoly.CPolynomial.NTTFast.Plan.stageUBlocksDIF_eq, CompPoly.CPolynomial.NTTFast.Plan.unitUBlocksDIF, CompPoly.CPolynomial.NTTFast.Plan.unitUBlocksDIF_eq, CompPoly.CPolynomial.NTTFast.Plan.stageBlocksDIF, CompPoly.CPolynomial.NTTFast.Plan.stageBlocksDIF_eq, CompPoly.CPolynomial.NTTFast.Plan.checkedStages, CompPoly.CPolynomial.NTTFast.Plan.checkedStages_eq
statement: formalized
proof: formalized
---

# Bounds-proved radix-four DIF butterflies

`CompPoly.Univariate.NTTFast.Butterfly`, in [CompPoly/Univariate/NTTFast/Butterfly.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean), by Gregor Mitscha-Baude.

> Check array ranges once per stage and use machine-word indices inside the loop.
> The refinement theorems preserve the existing total functions, including invalid ranges.

`CompPoly.CPolynomial.NTTFast.Plan.boundedDIF` (definition, [line 21](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L21))

> DIF inner loop with array bounds checked once by its caller.

```lean
def boundedDIF [Add R] [Sub R] [Mul R] (th tl : Array R) (limit j i0 i1 i2 i3 : Nat) (a : Array R)
    (ht : 2 * limit ≤ th.size ∧ limit ≤ tl.size)
    (ha : i0 + (limit - j) ≤ a.size ∧ i1 + (limit - j) ≤ a.size ∧
      i2 + (limit - j) ≤ a.size ∧ i3 + (limit - j) ≤ a.size) : Array R
```

`CompPoly.CPolynomial.NTTFast.Plan.boundedDIF_eq` (theorem, [line 52](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L52))

> Bounds proofs change execution costs, not butterfly results.

```lean
theorem boundedDIF_eq [Field R] (th tl : Array R) (limit j i0 i1 i2 i3 : Nat) (a : Array R)
    (ht : 2 * limit ≤ th.size ∧ limit ≤ tl.size)
    (ha : i0 + (limit - j) ≤ a.size ∧ i1 + (limit - j) ≤ a.size ∧
      i2 + (limit - j) ≤ a.size ∧ i3 + (limit - j) ≤ a.size) :
    boundedDIF th tl limit j i0 i1 i2 i3 a ht ha =
      butterflyDIFRadix4Inner th tl limit j i0 i1 i2 i3 a
```

`CompPoly.CPolynomial.NTTFast.Plan.usize_add_one` (theorem, [line 80](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L80))

```lean
theorem usize_add_one (i : USize) (h : i.toNat + 1 < USize.size) :
    (i + 1).toNat = i.toNat + 1
```

`CompPoly.CPolynomial.NTTFast.Plan.boundedUDIF` (definition, [line 85](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L85))

> Machine-word indices for the bounds-proved butterfly loop.

```lean
def boundedUDIF [Add R] [Sub R] [Mul R] (th tl : Array R)
    (limit j i0 i1 i2 i3 : USize) (a : Array R)
    (ht : 2 * limit.toNat ≤ th.size ∧ limit.toNat ≤ tl.size)
    (ha : i0.toNat + (limit.toNat - j.toNat) ≤ a.size ∧
      i1.toNat + (limit.toNat - j.toNat) ≤ a.size ∧
      i2.toNat + (limit.toNat - j.toNat) ≤ a.size ∧
      i3.toNat + (limit.toNat - j.toNat) ≤ a.size)
    (hu : a.size < USize.size ∧ th.size < USize.size) : Array R
```

`CompPoly.CPolynomial.NTTFast.Plan.boundedUDIF_eq` (theorem, [line 129](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L129))

> Machine indices refine the natural-index implementation.

```lean
theorem boundedUDIF_eq [Field R] (th tl : Array R) (limit j i0 i1 i2 i3 : USize) (a : Array R)
    (ht : 2 * limit.toNat ≤ th.size ∧ limit.toNat ≤ tl.size)
    (ha : i0.toNat + (limit.toNat - j.toNat) ≤ a.size ∧
      i1.toNat + (limit.toNat - j.toNat) ≤ a.size ∧
      i2.toNat + (limit.toNat - j.toNat) ≤ a.size ∧
      i3.toNat + (limit.toNat - j.toNat) ≤ a.size)
    (hu : a.size < USize.size ∧ th.size < USize.size) :
    boundedUDIF th tl limit j i0 i1 i2 i3 a ht ha hu =
      boundedDIF th tl limit.toNat j.toNat i0.toNat i1.toNat i2.toNat i3.toNat a ht ha
```

`CompPoly.CPolynomial.NTTFast.Plan.checkedDIF` (definition, [line 160](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L160))

> Use the checked loop for valid ranges, preserving the general API otherwise.

```lean
def checkedDIF [Field R] (th tl : Array R)
    (limit j i0 i1 i2 i3 : Nat) (a : Array R) : Array R
```

`CompPoly.CPolynomial.NTTFast.Plan.checkedDIF_eq` (theorem, [line 176](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L176))

> The range-checked entry point preserves the existing total function.

```lean
theorem checkedDIF_eq [Field R] (th tl : Array R)
    (limit j i0 i1 i2 i3 : Nat) (a : Array R) :
    checkedDIF th tl limit j i0 i1 i2 i3 a =
      butterflyDIFRadix4Inner th tl limit j i0 i1 i2 i3 a
```

`CompPoly.CPolynomial.NTTFast.Plan.checkedBlocks` (definition, [line 192](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L192))

> Process independent radix-four blocks through the checked inner loop.

```lean
def checkedBlocks [Field R] (th tl : Array R) (blockSize quarter blocks block : Nat)
    (a : Array R) : Array R
```

`CompPoly.CPolynomial.NTTFast.Plan.checkedBlocks_eq` (theorem, [line 204](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L204))

> Block traversal retains the original butterfly schedule.

```lean
theorem checkedBlocks_eq [Field R] (th tl : Array R) (blockSize quarter blocks block : Nat)
    (a : Array R) : checkedBlocks th tl blockSize quarter blocks block a =
      butterflyDIFRadix4Blocks th tl blockSize quarter blocks block a
```

`CompPoly.CPolynomial.NTTFast.Plan.size_boundedUDIF` (theorem, [line 215](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L215))

> Machine-index butterflies preserve the array length.

```lean
theorem size_boundedUDIF [Add R] [Sub R] [Mul R] (th tl : Array R)
    (limit j i0 i1 i2 i3 : USize) (a : Array R) (ht) (ha) (hu) :
    (boundedUDIF th tl limit j i0 i1 i2 i3 a ht ha hu).size = a.size
```

`CompPoly.CPolynomial.NTTFast.Plan.stageUBlocksDIF` (definition, [line 230](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L230))

> Machine-index block traversal, with the complete stage range checked once.

```lean
def stageUBlocksDIF [Add R] [Sub R] [Mul R] (th tl : Array R) (q base : USize) (a : Array R)
    (ht : 2 * q.toNat ≤ th.size ∧ q.toNat ≤ tl.size)
    (hu : a.size < USize.size ∧ th.size < USize.size)
    (remaining : Nat) (ha : base.toNat + remaining * (4 * q.toNat) ≤ a.size) : Array R
```

`CompPoly.CPolynomial.NTTFast.Plan.stageUBlocksDIF_eq` (theorem, [line 264](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L264))

> Hoisting range checks preserves the complete block traversal.

```lean
theorem stageUBlocksDIF_eq [Field R] (th tl : Array R) (q base : USize) (a : Array R)
    (ht) (hu) (remaining : Nat) (ha) (block : Nat)
    (hb : base.toNat = block * (4 * q.toNat)) :
    stageUBlocksDIF th tl q base a ht hu remaining ha =
      butterflyDIFRadix4Blocks th tl (4 * q.toNat) q.toNat (block + remaining) block a
```

`CompPoly.CPolynomial.NTTFast.Plan.unitUBlocksDIF` (definition, [line 299](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L299))

> Radix-four blocks with the three unit-twiddle products removed.

```lean
def unitUBlocksDIF [Add R] [Sub R] [Mul R] (w : R) (base : USize) (a : Array R)
    (hu : a.size < USize.size) (remaining : Nat)
    (ha : base.toNat + 4 * remaining ≤ a.size) : Array R
```

`CompPoly.CPolynomial.NTTFast.Plan.unitUBlocksDIF_eq` (theorem, [line 337](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L337))

> Unit-twiddle blocks compute the same checked butterflies.

```lean
theorem unitUBlocksDIF_eq [Field R] (th tl : Array R) (base : USize) (a : Array R)
    (ht : 2 ≤ th.size ∧ 1 ≤ tl.size) (hu : a.size < USize.size ∧ th.size < USize.size)
    (remaining : Nat) (ha : base.toNat + 4 * remaining ≤ a.size)
    (hw : (th.getD 0 0) = 1 ∧ (tl.getD 0 0) = 1) :
    unitUBlocksDIF (th.getD 1 0) base a hu.1 remaining ha =
      stageUBlocksDIF th tl 1 base a (by simpa only [USize.toNat_one] using ht) hu remaining
        (by simpa only [USize.toNat_one, Nat.mul_comm] using ha)
```

`CompPoly.CPolynomial.NTTFast.Plan.stageBlocksDIF` (definition, [line 366](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L366))

> Check a complete radix-four stage before its machine-index traversal.

```lean
def stageBlocksDIF [Field R] [DecidableEq R] (th tl : Array R)
    (blockSize quarter blocks block : Nat) (a : Array R) : Array R
```

`CompPoly.CPolynomial.NTTFast.Plan.stageBlocksDIF_eq` (theorem, [line 392](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L392))

```lean
theorem stageBlocksDIF_eq [Field R] [DecidableEq R] (th tl : Array R)
    (blockSize quarter blocks block : Nat) (a : Array R) :
    stageBlocksDIF th tl blockSize quarter blocks block a =
      checkedBlocks th tl blockSize quarter blocks block a
```

`CompPoly.CPolynomial.NTTFast.Plan.checkedStages` (definition, [line 417](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L417))

> …

```lean
def checkedStages [Field R] [DecidableEq R] (D : NTT.Domain R) (tw : Array (Array R))
    (a : Array R) : Array R
```

`CompPoly.CPolynomial.NTTFast.Plan.checkedStages_eq` (theorem, [line 432](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean#L432))

> …

```lean
theorem checkedStages_eq [Field R] [DecidableEq R] (D : NTT.Domain R)
    (tw : Array (Array R)) (a : Array R) :
    checkedStages D tw a = runStagesDIFRadix4WithTwiddles D tw a
```

## Depends on

- [Planned NTTFast multiplication](plan.md)

## Sources

- [CompPoly/Univariate/NTTFast/Butterfly.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Butterfly.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Butterfly.json)
