---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.Expressions.readField, CompPoly.CPolynomial.NTTFast.Packed.Expressions.fieldAdd, CompPoly.CPolynomial.NTTFast.Packed.Expressions.fieldSub, CompPoly.CPolynomial.NTTFast.Packed.Expressions.fieldMul, CompPoly.CPolynomial.NTTFast.Packed.Expressions.step16Field, CompPoly.CPolynomial.NTTFast.Packed.Expressions.leaf16Field
statement: formalized
proof: formalized
---

# Field-level models of the packed scalar kernels (Expressions)

`CompPoly.Univariate.NTTFast.Packed.Expressions`, in [CompPoly/Univariate/NTTFast/Packed/Expressions.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Expressions.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.readField` (definition, [line 17](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Expressions.lean#L17))

> Read one coordinate in the field-level kernel model.

```lean
def readField [Zero R] (a : Array R) (i o : USize) : R
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.fieldAdd` (definition, [line 20](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Expressions.lean#L20))

> Addition in the field-level kernel model.

```lean
def fieldAdd [Add R] (x y : R) : R
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.fieldSub` (definition, [line 22](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Expressions.lean#L22))

> Subtraction in the field-level kernel model.

```lean
def fieldSub [Sub R] (x y : R) : R
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.fieldMul` (definition, [line 24](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Expressions.lean#L24))

> Multiplication in the field-level kernel model.

```lean
def fieldMul [Mul R] (x y : R) : R
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.step16Field` (definition, [line 27](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Expressions.lean#L27))

> Sixteen independent radix-four butterflies, with four batched array stores.

```lean
def step16Field [Zero R] [Add R] [Sub R] [Mul R] (th tl : Array R) (j j1 i0 i1 i2 i3 : USize)
    (b : Array R) : Array R
```

`CompPoly.CPolynomial.NTTFast.Packed.Expressions.leaf16Field` (definition, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Expressions.lean#L32))

> Field-array expression graph of the fused final four DIF layers.

```lean
def leaf16Field [Zero R] [Add R] [Sub R] [Mul R] (t3 t2 t1 : Array R) (i : USize) (b : Array R) :
    Array R
```

## Depends on

- [Array builders and slices used by the packed kernels and their refinements](arrays.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/Expressions.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/Expressions.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.Expressions.json)
