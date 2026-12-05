---
catalog: module
lean: CompPoly.Extension.Ext.conjQuad, CompPoly.Extension.Ext.normQuad, CompPoly.Extension.Ext.invQuad, CompPoly.Extension.Ext.mul_conjQuad, CompPoly.Extension.Ext.invQuad_eq, CompPoly.Extension.Ext.mul_invQuad, CompPoly.Extension.Ext.eq_zero_of_conjQuad_eq_zero, CompPoly.Extension.Ext.invQuad_zero
statement: formalized
proof: formalized
---

# Inversion through the norm at degree two

`CompPoly.Fields.Extension.Quadratic`, in [CompPoly/Fields/Extension/Quadratic.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Quadratic.lean), by CompPoly Contributors.

> At degree two the modulus is `f = X^2 + c₁·X + c₀`. If `α` is a root of `f`, the other root is
> `-c₁ - α`. The conjugate of `a + b·α` replaces `α` by the other root:
>
>   `conj(a + b·α) = (a - b·c₁) - b·α`.
>
> Multiplying out with `α^2 = -c₀ - c₁·α`, the coefficient of `α` cancels and
>
>   `(a + b·α) · conj(a + b·α) = a·(a - b·c₁) + b^2·c₀ = N(a + b·α)`,
>
> an element of the base field. So whenever `N(x) ≠ 0`, `x⁻¹ = N(x)⁻¹ · conj(x)`. With
> `u = a - b·c₁`, that costs six base multiplications (`b·c₁`, `a·u`, `b·b`, `b^2·c₀`, and the two
> products by `N(x)⁻¹`) and one base inverse. The Fermat inverse `x^(q^2 - 2)` instead spends
> between `2·log₂ q` and `4·log₂ q` extension multiplications.
>
> This file proves the formula for any monic quadratic over a field, without a cardinality or
> irreducibility certificate. `Extension/Field.lean` uses those certificates to show `N(x) ≠ 0` for
> `x ≠ 0`, and makes compiled code use `invQuad` for the field inverse at degree two.
>
> ## Main definitions and statements
>
> * `Ext.conjQuad`, `Ext.normQuad`, `Ext.invQuad`: the conjugate, the norm and the norm inverse.
> * `Ext.mul_conjQuad`: `x * conjQuad h x = ofBase (normQuad h x)`.
> * `Ext.mul_invQuad`: `x * invQuad h x = 1` when the norm is nonzero.
> * `Ext.eq_zero_of_conjQuad_eq_zero`, `Ext.invQuad_zero`: the facts the field inverse needs.

`CompPoly.Extension.Ext.conjQuad` (definition, [line 47](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Quadratic.lean#L47))

> The conjugate `(a - b·c₁) - b·X` of `a + b·X`. Its product with `a + b·X` is the norm, an
> element of the base field (`mul_conjQuad`).

```lean
def conjQuad (h : P.d = 2) (x : Ext P) : Ext P
```

`CompPoly.Extension.Ext.normQuad` (definition, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Quadratic.lean#L54))

> The norm `a·(a - b·c₁) + b^2·c₀` of `a + b·X`.

```lean
def normQuad (h : P.d = 2) (x : Ext P) : F
```

`CompPoly.Extension.Ext.invQuad` (definition, [line 64](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Quadratic.lean#L64))

> The norm inverse `N(x)⁻¹ · conj(x)`, with the conjugate's constant coefficient computed once
> and shared with the norm: six base multiplications and one base inverse. `invQuad_eq` states
> it as a product.

```lean
def invQuad (h : P.d = 2) (x : Ext P) : Ext P
```

`CompPoly.Extension.Ext.mul_conjQuad` (theorem, [line 73](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Quadratic.lean#L73))

```lean
theorem mul_conjQuad (h : P.d = 2) (x : Ext P) : x * conjQuad h x = ofBase (normQuad h x)
```

`CompPoly.Extension.Ext.invQuad_eq` (theorem, [line 88](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Quadratic.lean#L88))

```lean
theorem invQuad_eq (h : P.d = 2) (x : Ext P) :
    invQuad h x = ofBase (normQuad h x)⁻¹ * conjQuad h x
```

`CompPoly.Extension.Ext.mul_invQuad` (theorem, [line 105](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Quadratic.lean#L105))

```lean
theorem mul_invQuad (h : P.d = 2) {x : Ext P} (hn : normQuad h x ≠ 0) :
    x * invQuad h x = 1
```

`CompPoly.Extension.Ext.eq_zero_of_conjQuad_eq_zero` (theorem, [line 112](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Quadratic.lean#L112))

> Only zero has conjugate zero.

```lean
theorem eq_zero_of_conjQuad_eq_zero (h : P.d = 2) {x : Ext P} (hc : conjQuad h x = 0) :
    x = 0
```

`CompPoly.Extension.Ext.invQuad_zero` (theorem, [line 131](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Quadratic.lean#L131))

> The norm inverse sends zero to zero, as the field inverse must.

```lean
theorem invQuad_zero (h : P.d = 2) : invQuad h (0 : Ext P) = 0
```

## Depends on

- [Computable arithmetic for monic quotient presentations](arithmetic.md)

## Proof depends on

- [Bridging `Ext P` to `AdjoinRoot P.poly`](bridge.md)

## Sources

- [CompPoly/Fields/Extension/Quadratic.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Quadratic.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Fields.Extension.Quadratic.json)
