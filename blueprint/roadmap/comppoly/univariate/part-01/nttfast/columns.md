---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Columns.copyGo, CompPoly.CPolynomial.NTTFast.Columns.copyRange, CompPoly.CPolynomial.NTTFast.Columns.columnCount, CompPoly.CPolynomial.NTTFast.Columns.gatherRows, CompPoly.CPolynomial.NTTFast.Columns.columnPasses, CompPoly.CPolynomial.NTTFast.Columns.columnTask, CompPoly.CPolynomial.NTTFast.Columns.lastPair, CompPoly.CPolynomial.NTTFast.Columns.leafPasses
statement: formalized
proof: formalized
---

# The column-parallel transform on field arrays

`CompPoly.Univariate.NTTFast.Columns`, in [CompPoly/Univariate/NTTFast/Columns.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Columns.lean), by Gregor Mitscha-Baude.

> A transform of `2 ^ logN` coefficients is viewed as sixteen rows of `M = 2 ^ (logN - 4)`
> columns. Its top four layers act independently on every column: `columnTask` runs the two top
> radix-four passes on a column range of the sixteen rows, with the matching twiddle columns, and
> `leafPasses` runs the remaining layers on one row. These field-array functions are the model
> that the packed column transform (`Packed/Columns.lean`) is proved against.

`CompPoly.CPolynomial.NTTFast.Columns.copyGo` (definition, [line 25](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Columns.lean#L25))

> Copy entries `k, …, cnt - 1` of a range of `src` into a range of `dst`.

```lean
def copyGo (src : @& Array α) (si di cnt k : USize) (dst : Array α)
    (_hk : k ≤ cnt) (hs : si.toNat + cnt.toNat ≤ src.size) (hd : di.toNat + cnt.toNat ≤ dst.size)
    (hu : src.size < USize.size ∧ dst.size < USize.size) : Array α
```

`CompPoly.CPolynomial.NTTFast.Columns.copyRange` (definition, [line 50](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Columns.lean#L50))

> Copy `cnt` entries of `src` from `si` into `dst` from `di`; out-of-range copies do nothing.

```lean
def copyRange (src : @& Array α) (si : Nat) (dst : Array α) (di cnt : Nat) : Array α
```

`CompPoly.CPolynomial.NTTFast.Columns.columnCount` (definition, [line 61](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Columns.lean#L61))

> The number of column tasks: sixteen, but at least 256 columns each. Narrower columns keep a
> task's rows and gathered twiddles in L2 at every worker count.

```lean
def columnCount (logN : Nat) : Nat
```

`CompPoly.CPolynomial.NTTFast.Columns.gatherRows` (definition, [line 65](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Columns.lean#L65))

> Rows `0, …, r - 1` of a matrix with rows of length `M`, restricted to the columns
> `j0, …, j0 + cs - 1`, as a row-major `r × cs` array.

```lean
def gatherRows [Zero α] (src : @& Array α) (M j0 cs r : Nat) : Array α
```

`CompPoly.CPolynomial.NTTFast.Columns.columnPasses` (definition, [line 70](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Columns.lean#L70))

> The top two radix-four passes of a `16 × M` transform on columns `j0, …, j0 + cs - 1`.

```lean
def columnPasses [Field R] [DecidableEq R] (a : Array R)
    (tw : @& Array (Array R)) (logN M cs j0 : Nat) : Array R
```

`CompPoly.CPolynomial.NTTFast.Columns.columnTask` (definition, [line 78](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Columns.lean#L78))

> The top two radix-four passes of a `16 × M` transform on columns `j0, …, j0 + cs - 1`.

```lean
def columnTask [Field R] [DecidableEq R] (x : @& Array R)
    (tw : @& Array (Array R)) (logN M cs j0 : Nat) : Array R
```

`CompPoly.CPolynomial.NTTFast.Columns.lastPair` (definition, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Columns.lean#L83))

> The final radix-two layer of an odd-size transform: butterflies on adjacent pairs.

```lean
def lastPair [Field R] (tw0 : Array R) (a : Array R) : Array R
```

`CompPoly.CPolynomial.NTTFast.Columns.leafPasses` (definition, [line 87](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Columns.lean#L87))

> The leaf's remaining layers: radix-four passes, then the radix-two layer of an odd size.

```lean
def leafPasses [Field R] [DecidableEq R] (tw : @& Array (Array R))
    (rest : List Nat) (odd : Bool) (a : Array R) : Array R
```

## Depends on

- [The forward transform as radix-four passes on aligned segments](parallel.md)

## Sources

- [CompPoly/Univariate/NTTFast/Columns.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Columns.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Columns.json)
