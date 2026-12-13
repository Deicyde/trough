---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Plan.butterflyDIFRadix4Inner_append_left, CompPoly.CPolynomial.NTTFast.Plan.butterflyDIFRadix4Inner_append_right, CompPoly.CPolynomial.NTTFast.Plan.butterflyDIFRadix4Blocks_append_left, CompPoly.CPolynomial.NTTFast.Plan.butterflyDIFRadix4Blocks_append_right, CompPoly.CPolynomial.NTTFast.Plan.butterflyDIFRadix4Blocks_append, CompPoly.CPolynomial.NTTFast.Parallel.step, CompPoly.CPolynomial.NTTFast.Parallel.size_step, CompPoly.CPolynomial.NTTFast.Parallel.step_append, CompPoly.CPolynomial.NTTFast.Parallel.runPasses, CompPoly.CPolynomial.NTTFast.Parallel.size_runPasses, CompPoly.CPolynomial.NTTFast.Parallel.runPasses_append, CompPoly.CPolynomial.NTTFast.Parallel.forwardPasses, CompPoly.CPolynomial.NTTFast.Parallel.forwardStages_eq
statement: formalized
proof: formalized
---

# The forward transform as radix-four passes on aligned segments

`CompPoly.Univariate.NTTFast.Parallel`, in [CompPoly/Univariate/NTTFast/Parallel.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean), by Gregor Mitscha-Baude.

> `runPasses` runs the forward transform's fused radix-four passes (`forwardPasses`), and
> `forwardStages_eq` equates them with the checked stage loop. A pass acts independently on aligned
> segments (`runPasses_append`), which the column-parallel model uses to run the leaf layers on
> one row at a time.

`CompPoly.CPolynomial.NTTFast.Plan.butterflyDIFRadix4Inner_append_left` (theorem, [line 45](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L45))

> Butterflies confined to the left array leave the right array unchanged.

```lean
theorem butterflyDIFRadix4Inner_append_left [Field R] (th tl : Array R) (limit j i0 i1 i2 i3 : Nat)
    (a b : Array R)
    (ha : i0 + (limit - j) ≤ a.size ∧ i1 + (limit - j) ≤ a.size ∧
      i2 + (limit - j) ≤ a.size ∧ i3 + (limit - j) ≤ a.size) :
    butterflyDIFRadix4Inner th tl limit j i0 i1 i2 i3 (a ++ b) =
      butterflyDIFRadix4Inner th tl limit j i0 i1 i2 i3 a ++ b
```

`CompPoly.CPolynomial.NTTFast.Plan.butterflyDIFRadix4Inner_append_right` (theorem, [line 69](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L69))

> Shifted butterfly indices operate only on the appended right array.

```lean
theorem butterflyDIFRadix4Inner_append_right [Field R] (th tl : Array R) (limit j i0 i1 i2 i3 : Nat)
    (a b : Array R) :
    butterflyDIFRadix4Inner th tl limit j (a.size + i0) (a.size + i1)
      (a.size + i2) (a.size + i3) (a ++ b) =
      a ++ butterflyDIFRadix4Inner th tl limit j i0 i1 i2 i3 b
```

`CompPoly.CPolynomial.NTTFast.Plan.butterflyDIFRadix4Blocks_append_left` (theorem, [line 86](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L86))

> Complete left-hand blocks leave an appended suffix unchanged.

```lean
theorem butterflyDIFRadix4Blocks_append_left [Field R] (th tl : Array R) (q blocks block : Nat)
    (a b : Array R) (ha : blocks * (4 * q) ≤ a.size) :
    butterflyDIFRadix4Blocks th tl (4 * q) q blocks block (a ++ b) =
      butterflyDIFRadix4Blocks th tl (4 * q) q blocks block a ++ b
```

`CompPoly.CPolynomial.NTTFast.Plan.butterflyDIFRadix4Blocks_append_right` (theorem, [line 107](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L107))

> Offset block traversal agrees with traversal of the right-hand segment.

```lean
theorem butterflyDIFRadix4Blocks_append_right [Field R] (th tl : Array R)
    (q left blocks block : Nat)
    (a b : Array R) (ha : a.size = left * (4 * q)) :
    butterflyDIFRadix4Blocks th tl (4 * q) q (left + blocks) (left + block) (a ++ b) =
      a ++ butterflyDIFRadix4Blocks th tl (4 * q) q blocks block b
```

`CompPoly.CPolynomial.NTTFast.Plan.butterflyDIFRadix4Blocks_append` (theorem, [line 146](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L146))

> Complete aligned blocks can be transformed independently.

```lean
theorem butterflyDIFRadix4Blocks_append [Field R] (th tl : Array R) (q m n : Nat) (a b : Array R)
    (ha : a.size = m * (4 * q)) :
    butterflyDIFRadix4Blocks th tl (4 * q) q (m + n) 0 (a ++ b) =
      butterflyDIFRadix4Blocks th tl (4 * q) q m 0 a ++
        butterflyDIFRadix4Blocks th tl (4 * q) q n 0 b
```

`CompPoly.CPolynomial.NTTFast.Parallel.step` (definition, [line 163](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L163))

> …

```lean
def step [Field R] [DecidableEq R] (tw : Array (Array R)) (low : Nat) (a : Array R) :
    Array R
```

`CompPoly.CPolynomial.NTTFast.Parallel.size_step` (theorem, [line 169](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L169))

```lean
theorem size_step [Field R] [DecidableEq R] (tw : Array (Array R)) (low : Nat)
    (a : Array R) : (step tw low a).size = a.size
```

`CompPoly.CPolynomial.NTTFast.Parallel.step_append` (theorem, [line 175](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L175))

> Aligned segments have no butterfly dependencies across their boundary.

```lean
theorem step_append [Field R] [DecidableEq R] (tw : Array (Array R))
    (low : Nat) (a b : Array R) (ha : 4 * 2 ^ low ∣ a.size)
    (hb : 4 * 2 ^ low ∣ b.size) :
    step tw low (a ++ b) = step tw low a ++ step tw low b
```

`CompPoly.CPolynomial.NTTFast.Parallel.runPasses` (definition, [line 188](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L188))

> …

```lean
def runPasses [Field R] [DecidableEq R]
    (tw : Array (Array R)) (passes : List Nat) (a : Array R) : Array R
```

`CompPoly.CPolynomial.NTTFast.Parallel.size_runPasses` (theorem, [line 192](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L192))

```lean
theorem size_runPasses [Field R] [DecidableEq R]
    (tw : Array (Array R)) (passes : List Nat) (a : Array R) :
    (runPasses tw passes a).size = a.size
```

`CompPoly.CPolynomial.NTTFast.Parallel.runPasses_append` (theorem, [line 202](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L202))

> An aligned sequence of stages can run independently on each segment.

```lean
theorem runPasses_append [Field R] [DecidableEq R] (tw : Array (Array R))
    (passes : List Nat) (a b : Array R)
    (h : ∀ low ∈ passes, 4 * 2 ^ low ∣ a.size ∧ 4 * 2 ^ low ∣ b.size) :
    runPasses tw passes (a ++ b) = runPasses tw passes a ++ runPasses tw passes b
```

`CompPoly.CPolynomial.NTTFast.Parallel.forwardPasses` (definition, [line 223](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L223))

> Descending fused passes for a forward transform.

```lean
def forwardPasses [Field R] (D : NTT.Domain R) : List Nat
```

`CompPoly.CPolynomial.NTTFast.Parallel.forwardStages_eq` (theorem, [line 248](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean#L248))

> Splitting forward passes retains the checked stage loop, including odd logs.

```lean
theorem forwardStages_eq [Field R] [DecidableEq R] (D : NTT.Domain R)
    (tw : Array (Array R)) (a : Array R) (ha : a.size = D.n) :
    (if D.logN % 2 = 1 then
      Plan.butterflyStageDIFWithTwiddles D 0 (tw.getD 0 #[])
        (runPasses tw (forwardPasses D) a)
    else runPasses tw (forwardPasses D) a) = Plan.checkedStages D tw a
```

## Depends on

- [Bounds-proved radix-four DIF butterflies](butterfly.md)

## Proof depends on

- [Basic NTTFast correctness facts](correctness/basic.md)

## Sources

- [CompPoly/Univariate/NTTFast/Parallel.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Parallel.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Parallel.json)
