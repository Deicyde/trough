---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Columns.uget_eq_getD, CompPoly.CPolynomial.NTTFast.Columns.getD_uset, CompPoly.CPolynomial.NTTFast.Columns.copyGo_spec, CompPoly.CPolynomial.NTTFast.Columns.copyRange_getD, CompPoly.CPolynomial.NTTFast.Columns.size_copyGo, CompPoly.CPolynomial.NTTFast.Columns.size_copyRange, CompPoly.CPolynomial.NTTFast.Columns.foldl_rows_spec, CompPoly.CPolynomial.NTTFast.Columns.gatherRows_spec, CompPoly.CPolynomial.NTTFast.Columns.qsel, CompPoly.CPolynomial.NTTFast.Columns.inner_getD, CompPoly.CPolynomial.NTTFast.Columns.inner_frame, CompPoly.CPolynomial.NTTFast.Columns.blocks_getD, CompPoly.CPolynomial.NTTFast.Columns.passA_getD, CompPoly.CPolynomial.NTTFast.Columns.passB_getD, CompPoly.CPolynomial.NTTFast.Columns.ColAgree, CompPoly.CPolynomial.NTTFast.Columns.passA_col, CompPoly.CPolynomial.NTTFast.Columns.passB_col, CompPoly.CPolynomial.NTTFast.Columns.size_stageBlocksDIF, CompPoly.CPolynomial.NTTFast.Columns.topPasses, CompPoly.CPolynomial.NTTFast.Columns.columnTask_col, CompPoly.CPolynomial.NTTFast.Columns.getD_set!, CompPoly.CPolynomial.NTTFast.Columns.getD_extract, CompPoly.CPolynomial.NTTFast.Columns.runPasses_extract, CompPoly.CPolynomial.NTTFast.Columns.getD_of_size_le, CompPoly.CPolynomial.NTTFast.Columns.pairValue, CompPoly.CPolynomial.NTTFast.Columns.butterflyDIFBlocks_pairs_getD, CompPoly.CPolynomial.NTTFast.Columns.lastPair_getD, CompPoly.CPolynomial.NTTFast.Columns.size_lastPair, CompPoly.CPolynomial.NTTFast.Columns.lastPair_extract, CompPoly.CPolynomial.NTTFast.Columns.leafPasses_extract, CompPoly.CPolynomial.NTTFast.Columns.runPasses_topPasses, CompPoly.CPolynomial.NTTFast.Columns.lastPair_eq, CompPoly.CPolynomial.NTTFast.Columns.leafPasses_topPasses, CompPoly.CPolynomial.NTTFast.Columns.dvd_of_mem_forwardPasses_drop
statement: formalized
proof: formalized
---

# Correctness of the column-parallel transform

`CompPoly.Univariate.NTTFast.ColumnsCorrectness`, in [CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean), by Gregor Mitscha-Baude.

> The copies are characterized by their entries. Each radix-four pass has a coordinate formula
> in row/column form, so the top two passes commute with gathering a column range: the column
> tasks compute exactly the gathered columns of the global passes.

`CompPoly.CPolynomial.NTTFast.Columns.uget_eq_getD` (theorem, [line 30](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L30))

> An unchecked read is the entry at its index.

```lean
theorem uget_eq_getD (a : Array α) (j : USize) (h : j.toNat < a.size) (d : α) (n : Nat)
    (hn : j.toNat = n) : a.uget j h = a.getD n d
```

`CompPoly.CPolynomial.NTTFast.Columns.getD_uset` (theorem, [line 37](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L37))

> An unchecked write changes exactly its index.

```lean
theorem getD_uset (a : Array α) (j : USize) (v : α) (h : j.toNat < a.size) (i : Nat) (d : α) :
    (a.uset j v h).getD i d = if j.toNat = i then v else a.getD i d
```

`CompPoly.CPolynomial.NTTFast.Columns.copyGo_spec` (theorem, [line 43](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L43))

> The copy loop keeps the size and writes the remaining range.

```lean
theorem copyGo_spec (src : Array α) (si di cnt : USize) (d : α) :
    ∀ (m : Nat) (k : USize) (dst : Array α) (hk hs hd hu), cnt.toNat - k.toNat = m →
      (copyGo src si di cnt k dst hk hs hd hu).size = dst.size ∧
      ∀ i, (copyGo src si di cnt k dst hk hs hd hu).getD i d =
        if di.toNat + k.toNat ≤ i ∧ i < di.toNat + cnt.toNat then
          src.getD (si.toNat + (i - di.toNat)) d
        else dst.getD i d
```

`CompPoly.CPolynomial.NTTFast.Columns.copyRange_getD` (theorem, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L83))

> A guarded range copy writes exactly its range.

```lean
theorem copyRange_getD (src : Array α) (si : Nat) (dst : Array α) (di cnt : Nat) (d : α)
    (h : si + cnt ≤ src.size ∧ di + cnt ≤ dst.size ∧ src.size < USize.size ∧
      dst.size < USize.size) (i : Nat) :
    (copyRange src si dst di cnt).getD i d =
      if di ≤ i ∧ i < di + cnt then src.getD (si + (i - di)) d else dst.getD i d
```

`CompPoly.CPolynomial.NTTFast.Columns.size_copyGo` (theorem, [line 99](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L99))

> The copy loop keeps the destination size.

```lean
theorem size_copyGo (src : Array α) (si di cnt : USize) :
    ∀ (m : Nat) (k : USize) (dst : Array α) (hk hs hd hu), cnt.toNat - k.toNat = m →
      (copyGo src si di cnt k dst hk hs hd hu).size = dst.size
```

`CompPoly.CPolynomial.NTTFast.Columns.size_copyRange` (theorem, [line 121](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L121))

> A range copy keeps the destination size.

```lean
theorem size_copyRange (src : Array α) (si : Nat) (dst : Array α) (di cnt : Nat) :
    (copyRange src si dst di cnt).size = dst.size
```

`CompPoly.CPolynomial.NTTFast.Columns.foldl_rows_spec` (theorem, [line 129](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L129))

> Filling row `k` of a fresh `r × cs` array by `op k`, for every `k < r`.

```lean
theorem foldl_rows_spec [Zero α] (op : Nat → Array α → Array α) (val : Nat → Nat → α)
    (cs r : Nat) (hop : ∀ k < r, ∀ acc : Array α, acc.size = r * cs →
      (op k acc).size = r * cs ∧ ∀ i, (op k acc).getD i 0 =
        if k * cs ≤ i ∧ i < k * cs + cs then val k (i - k * cs) else acc.getD i 0) :
    ((List.range r).foldl (fun acc k ↦ op k acc) (Array.replicate (r * cs) 0)).size = r * cs ∧
      ∀ k < r, ∀ c < cs,
        ((List.range r).foldl (fun acc k ↦ op k acc) (Array.replicate (r * cs) 0)).getD
          (k * cs + c) 0 = val k c
```

`CompPoly.CPolynomial.NTTFast.Columns.gatherRows_spec` (theorem, [line 165](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L165))

> Gathered rows have the requested shape and entries.

```lean
theorem gatherRows_spec [Zero α] (src : Array α) (M j0 cs r : Nat)
    (hsrc : ∀ k < r, k * M + j0 + cs ≤ src.size)
    (hu : src.size < USize.size ∧ r * cs < USize.size) :
    (gatherRows src M j0 cs r).size = r * cs ∧
      ∀ k < r, ∀ c < cs, (gatherRows src M j0 cs r).getD (k * cs + c) 0 =
        src.getD (k * M + (j0 + c)) 0
```

`CompPoly.CPolynomial.NTTFast.Columns.qsel` (definition, [line 181](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L181))

> Component `t` of a radix-four cell's outputs.

```lean
def qsel (t : Nat) (o : R × R × R × R) : R
```

`CompPoly.CPolynomial.NTTFast.Columns.inner_getD` (theorem, [line 190](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L190))

> Output `t` at lane `o` of one block of radix-four cells.

```lean
theorem inner_getD [Field R] (th tl : Array R) (q base : Nat) (a : Array R)
    (hs : base + 4 * q ≤ a.size) (t o : Nat) (ht : t < 4) (ho : o < q) :
    (Plan.butterflyDIFRadix4Inner th tl q 0 base (base + q) (base + 2 * q) (base + 3 * q)
      a).getD (base + t * q + o) 0 =
      qsel t (quadOutputs (th.getD o 0) (th.getD (o + q) 0) (tl.getD o 0) (a.getD (base + o) 0)
        (a.getD (base + q + o) 0) (a.getD (base + 2 * q + o) 0) (a.getD (base + 3 * q + o) 0))
```

`CompPoly.CPolynomial.NTTFast.Columns.inner_frame` (theorem, [line 214](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L214))

> One block of radix-four cells leaves every entry outside the block unchanged.

```lean
theorem inner_frame [Field R] (th tl : Array R) (q base : Nat) (a : Array R)
    (hs : base + 4 * q ≤ a.size) (k : Nat) (hk : k < base ∨ base + 4 * q ≤ k) :
    (Plan.butterflyDIFRadix4Inner th tl q 0 base (base + q) (base + 2 * q) (base + 3 * q)
      a).getD k 0 = a.getD k 0
```

`CompPoly.CPolynomial.NTTFast.Columns.blocks_getD` (theorem, [line 227](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L227))

> Coordinates of a run of radix-four blocks of `4 * q` entries: output `t` at lane `o` of
> block `b ≥ block` is the cell of block `b`'s quarters; earlier blocks are unchanged.

```lean
theorem blocks_getD [Field R] (th tl : Array R) (q blocks : Nat) :
    ∀ (block : Nat) (a : Array R), a.size = blocks * (4 * q) →
      (∀ b, block ≤ b → b < blocks → ∀ t < 4, ∀ o < q,
        (Plan.butterflyDIFRadix4Blocks th tl (4 * q) q blocks block a).getD
          (b * (4 * q) + t * q + o) 0 =
        qsel t (quadOutputs (th.getD o 0) (th.getD (o + q) 0) (tl.getD o 0)
          (a.getD (b * (4 * q) + o) 0) (a.getD (b * (4 * q) + q + o) 0)
          (a.getD (b * (4 * q) + 2 * q + o) 0) (a.getD (b * (4 * q) + 3 * q + o) 0))) ∧
      ∀ k < block * (4 * q),
        (Plan.butterflyDIFRadix4Blocks th tl (4 * q) q blocks block a).getD k 0 = a.getD k 0
```

`CompPoly.CPolynomial.NTTFast.Columns.passA_getD` (theorem, [line 271](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L271))

> The first top pass in row/column coordinates: sixteen rows of length `L`, entry
> `(4 u + v, col)` is output `u` of the cell on rows `v, v + 4, v + 8, v + 12`.

```lean
theorem passA_getD [Field R] [DecidableEq R] (th tl Z : Array R) (L : Nat)
    (hZ : Z.size = 16 * L) (u v col : Nat) (hu : u < 4) (hv : v < 4) (hc : col < L) :
    (Plan.stageBlocksDIF th tl (4 * (4 * L)) (4 * L) 1 0 Z).getD ((4 * u + v) * L + col) 0 =
      qsel u (quadOutputs (th.getD (v * L + col) 0) (th.getD ((v + 4) * L + col) 0)
        (tl.getD (v * L + col) 0) (Z.getD (v * L + col) 0) (Z.getD ((v + 4) * L + col) 0)
        (Z.getD ((v + 8) * L + col) 0) (Z.getD ((v + 12) * L + col) 0))
```

`CompPoly.CPolynomial.NTTFast.Columns.passB_getD` (theorem, [line 292](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L292))

> The second top pass in row/column coordinates: entry `(4 u + v, col)` is output `v` of
> the cell on rows `4 u, …, 4 u + 3`.

```lean
theorem passB_getD [Field R] [DecidableEq R] (th tl Z : Array R) (L : Nat)
    (hZ : Z.size = 16 * L) (u v col : Nat) (hu : u < 4) (hv : v < 4) (hc : col < L) :
    (Plan.stageBlocksDIF th tl (4 * L) L 4 0 Z).getD ((4 * u + v) * L + col) 0 =
      qsel v (quadOutputs (th.getD (0 * L + col) 0) (th.getD (1 * L + col) 0)
        (tl.getD (0 * L + col) 0)
        (Z.getD (4 * u * L + col) 0) (Z.getD ((4 * u + 1) * L + col) 0)
        (Z.getD ((4 * u + 2) * L + col) 0) (Z.getD ((4 * u + 3) * L + col) 0))
```

`CompPoly.CPolynomial.NTTFast.Columns.ColAgree` (definition, [line 311](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L311))

> `l` holds rows `0, …, rows - 1` of the `M`-column matrix `g`, restricted to the columns
> `j0, …, j0 + cs - 1`.

```lean
def ColAgree [Zero α] (l g : Array α) (rows cs M j0 : Nat) : Prop
```

`CompPoly.CPolynomial.NTTFast.Columns.passA_col` (theorem, [line 315](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L315))

> The first top pass commutes with restricting to a column range.

```lean
theorem passA_col [Field R] [DecidableEq R] (thl tll Zl thg tlg Zg : Array R) (cs M j0 : Nat)
    (hl : Zl.size = 16 * cs) (hg : Zg.size = 16 * M) (hj : j0 + cs ≤ M)
    (hZ : ColAgree Zl Zg 16 cs M j0) (hth : ColAgree thl thg 8 cs M j0)
    (htl : ColAgree tll tlg 4 cs M j0) :
    ColAgree (Plan.stageBlocksDIF thl tll (4 * (4 * cs)) (4 * cs) 1 0 Zl)
      (Plan.stageBlocksDIF thg tlg (4 * (4 * M)) (4 * M) 1 0 Zg) 16 cs M j0
```

`CompPoly.CPolynomial.NTTFast.Columns.passB_col` (theorem, [line 330](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L330))

> The second top pass commutes with restricting to a column range.

```lean
theorem passB_col [Field R] [DecidableEq R] (thl tll Zl thg tlg Zg : Array R) (cs M j0 : Nat)
    (hl : Zl.size = 16 * cs) (hg : Zg.size = 16 * M) (hj : j0 + cs ≤ M)
    (hZ : ColAgree Zl Zg 16 cs M j0) (hth : ColAgree thl thg 2 cs M j0)
    (htl : ColAgree tll tlg 1 cs M j0) :
    ColAgree (Plan.stageBlocksDIF thl tll (4 * cs) cs 4 0 Zl)
      (Plan.stageBlocksDIF thg tlg (4 * M) M 4 0 Zg) 16 cs M j0
```

`CompPoly.CPolynomial.NTTFast.Columns.size_stageBlocksDIF` (theorem, [line 344](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L344))

```lean
theorem size_stageBlocksDIF [Field R] [DecidableEq R] (th tl : Array R)
    (blockSize quarter blocks block : Nat) (a : Array R) :
    (Plan.stageBlocksDIF th tl blockSize quarter blocks block a).size = a.size
```

`CompPoly.CPolynomial.NTTFast.Columns.topPasses` (definition, [line 350](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L350))

> The top two passes of the whole transform, as a function of the input.

```lean
def topPasses [Field R] [DecidableEq R] (tw : Array (Array R)) (logN : Nat) (x : Array R) :
    Array R
```

`CompPoly.CPolynomial.NTTFast.Columns.columnTask_col` (theorem, [line 355](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L355))

> A column task computes its column range of the top two passes.

```lean
theorem columnTask_col [Field R] [DecidableEq R] (x : Array R) (tw : Array (Array R))
    (logN cs j0 : Nat) (h4 : 4 ≤ logN) (hx : x.size = 2 ^ logN)
    (htw : ∀ s < logN, (tw.getD s #[]).size = 2 ^ s) (hu : 2 ^ logN < USize.size)
    (hj : j0 + cs ≤ 2 ^ (logN - 4)) :
    (columnTask x tw logN (2 ^ (logN - 4)) cs j0).size = 16 * cs ∧
      ColAgree (columnTask x tw logN (2 ^ (logN - 4)) cs j0) (topPasses tw logN x) 16 cs
        (2 ^ (logN - 4)) j0
```

`CompPoly.CPolynomial.NTTFast.Columns.getD_set!` (theorem, [line 418](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L418))

```lean
theorem getD_set! (a : Array α) (i : Nat) (v : α) (k : Nat) (d : α) :
    (a.set! i v).getD k d = if i = k ∧ i < a.size then v else a.getD k d
```

`CompPoly.CPolynomial.NTTFast.Columns.getD_extract` (theorem, [line 431](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L431))

```lean
theorem getD_extract [Zero α] (a : Array α) (i j k : Nat) (hk : k < j - i) (hj : j ≤ a.size) :
    (a.extract i j).getD k 0 = a.getD (i + k) 0
```

`CompPoly.CPolynomial.NTTFast.Columns.runPasses_extract` (theorem, [line 437](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L437))

> Later passes run independently on each aligned block of `M` entries.

```lean
theorem runPasses_extract [Field R] [DecidableEq R] (tw : Array (Array R)) (rest : List Nat)
    (Y : Array R) (M k l : Nat) (hY : Y.size = k * M) (hl : l < k)
    (hrest : ∀ low ∈ rest, 4 * 2 ^ low ∣ M) :
    Parallel.runPasses tw rest (Y.extract (l * M) ((l + 1) * M)) =
      (Parallel.runPasses tw rest Y).extract (l * M) ((l + 1) * M)
```

`CompPoly.CPolynomial.NTTFast.Columns.getD_of_size_le` (theorem, [line 481](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L481))

```lean
theorem getD_of_size_le [Zero α] (a : Array α) (k : Nat) (hk : a.size ≤ k) : a.getD k 0 = 0
```

> ### The radix-two layer of odd sizes

`CompPoly.CPolynomial.NTTFast.Columns.pairValue` (definition, [line 487](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L487))

> The value of entry `k` after the pair butterflies of `a`.

```lean
def pairValue [Field R] (tw0 : Array R) (a : Array R) (k : Nat) : R
```

`CompPoly.CPolynomial.NTTFast.Columns.butterflyDIFBlocks_pairs_getD` (theorem, [line 491](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L491))

```lean
theorem butterflyDIFBlocks_pairs_getD [Field R] (tw0 : Array R) (a : Array R) :
    ∀ (n block : Nat) (acc : Array R), n = (a.size / 2) - block →
      acc.size = a.size → (∀ k, 2 * block ≤ k → acc.getD k 0 = a.getD k 0) →
      ∀ k, (Plan.butterflyDIFBlocks tw0 2 1 (a.size / 2) block acc).getD k 0 =
        if 2 * block ≤ k ∧ k < 2 * (a.size / 2) then pairValue tw0 a k else acc.getD k 0
```

`CompPoly.CPolynomial.NTTFast.Columns.lastPair_getD` (theorem, [line 547](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L547))

```lean
theorem lastPair_getD [Field R] (tw0 a : Array R) (k : Nat) :
    (Columns.lastPair tw0 a).getD k 0 =
      if k < 2 * (a.size / 2) then pairValue tw0 a k else a.getD k 0
```

`CompPoly.CPolynomial.NTTFast.Columns.size_lastPair` (theorem, [line 553](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L553))

```lean
theorem size_lastPair [Field R] (tw0 a : Array R) :
    (Columns.lastPair tw0 a).size = a.size
```

`CompPoly.CPolynomial.NTTFast.Columns.lastPair_extract` (theorem, [line 558](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L558))

> Pair butterflies on an even-aligned slice are the slice of the pair butterflies.

```lean
theorem lastPair_extract [Field R] (tw0 Y : Array R) (i j : Nat) (hi : i % 2 = 0)
    (hj : j % 2 = 0) (hij : i ≤ j) (hjY : j ≤ Y.size) :
    Columns.lastPair tw0 (Y.extract i j) = (Columns.lastPair tw0 Y).extract i j
```

`CompPoly.CPolynomial.NTTFast.Columns.leafPasses_extract` (theorem, [line 580](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L580))

> The leaf layers of block `l` are block `l` of the leaf layers of the whole array.

```lean
theorem leafPasses_extract [Field R] [DecidableEq R] (tw : Array (Array R)) (rest : List Nat)
    (odd : Bool) (Y : Array R) (M k l : Nat) (hY : Y.size = k * M) (hl : l < k)
    (hM : M % 2 = 0) (hrest : ∀ low ∈ rest, 4 * 2 ^ low ∣ M) :
    leafPasses tw rest odd (Y.extract (l * M) ((l + 1) * M)) =
      (leafPasses tw rest odd Y).extract (l * M) ((l + 1) * M)
```

`CompPoly.CPolynomial.NTTFast.Columns.runPasses_topPasses` (theorem, [line 595](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L595))

> The first two forward passes are the column transform's top passes.

```lean
theorem runPasses_topPasses [Field R] [DecidableEq R] (D : NTT.Domain R) (tw : Array (Array R))
    (a : Array R) (h4 : 4 ≤ D.logN) :
    Parallel.runPasses tw ((Parallel.forwardPasses D).drop 2)
      (Columns.topPasses tw D.logN a) =
        Parallel.runPasses tw (Parallel.forwardPasses D) a
```

`CompPoly.CPolynomial.NTTFast.Columns.lastPair_eq` (theorem, [line 610](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L610))

> The pair butterflies of an odd transform are its last radix-two stage.

```lean
theorem lastPair_eq [Field R] (D : NTT.Domain R) (tw0 a : Array R) (ha : a.size = D.n) :
    Columns.lastPair tw0 a = Plan.butterflyStageDIFWithTwiddles D 0 tw0 a
```

`CompPoly.CPolynomial.NTTFast.Columns.leafPasses_topPasses` (theorem, [line 616](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L616))

> The leaf layers after the top passes complete the scalar forward stages.

```lean
theorem leafPasses_topPasses [Field R] [DecidableEq R] (D : NTT.Domain R) (tw : Array (Array R))
    (a : Array R) (ha : a.size = D.n) (h4 : 4 ≤ D.logN) :
    Columns.leafPasses tw ((Parallel.forwardPasses D).drop 2) (D.logN % 2 == 1)
      (Columns.topPasses tw D.logN a) = Plan.checkedStages D tw a
```

`CompPoly.CPolynomial.NTTFast.Columns.dvd_of_mem_forwardPasses_drop` (theorem, [line 629](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean#L629))

> Every leaf pass after the top two divides a `2 ^ (logN - 4)`-entry leaf into whole blocks.

```lean
theorem dvd_of_mem_forwardPasses_drop [Field R] (D : NTT.Domain R) (low : Nat)
    (hlow : low ∈ (Parallel.forwardPasses D).drop 2) : 4 * 2 ^ low ∣ 2 ^ (D.logN - 4)
```

## Depends on

- [The column-parallel transform on field arrays](columns.md)
- [Coordinate semantics of independent radix-four DIF cells](packed/part-02/radix4lemmas.md)

## Sources

- [CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/ColumnsCorrectness.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.ColumnsCorrectness.json)
