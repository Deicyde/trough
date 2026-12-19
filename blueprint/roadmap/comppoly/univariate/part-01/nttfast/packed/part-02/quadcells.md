---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.quadCells, CompPoly.CPolynomial.NTTFast.Packed.size_quadCells, CompPoly.CPolynomial.NTTFast.Packed.getD_quadCells, CompPoly.CPolynomial.NTTFast.Packed.butterflyDIFRadix4Inner_eq_quadCells, CompPoly.CPolynomial.NTTFast.Packed.quadCells_add
statement: formalized
proof: formalized
---

# Explicit-length batches of independent radix-four cells

`CompPoly.Univariate.NTTFast.Packed.QuadCells`, in [CompPoly/Univariate/NTTFast/Packed/QuadCells.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/QuadCells.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.quadCells` (definition, [line 18](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/QuadCells.lean#L18))

> Execute an explicit number of cells while keeping the twiddle stride fixed.

```lean
def quadCells [Zero R] [Add R] [Sub R] [Mul R]
    (th tl : Array R) (q j i0 i1 i2 i3 : Nat) (a : Array R) : Nat → Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.size_quadCells` (theorem, [line 28](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/QuadCells.lean#L28))

> Executing a batch preserves the working array's size.

```lean
theorem size_quadCells [Zero R] [Add R] [Sub R] [Mul R]
    (th tl : Array R) (q j i0 i1 i2 i3 : Nat) (a : Array R) (count : Nat) :
    (quadCells th tl q j i0 i1 i2 i3 a count).size = a.size
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_quadCells` (theorem, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/QuadCells.lean#L36))

> A disjoint batch has the independent-cell coordinate formula.

```lean
theorem getD_quadCells [Field R] (th tl : Array R) (q j i0 i1 i2 i3 : Nat)
    (a : Array R) (count : Nat) (hs : i3 + count ≤ a.size)
    (h01 : i0 + count ≤ i1) (h12 : i1 + count ≤ i2)
    (h23 : i2 + count ≤ i3) (k : Nat) :
    (quadCells th tl q j i0 i1 i2 i3 a count).getD k 0 =
      quadValue th tl q j i0 i1 i2 i3 count a k
```

`CompPoly.CPolynomial.NTTFast.Packed.butterflyDIFRadix4Inner_eq_quadCells` (theorem, [line 50](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/QuadCells.lean#L50))

> The ordinary inner loop executes exactly its remaining number of cells.

```lean
theorem butterflyDIFRadix4Inner_eq_quadCells [Field R] (th tl : Array R)
    (q j i0 i1 i2 i3 : Nat) (a : Array R) :
    Plan.butterflyDIFRadix4Inner th tl q j i0 i1 i2 i3 a =
      quadCells th tl q j i0 i1 i2 i3 a (q - j)
```

`CompPoly.CPolynomial.NTTFast.Packed.quadCells_add` (theorem, [line 68](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/QuadCells.lean#L68))

> Splitting a batch after a fixed number of cells changes only the loop counters.

```lean
theorem quadCells_add [Zero R] [Add R] [Sub R] [Mul R] (th tl : Array R)
    (q j i0 i1 i2 i3 : Nat) (a : Array R) (left right : Nat) :
    quadCells th tl q j i0 i1 i2 i3 a (left + right) =
      quadCells th tl q (j + left) (i0 + left) (i1 + left) (i2 + left) (i3 + left)
        (quadCells th tl q j i0 i1 i2 i3 a left) right
```

## Depends on

- [Coordinate semantics of independent radix-four DIF cells](radix4lemmas.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/QuadCells.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/QuadCells.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.QuadCells.json)
