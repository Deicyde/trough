---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.readField, CompPoly.CPolynomial.NTTFast.Packed.fieldAdd, CompPoly.CPolynomial.NTTFast.Packed.fieldSub, CompPoly.CPolynomial.NTTFast.Packed.fieldMul, CompPoly.CPolynomial.NTTFast.Packed.step16Field, CompPoly.CPolynomial.NTTFast.Packed.leaf16Field
statement: formalized
proof: formalized
---

# Field-level models of the packed scalar kernels (KernelModels)

`CompPoly.Univariate.NTTFast.Packed.KernelModels`, in [CompPoly/Univariate/NTTFast/Packed/KernelModels.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/KernelModels.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.readField` (definition, [line 20](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/KernelModels.lean#L20))

> Read one coordinate in the field-level kernel model.

```lean
def readField (a : Array (FastField p)) (i o : USize) : FastField p
```

`CompPoly.CPolynomial.NTTFast.Packed.fieldAdd` (definition, [line 23](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/KernelModels.lean#L23))

> Addition in the field-level kernel model.

```lean
def fieldAdd (x y : FastField p) : FastField p
```

`CompPoly.CPolynomial.NTTFast.Packed.fieldSub` (definition, [line 25](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/KernelModels.lean#L25))

> Subtraction in the field-level kernel model.

```lean
def fieldSub (x y : FastField p) : FastField p
```

`CompPoly.CPolynomial.NTTFast.Packed.fieldMul` (definition, [line 27](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/KernelModels.lean#L27))

> Multiplication in the field-level kernel model.

```lean
def fieldMul (x y : FastField p) : FastField p
```

`CompPoly.CPolynomial.NTTFast.Packed.step16Field` (definition, [line 30](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/KernelModels.lean#L30))

> Sixteen independent radix-four butterflies, with four batched array stores.

```lean
def step16Field (th tl : Array (FastField p)) (j j1 i0 i1 i2 i3 : USize)
    (b : Array (FastField p)) : Array (FastField p)
```

`CompPoly.CPolynomial.NTTFast.Packed.leaf16Field` (definition, [line 35](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/KernelModels.lean#L35))

> Field-array expression graph of the fused final four DIF layers.

```lean
def leaf16Field (t3 t2 t1 : Array (FastField p)) (i : USize) (b : Array
    (FastField p)) : Array (FastField p)
```

## Depends on

- [Fast 32-bit Montgomery Fields](../../../../../fields/montgomery/part-01/native32field.md)
- [Array builders and slices used by the packed kernels and their refinements](arrays.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/KernelModels.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTTFast/Packed/KernelModels.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.KernelModels.json)
