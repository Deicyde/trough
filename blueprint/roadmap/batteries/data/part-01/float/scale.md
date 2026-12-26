---
catalog: module
lean: Float.twoPow, Float.exponent, Float.exponent?, Float.exponent!, Float.ldexp, Float.exponent?_eq_some, Float.exponent?_eq_none, Float.exponent!_eq, Float32.twoPow, Float32.exponent, Float32.exponent?, Float32.exponent!, Float32.ldexp, Float32.exponent?_eq_some, Float32.exponent?_eq_none, Float32.exponent!_eq
statement: formalized
proof: formalized
---

# Powers of two and scaling for `Float` and `Float32`

`Batteries.Data.Float.Scale`, in [Batteries/Data/Float/Scale.lean](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean).

> `twoPow n` is `2 ^ n` built from its bit pattern, `exponent? x` is the exponent of `x`
> (`logB` of IEEE 754-2019 §5.3.3 on finite nonzero numbers), and `ldexp x n` is `x * 2 ^ n`
> rounded once (`scaleB` of §5.3.3, and C's `ldexp` and `scalbn`).
>
> Core's `Float.scaleB` and `Float.frExp` are opaque external functions. The functions here are
> defined with bit casts and multiplication only, so they have a logical model and can be reasoned
> about.
>
> ## References
>
> * \[IEEE754\] _IEEE Standard for Floating-Point Arithmetic_, IEEE Std 754-2019.
> * \[musl\] musl libc, `src/math/scalbn.c`.

`Float.twoPow` (definition, [line 33](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L33))

> `2 ^ n`, built from its bit pattern: exact for `-1074 ≤ n ≤ 1023`, `inf` above that range and
> `0` below it.

```lean
public def twoPow (n : Int) : Float
```

`Float.exponent` (definition, [line 43](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L43))

> The exponent of a finite nonzero `x`: the integer `e` with `2 ^ e ≤ |x| < 2 ^ (e + 1)`. This is
> `logB` of \[IEEE754, 5.3.3\]. Subnormal numbers get their true exponent, from `-1074` to `-1023`.

```lean
public def exponent (x : Float) (_ : (x.isFinite && x != 0) = true) : Int
```

`Float.exponent?` (definition, [line 49](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L49))

> The exponent of `x` (see `Float.exponent`), or `none` when `x` is zero, infinite or `NaN`.

```lean
public def exponent? (x : Float) : Option Int
```

`Float.exponent!` (definition, [line 53](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L53))

> The exponent of `x` (see `Float.exponent`). Panics when `x` is zero, infinite or `NaN`.

```lean
public def exponent! (x : Float) : Int
```

`Float.ldexp` (definition, [line 62](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L62))

> `x * 2 ^ n`, rounded once: `scaleB` of \[IEEE754, 5.3.3\] and the C functions `ldexp` and
> `scalbn`. The steps are those of \[musl\]: when `n` is outside the range of `twoPow`, `x` is first
> scaled by a power of two that cannot round, so that only the last multiplication rounds.

```lean
public def ldexp (x : Float) (n : Int) : Float
```

`Float.exponent?_eq_some` (theorem, [line 76](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L76))

```lean
public theorem exponent?_eq_some {x : Float} (h : (x.isFinite && x != 0) = true) :
    x.exponent? = some (x.exponent h)
```

`Float.exponent?_eq_none` (theorem, [line 79](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L79))

```lean
public theorem exponent?_eq_none {x : Float} (h : (x.isFinite && x != 0) = false) :
    x.exponent? = none
```

`Float.exponent!_eq` (theorem, [line 82](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L82))

```lean
public theorem exponent!_eq {x : Float} (h : (x.isFinite && x != 0) = true) :
    x.exponent! = x.exponent h
```

`Float32.twoPow` (definition, [line 89](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L89))

```lean
public def twoPow (n : Int) : Float32
```

`Float32.exponent` (definition, [line 99](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L99))

> The exponent of a finite nonzero `x`: the integer `e` with `2 ^ e ≤ |x| < 2 ^ (e + 1)`. This is
> `logB` of \[IEEE754, 5.3.3\]. Subnormal numbers get their true exponent, from `-149` to `-127`.

```lean
public def exponent (x : Float32) (_ : (x.isFinite && x != 0) = true) : Int
```

`Float32.exponent?` (definition, [line 104](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L104))

```lean
public def exponent? (x : Float32) : Option Int
```

`Float32.exponent!` (definition, [line 107](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L107))

```lean
public def exponent! (x : Float32) : Int
```

`Float32.ldexp` (definition, [line 111](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L111))

```lean
public def ldexp (x : Float32) (n : Int) : Float32
```

`Float32.exponent?_eq_some` (theorem, [line 125](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L125))

```lean
public theorem exponent?_eq_some {x : Float32} (h : (x.isFinite && x != 0) = true) :
    x.exponent? = some (x.exponent h)
```

`Float32.exponent?_eq_none` (theorem, [line 128](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L128))

```lean
public theorem exponent?_eq_none {x : Float32} (h : (x.isFinite && x != 0) = false) :
    x.exponent? = none
```

`Float32.exponent!_eq` (theorem, [line 131](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean#L131))

```lean
public theorem exponent!_eq {x : Float32} (h : (x.isFinite && x != 0) = true) :
    x.exponent! = x.exponent h
```

## Depends on

- [Bit-level utilities for `Float` and `Float32`](bits.md)

## Sources

- [Batteries/Data/Float/Scale.lean at 5da06888](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/Float/Scale.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.Float.Scale.json)
