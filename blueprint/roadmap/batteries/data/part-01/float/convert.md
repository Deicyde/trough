---
catalog: module
lean: Float32.toFloatExact, Float.toFloat32RN
statement: formalized
proof: formalized
---

# Conversions between `Float32` and `Float`

`Batteries.Data.Float.Convert`, in [Batteries/Data/Float/Convert.lean](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Data/Float/Convert.lean).

> Core's `Float32.toFloat` and `Float.toFloat32` are opaque external functions, so they have no
> logical model and don't reduce in the kernel. The conversions here work on the bit patterns with
> `toBits`, `ofBits` and unsigned integer arithmetic only, so they have a logical model:
>
> * `Float32.toFloatExact` is the exact conversion from binary32 to binary64;
> * `Float.toFloat32RN` converts from binary64 to binary32, rounding to nearest with ties to even,
>   including results in the subnormal range and overflow to infinity.
>
> Both agree with the IEEE 754-2019 §5.4.2 `convertFormat` operations, and so with the C casts.
> Since the logical model of Lean's floats has a single canonical `NaN`, every `NaN` input is
> mapped to the canonical quiet `NaN` of the target format, and its sign and payload are not kept.

`Float32.toFloatExact` (definition, [line 32](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Data/Float/Convert.lean#L32))

> Converts a `Float32` to a `Float`. The conversion is exact: every binary32 value is a binary64
> value. `NaN` is mapped to the canonical `NaN`.
>
> Unlike core's `Float32.toFloat`, this function has a logical model.

```lean
public def toFloatExact (x : Float32) : Float
```

`Float.toFloat32RN` (definition, [line 57](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Data/Float/Convert.lean#L57))

> Converts a `Float` to a `Float32`, rounding to nearest with ties to even. Values of magnitude at
> least `2 ^ 128 - 2 ^ 103` overflow to infinity, and results below the normal range are rounded
> once to a subnormal or zero. `NaN` is mapped to the canonical `NaN`.
>
> Unlike core's `Float.toFloat32`, this function has a logical model.

```lean
public def toFloat32RN (x : Float) : Float32
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Data/Float/Convert.lean at 208461cb](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Data/Float/Convert.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.Float.Convert.json)
