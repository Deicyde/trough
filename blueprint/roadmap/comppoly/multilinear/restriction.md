---
catalog: module
lean: CompPoly.CMlPolynomialEval.cast, CompPoly.CMlPolynomialEval.bindTop, CompPoly.CMlPolynomialEval.restrictTop, CompPoly.CMlPolynomialEval.bindTop_get, CompPoly.CMlPolynomialEval.bindBot, CompPoly.CMlPolynomialEval.restrictBot, CompPoly.CMlPolynomialEval.bindBot_get, CompPoly.CMlPolynomialEval.bindBot_bindTop, CompPoly.CMlPolynomialEval.evalMle_bindTop, CompPoly.CMlPolynomialEval.evalMle_bindBot, CompPoly.CMlPolynomialEval.evalMle_restrictTop, CompPoly.CMlPolynomialEval.evalMle_restrictBot
statement: formalized
proof: formalized
---

# Restricting a multilinear evaluation table

`CompPoly.Multilinear.Restriction`, in [CompPoly/Multilinear/Restriction.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean), by Quang Dao.

> Fixing one coordinate of a multilinear extension halves the size of its evaluation table.
> In little-endian order, `bindTop` interpolates between the two halves of the table, and
> `bindBot` interpolates between adjacent entries.
>
> `restrictTop` and `restrictBot` repeat these operations in challenge order. For example,
> given challenges `#v[a, b]` and a remaining point `#v[x]`, the original evaluation point
> is `#v[x, b, a]` for top restriction and `#v[a, b, x]` for bottom restriction.
> `evalMle_restrictTop` and `evalMle_restrictBot` prove these identities for any number of
> challenges and remaining coordinates.

`CompPoly.CMlPolynomialEval.cast` (definition, [line 31](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean#L31))

> View a table at an equal number of variables without changing its entries.

```lean
def cast {n n' : ℕ} (h : n = n') (t : CMlPolynomialEval R n) : CMlPolynomialEval R n'
```

`CompPoly.CMlPolynomialEval.bindTop` (definition, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean#L39))

> Set the highest coordinate to `r` by interpolating entries that differ in the highest bit.

```lean
def bindTop {n : ℕ} (t : CMlPolynomialEval R (n + 1)) (r : R) : CMlPolynomialEval R n
```

`CompPoly.CMlPolynomialEval.restrictTop` (definition, [line 44](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean#L44))

> Set the highest `j` coordinates, starting with `c[0]` at the highest coordinate.

```lean
def restrictTop : {k : ℕ} → (j : ℕ) → CMlPolynomialEval R (k + j) → Vector R j →
    CMlPolynomialEval R k
```

`CompPoly.CMlPolynomialEval.bindTop_get` (theorem, [line 50](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean#L50))

> Entry `i` interpolates between the entries at offset `i` in each half of the table.

```lean
theorem bindTop_get {n : ℕ} (t : CMlPolynomialEval R (n + 1)) (r : R) (i : ℕ)
    (hi : i < 2 ^ n) :
    (bindTop t r)[i] = (1 - r) * t[i]'(by omega) + r * t[i + 2 ^ n]'(by omega)
```

`CompPoly.CMlPolynomialEval.bindBot` (abbreviation, [line 67](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean#L67))

> Set the lowest coordinate to `r` using the first interpolation layer of `evalMle`.

```lean
abbrev bindBot {n : ℕ} (t : CMlPolynomialEval R (n + 1)) (r : R) : CMlPolynomialEval R n
```

`CompPoly.CMlPolynomialEval.restrictBot` (definition, [line 71](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean#L71))

> Set the lowest `j` coordinates, starting with `c[0]` at the lowest coordinate.

```lean
def restrictBot : {k : ℕ} → (j : ℕ) → CMlPolynomialEval R (k + j) → Vector R j →
    CMlPolynomialEval R k
```

`CompPoly.CMlPolynomialEval.bindBot_get` (theorem, [line 77](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean#L77))

> Entry `i` interpolates between the adjacent entries at `2 * i` and `2 * i + 1`.

```lean
theorem bindBot_get {n : ℕ} (t : CMlPolynomialEval R (n + 1)) (r : R) (i : ℕ)
    (hi : i < 2 ^ n) :
    (bindBot t r)[i] = (1 - r) * t[2 * i]'(by omega) + r * t[2 * i + 1]'(by omega)
```

`CompPoly.CMlPolynomialEval.bindBot_bindTop` (theorem, [line 83](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean#L83))

> Fixing the highest and lowest coordinates gives the same table in either order.

```lean
theorem bindBot_bindTop {n : ℕ} (t : CMlPolynomialEval R (n + 1 + 1)) (r s : R) :
    bindBot (bindTop t r) s = bindTop (bindBot t s) r
```

`CompPoly.CMlPolynomialEval.evalMle_bindTop` (theorem, [line 92](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean#L92))

> Evaluating after fixing the highest coordinate appends `r` to the evaluation point.

```lean
theorem evalMle_bindTop {n : ℕ} (t : CMlPolynomialEval R (n + 1)) (r : R) (z : Vector R n) :
    evalMle (bindTop t r) z = evalMle t (z.push r)
```

`CompPoly.CMlPolynomialEval.evalMle_bindBot` (theorem, [line 110](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean#L110))

> Evaluating after fixing the lowest coordinate prepends `r` to the evaluation point.

```lean
theorem evalMle_bindBot {n : ℕ} (t : CMlPolynomialEval R (n + 1)) (r : R) (z : Vector R n) :
    evalMle (bindBot t r) z = evalMle t (Vector.cons r z)
```

`CompPoly.CMlPolynomialEval.evalMle_restrictTop` (theorem, [line 115](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean#L115))

> Top restriction appends the challenges to the evaluation point in reverse order.

```lean
theorem evalMle_restrictTop {k : ℕ} (j : ℕ) (t : CMlPolynomialEval R (k + j)) (c : Vector R j)
    (z : Vector R k) :
    evalMle (restrictTop j t c) z = evalMle t (z ++ c.reverse)
```

`CompPoly.CMlPolynomialEval.evalMle_restrictBot` (theorem, [line 132](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean#L132))

> Bottom restriction prepends the challenges to the evaluation point in their given order.

```lean
theorem evalMle_restrictBot {k : ℕ} (j : ℕ) (t : CMlPolynomialEval R (k + j)) (c : Vector R j)
    (z : Vector R k) :
    evalMle (restrictBot j t c) z = evalMle t (Vector.cast (Nat.add_comm j k) (c ++ z))
```

## Depends on

- [Multilinear Polynomials](basic.md)

## Sources

- [CompPoly/Multilinear/Restriction.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Multilinear/Restriction.lean)
- [Declaration ledger](../../../sources/comppoly/CompPoly.Multilinear.Restriction.json)
