---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Native.gatherWords, CompPoly.CPolynomial.NTTFast.Packed.Native.columnWords, CompPoly.CPolynomial.NTTFast.Packed.Native.leafWords, CompPoly.CPolynomial.NTTFast.Packed.Native.runColumns, CompPoly.CPolynomial.NTTFast.Packed.Native.run
statement: formalized
proof: formalized
---

# The packed column-parallel transform

`CompPoly.Univariate.NTTFast.Packed.Columns`, in [CompPoly/Univariate/NTTFast/Packed/Columns.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Columns.lean), by Gregor Mitscha-Baude.

> The packed transform runs the column pipeline modeled by `Columns` on packed words throughout:
> column tasks run the top two radix-four passes of the transform, viewed as a `16 × M` matrix, on
> their columns; sixteen leaf tasks run the remaining layers of one row each with `leafNatural`,
> which also reverses and scales it; and `naturalLeaves` interleaves the leaves into natural order.

`CompPoly.CPolynomial.NTTFast.Packed.Native.gatherWords` (definition, [line 28](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Columns.lean#L28))

> Words `j0, …, j0 + cs - 1` of rows `0, …, r - 1` of a row-major matrix with rows of `M`
> words, as an `r × cs` matrix.

```lean
def gatherWords (src : @& ByteArray) (M j0 cs r : Nat) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.columnWords` (definition, [line 34](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Columns.lean#L34))

> The top two radix-four passes of a `16 × M` transform on columns `j0, …, j0 + cs - 1`.

```lean
def columnWords (p : ℕ) [Mont32Field p] (tw : @& Array ByteArray) (logN M cs j0 : Nat)
    (x : @& ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.leafWords` (definition, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Columns.lean#L42))

> Row `l` of the column results, in column order.

```lean
def leafWords (cols : @& Array ByteArray) (cs l : Nat) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.runColumns` (definition, [line 50](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Columns.lean#L50))

> The column-parallel transform of `2 ^ logN` packed words: `S` column tasks run the top two
> radix-four passes, sixteen leaf tasks the remaining layers in natural order, and sixteen tasks
> interleave the leaves.

```lean
def runColumns (p : ℕ) [Mont32Field p] (tw : Array ByteArray) (logN S : Nat) (nInv : UInt32)
    (inverse : Bool)
    (a : ByteArray) : ByteArray
```

`CompPoly.CPolynomial.NTTFast.Packed.Native.run` (definition, [line 63](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Columns.lean#L63))

> The complete transform of `2 ^ logN` packed words in natural order: if `parallel`, the column
> transform from `2 ^ 15` words, otherwise one leaf.

```lean
def run (p : ℕ) [Mont32Field p] (tw : Array ByteArray) (logN : Nat) (parallel : Bool)
    (nInv : UInt32) (inverse : Bool)
    (a : ByteArray) : ByteArray
```

## Depends on

- [Task graphs](../../../../../data/tasks.md)
- [The column-parallel transform on field arrays](../../columns.md)
- [Fused final leaf layers and leaf reversal](../part-02/nativelast.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Columns.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Columns.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Columns.json)
