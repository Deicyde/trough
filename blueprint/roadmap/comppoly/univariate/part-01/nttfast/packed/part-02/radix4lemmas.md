---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.quadOutputs, CompPoly.CPolynomial.NTTFast.Packed.quadAt, CompPoly.CPolynomial.NTTFast.Packed.quadValue, CompPoly.CPolynomial.NTTFast.Packed.getD_butterflyDIFRadix4Inner
statement: formalized
proof: formalized
---

# Coordinate semantics of independent radix-four DIF cells

`CompPoly.Univariate.NTTFast.Packed.Radix4Lemmas`, in [CompPoly/Univariate/NTTFast/Packed/Radix4Lemmas.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix4Lemmas.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.quadOutputs` (definition, [line 17](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix4Lemmas.lean#L17))

> The four scalar outputs of two adjacent DIF layers.

```lean
def quadOutputs [Add R] [Sub R] [Mul R] (w0 w1 w : R) (x0 x1 x2 x3 : R) : R × R × R × R
```

`CompPoly.CPolynomial.NTTFast.Packed.quadAt` (definition, [line 25](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix4Lemmas.lean#L25))

> One independent cell reads four input coordinates at the same lane offset.

```lean
def quadAt [Zero R] [Add R] [Sub R] [Mul R] (th tl : Array R) (q j i0 i1 i2 i3 : Nat)
    (a : Array R) (offset : Nat) : R × R × R × R
```

`CompPoly.CPolynomial.NTTFast.Packed.quadValue` (definition, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix4Lemmas.lean#L32))

> Pointwise result of a complete range of independent radix-four cells.

```lean
def quadValue [Zero R] [Add R] [Sub R] [Mul R] (th tl : Array R) (q j i0 i1 i2 i3 count : Nat)
    (a : Array R) (k : Nat) : R
```

`CompPoly.CPolynomial.NTTFast.Packed.getD_butterflyDIFRadix4Inner` (theorem, [line 100](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix4Lemmas.lean#L100))

> The ordinary radix-four inner loop has the independent-cell coordinate formula.

```lean
theorem getD_butterflyDIFRadix4Inner [Field R] (th tl : Array R) (q j i0 i1 i2 i3 : Nat)
    (a : Array R) (hs : i3 + (q - j) ≤ a.size)
    (h01 : i0 + (q - j) ≤ i1) (h12 : i1 + (q - j) ≤ i2)
    (h23 : i2 + (q - j) ≤ i3) (k : Nat) :
    (Plan.butterflyDIFRadix4Inner th tl q j i0 i1 i2 i3 a).getD k 0 =
      quadValue th tl q j i0 i1 i2 i3 (q - j) a k
```

## Depends on

- [Planned NTTFast multiplication](../../plan.md)

## Proof depends on

- [Basic NTTFast correctness facts](../../correctness/basic.md)
- [Pointwise equations for packed-kernel array models](../part-01/arraylemmas.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Radix4Lemmas.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Radix4Lemmas.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Radix4Lemmas.json)
