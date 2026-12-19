---
catalog: module
lean: CompPoly.CPolynomial.NTTFast.Packed.readField_eq_expression, CompPoly.CPolynomial.NTTFast.Packed.fieldAdd_eq_expression, CompPoly.CPolynomial.NTTFast.Packed.fieldSub_eq_expression, CompPoly.CPolynomial.NTTFast.Packed.fieldMul_eq_expression, CompPoly.CPolynomial.NTTFast.Packed.step16Field_eq_expression, CompPoly.CPolynomial.NTTFast.Packed.leaf16Field_eq_expression
statement: formalized
proof: formalized
---

# Specialization of abstract kernel expression graphs

`CompPoly.Univariate.NTTFast.Packed.KernelSpecialization`, in [CompPoly/Univariate/NTTFast/Packed/KernelSpecialization.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelSpecialization.lean), by Gregor Mitscha-Baude.

`CompPoly.CPolynomial.NTTFast.Packed.readField_eq_expression` (theorem, [line 20](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelSpecialization.lean#L20))

> The concrete read has the abstract read's scalar semantics.

```lean
theorem readField_eq_expression (a : Array (FastField p)) (i o : USize) :
    readField a i o = Expressions.readField a i o
```

`CompPoly.CPolynomial.NTTFast.Packed.fieldAdd_eq_expression` (theorem, [line 23](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelSpecialization.lean#L23))

> The concrete add specializes abstract addition.

```lean
theorem fieldAdd_eq_expression (x y : FastField p) :
    fieldAdd x y = Expressions.fieldAdd x y
```

`CompPoly.CPolynomial.NTTFast.Packed.fieldSub_eq_expression` (theorem, [line 26](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelSpecialization.lean#L26))

> The concrete subtract specializes abstract subtraction.

```lean
theorem fieldSub_eq_expression (x y : FastField p) :
    fieldSub x y = Expressions.fieldSub x y
```

`CompPoly.CPolynomial.NTTFast.Packed.fieldMul_eq_expression` (theorem, [line 29](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelSpecialization.lean#L29))

> The concrete multiply specializes abstract multiplication.

```lean
theorem fieldMul_eq_expression (x y : FastField p) :
    fieldMul x y = Expressions.fieldMul x y
```

`CompPoly.CPolynomial.NTTFast.Packed.step16Field_eq_expression` (theorem, [line 33](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelSpecialization.lean#L33))

> The concrete field model specializes the abstract expression graph.

```lean
theorem step16Field_eq_expression (th tl : Array (FastField p)) (j j1 i0 i1 i2 i3 : USize)
    (b : Array (FastField p))  :
    step16Field th tl j j1 i0 i1 i2 i3 b = Expressions.step16Field th tl j j1 i0 i1 i2 i3 b
```

`CompPoly.CPolynomial.NTTFast.Packed.leaf16Field_eq_expression` (theorem, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelSpecialization.lean#L42))

> The concrete field model specializes the abstract expression graph.

```lean
theorem leaf16Field_eq_expression (t3 t2 t1 : Array (FastField p)) (i : USize) (b : Array
    (FastField p))  :
    leaf16Field t3 t2 t1 i b = Expressions.leaf16Field t3 t2 t1 i b
```

## Depends on

- [Field-level models of the packed scalar kernels (Expressions)](../part-01/expressions.md)
- [Field-level models of the packed scalar kernels (KernelModels)](../part-01/kernelmodels.md)

## Sources

- [CompPoly/Univariate/NTTFast/Packed/KernelSpecialization.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/NTTFast/Packed/KernelSpecialization.lean)
- [Declaration ledger](../../../../../../../sources/comppoly/CompPoly.Univariate.NTTFast.Packed.KernelSpecialization.json)
