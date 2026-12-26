---
catalog: module
lean: Float.hypotCore, Float.hypot, Float.expm1, Float32.hypotCore, Float32.hypot, Float32.expm1
statement: formalized
proof: formalized
---

# Elementary functions for `Float` and `Float32` missing from core

`Batteries.Data.Float.Elementary`, in [Batteries/Data/Float/Elementary.lean](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Elementary.lean).

> * `hypot x y`, `sqrt (x * x + y * y)` without undue overflow or underflow, as in IEEE 754-2019
>   §9.2 and C. It uses only arithmetic with a logical model.
> * `expm1 x = exp x - 1`, accurate also for small `x`. It is computed from core's `exp` and `log`,
>   which are opaque external functions.
>
> ## References
>
> * \[IEEE754\] _IEEE Standard for Floating-Point Arithmetic_, IEEE Std 754-2019.
> * \[Borges2020\] C. F. Borges, _Algorithm 1014: An Improved Algorithm for `hypot(x, y)`_, ACM
>   Transactions on Mathematical Software 47 (2020), no. 1, Article 9, doi:10.1145/3428446.
> * \[Higham2002\] N. J. Higham, _Accuracy and Stability of Numerical Algorithms_, 2nd ed., SIAM,
>   2002.

`Float.hypotCore` (definition, [line 35](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Elementary.lean#L35))

> `sqrt (a * a + b * b)` for `a ≥ b ≥ 0` in a range where the squares neither overflow nor
> underflow, with the fused multiply-add correction step of \[Borges2020\], which makes the result
> correctly rounded in almost all cases.

```lean
public def hypotCore (a b : Float) : Float
```

`Float.hypot` (definition, [line 46](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Elementary.lean#L46))

> `sqrt (x * x + y * y)` without undue overflow or underflow, nearly always correctly rounded
> \[Borges2020\]. As in \[IEEE754, 9.2\] and C, the result is `inf` when either argument is infinite,
> even if the other one is `NaN`. Arguments outside `[2 ^ (-500), 2 ^ 500]` are scaled by powers
> of two first.

```lean
public def hypot (x y : Float) : Float
```

`Float.expm1` (definition, [line 64](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Elementary.lean#L64))

> `exp x - 1`, accurate also when `x` is small, by Kahan's method \[Higham2002, §1.14.1\]:
> `exp x - 1 = (u - 1) * (x / log u)` with `u = fl(exp x)`, since the rounding error of `u`
> cancels out in the quotient.

```lean
public def expm1 (x : Float) : Float
```

`Float32.hypotCore` (definition, [line 74](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Elementary.lean#L74))

```lean
public def hypotCore (a b : Float32) : Float32
```

`Float32.hypot` (definition, [line 85](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Elementary.lean#L85))

> `sqrt (x * x + y * y)` without undue overflow or underflow, nearly always correctly rounded
> \[Borges2020\]. As in \[IEEE754, 9.2\] and C, the result is `inf` when either argument is infinite,
> even if the other one is `NaN`. Arguments outside `[2 ^ (-50), 2 ^ 50]` are scaled by powers of
> two first.

```lean
public def hypot (x y : Float32) : Float32
```

`Float32.expm1` (definition, [line 98](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Elementary.lean#L98))

```lean
public def expm1 (x : Float32) : Float32
```

## Depends on

- [Error-free transformations for `Float` and `Float32`](errorfree.md)
- [Powers of two and scaling for `Float` and `Float32`](scale.md)

## Sources

- [Batteries/Data/Float/Elementary.lean at 5da06888](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Elementary.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.Float.Elementary.json)
