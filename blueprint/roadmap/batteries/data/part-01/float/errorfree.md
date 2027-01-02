---
catalog: module
lean: Float.mulErr, Float.twoSum, Float32.mulErr, Float32.twoSum
statement: formalized
proof: formalized
---

# Error-free transformations for `Float` and `Float32`

`Batteries.Data.Float.ErrorFree`, in [Batteries/Data/Float/ErrorFree.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/ErrorFree.lean).

> The rounding error of a sum or a product of two floating-point numbers is itself a
> floating-point number, when nothing overflows (and, for products, nothing underflows). `twoSum`
> computes the rounded sum with its error, and `mulErr` the error of a product, with a fused
> multiply-add. They are the building blocks of compensated algorithms, such as Kahan's
> algorithm for `a * b - c * d` \[JeannerodLouvetMuller2013\] and compensated summation.
>
> ## References
>
> * \[Knuth1997\] D. E. Knuth, _The Art of Computer Programming, Volume 2: Seminumerical
>   Algorithms_, 3rd ed., Addison-Wesley, 1997.
> * \[JeannerodLouvetMuller2013\] C.-P. Jeannerod, N. Louvet and J.-M. Muller, _Further analysis of
>   Kahan's algorithm for the accurate computation of 2 × 2 determinants_, Mathematics of
>   Computation 82 (2013), no. 284, 2245–2264.

`Float.mulErr` (definition, [line 33](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/ErrorFree.lean#L33))

> The rounding error `p * q - fl(p * q)` of a product, computed with a fused multiply-add. It is
> exact when `p * q` neither overflows nor underflows, and infinite or `NaN` when `p * q`
> overflows.

```lean
public def mulErr (p q : Float) : Float
```

`Float.twoSum` (definition, [line 39](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/ErrorFree.lean#L39))

> `(s, e)` with `s = fl(a + b)` and `s + e = a + b` exactly, when nothing overflows. This is the
> TwoSum algorithm of \[Knuth1997, §4.2.2, Theorem B\], which needs no comparison of `a` and `b`.

```lean
public def twoSum (a b : Float) : Float × Float
```

`Float32.mulErr` (definition, [line 49](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/ErrorFree.lean#L49))

```lean
public def mulErr (p q : Float32) : Float32
```

`Float32.twoSum` (definition, [line 52](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/ErrorFree.lean#L52))

```lean
public def twoSum (a b : Float32) : Float32 × Float32
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Data/Float/ErrorFree.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Data/Float/ErrorFree.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.Float.ErrorFree.json)
