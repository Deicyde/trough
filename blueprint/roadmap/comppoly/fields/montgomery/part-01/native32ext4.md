---
catalog: module
lean: Montgomery.Native32.Binomial4, Montgomery.Native32.Ext4, Montgomery.Native32.Ext4.ofBase, Montgomery.Native32.Ext4.smul, Montgomery.Native32.Ext4.ext', Montgomery.Native32.Ext4.mul, Montgomery.Native32.Ext4.g0, Montgomery.Native32.Ext4.g1, Montgomery.Native32.Ext4.norm, Montgomery.Native32.Ext4.inv, Montgomery.Native32.Ext4.params, Montgomery.Native32.Ext4.P, Montgomery.Native32.Ext4.Spec, Montgomery.Native32.Ext4.d_eq, Montgomery.Native32.Ext4.params_poly, Montgomery.Native32.Ext4.card_spec, Montgomery.Native32.Ext4.coord, Montgomery.Native32.Ext4.toSpec, Montgomery.Native32.Ext4.ofSpec, Montgomery.Native32.Ext4.coeffNat_toSpec, Montgomery.Native32.Ext4.spec_ext, Montgomery.Native32.Ext4.toSpec_ofSpec, Montgomery.Native32.Ext4.ofSpec_toSpec, Montgomery.Native32.Ext4.toSpec_injective, Montgomery.Native32.Ext4.toQuot_toSpec, Montgomery.Native32.Ext4.rt_pow_four, Montgomery.Native32.Ext4.toSpec_zero, Montgomery.Native32.Ext4.toSpec_one, Montgomery.Native32.Ext4.toSpec_add, Montgomery.Native32.Ext4.toSpec_neg, Montgomery.Native32.Ext4.toSpec_sub, Montgomery.Native32.Ext4.toSpec_mul, Montgomery.Native32.Ext4.W_not_square, Montgomery.Native32.Ext4.sigma, Montgomery.Native32.Ext4.sigma_rt, Montgomery.Native32.Ext4.g0_eq, Montgomery.Native32.Ext4.g1_eq, Montgomery.Native32.Ext4.norm_eq, Montgomery.Native32.Ext4.toQuot_mul_sigma, Montgomery.Native32.Ext4.norm_ne_zero, Montgomery.Native32.Ext4.toQuot_mul_inv, Montgomery.Native32.Ext4.inv_zero', Montgomery.Native32.Ext4.toSpec_inv, Montgomery.Native32.Ext4.toSpec_div, Montgomery.Native32.Ext4.toSpec_ofBase, Montgomery.Native32.Ext4.toSpec_smul, Montgomery.Native32.Ext4.specEquiv, Montgomery.Native32.Ext4.specEquiv_apply, Montgomery.Native32.Ext4.toBytes_toSpec
statement: formalized
proof: formalized
---

# Fast quartic binomial extensions of 32-bit Montgomery fields

`CompPoly.Fields.Montgomery.Native32Ext4`, in [CompPoly/Fields/Montgomery/Native32Ext4.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean), by Gregor Mitscha-Baude.

> For a prime `p` with a `Mont32Field p` instance, a `Binomial4 p` instance chooses `W` with
> `X^4 - W` irreducible over `FastField p`. `Ext4 p` is then `FastField p [X] / (X^4 - W)` with four
> Montgomery coefficients, Plonky3's `BinomialExtensionField<F, 4>`.
>
> * Multiplication reduces each output coefficient once: it is a sum of four products, with `W`
>   folded into the left factors, and `mulAdd4` reduces such a sum with a single Montgomery step.
>   `Binomial4.mulW` multiplies by `W`, so a field can supply a cheaper form than a product, such
>   as `x + x + x` for `W = 3`.
> * Inversion uses the norm to the base field. Writing `a = α + X β` with `α, β ∈ F(X²)`,
>   `a · σ(a) = g₀ + g₁ X²` for the automorphism `σ : X ↦ -X`, and `N = g₀² - W g₁²`, so
>   `a⁻¹ = σ(a) (g₀ - g₁ X²) N⁻¹` costs one base-field inversion. `N ≠ 0` for `a ≠ 0` because `W` is
>   not a square, which follows from the irreducibility of `X^4 - W`.
>
> The spec field is `Ext4.Spec p`, the framework's `Ext` over the fast base field itself for the
> binomial `X^4 - W` (`Ext4.params p`). `toSpec` maps into it, `toSpec_add`, `toSpec_mul`,
> `toSpec_inv`, … show that every operation agrees with it, and `specEquiv` packages it as a ring
> isomorphism. The byte encoding is the four coefficient encodings in ascending order, as for the
> spec field and Plonky3 (`toBytes_toSpec`).

`Montgomery.Native32.Binomial4` (class, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L42))

> An irreducible binomial `X^4 - W` over `FastField p`, with a fast multiplication by `W`.

```lean
class Binomial4 (p : ℕ) [Mont32Field p] where
  /-- The extension adjoins a fourth root of `W`. -/
  W : FastField p
  /-- Multiplication by `W`, by default the product. -/
  mulW : FastField p → FastField p := (W * ·)
  mulW_eq : ∀ x, mulW x = W * x := by intro; rfl
  /-- `X^4 - W` is irreducible, so the quotient is a field. -/
  irreducible : Irreducible (X ^ 4 - C W : (FastField p)[X])
```

`Montgomery.Native32.Ext4` (structure, [line 52](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L52))

> `c0 + c1 X + c2 X^2 + c3 X^3` in `FastField p [X] / (X^4 - W)`.

```lean
structure Ext4 (p : ℕ) [Mont32Field p] where
  c0 : FastField p
  c1 : FastField p
  c2 : FastField p
  c3 : FastField p
deriving DecidableEq
```

`Montgomery.Native32.Ext4.ofBase` (definition, [line 71](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L71))

> A base-field element.

```lean
def ofBase (x : FastField p) : Ext4 p
```

`Montgomery.Native32.Ext4.smul` (definition, [line 74](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L74))

> Multiplication by a base-field element.

```lean
def smul (x : FastField p) (a : Ext4 p) : Ext4 p
```

`Montgomery.Native32.Ext4.ext'` (theorem, [line 77](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L77))

```lean
theorem ext' {a b : Ext4 p} (h0 : a.c0 = b.c0) (h1 : a.c1 = b.c1) (h2 : a.c2 = b.c2)
    (h3 : a.c3 = b.c3) : a = b
```

`Montgomery.Native32.Ext4.mul` (definition, [line 86](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L86))

> Product modulo `X^4 - W`, one Montgomery reduction per output coefficient.

```lean
def mul (a b : Ext4 p) : Ext4 p
```

`Montgomery.Native32.Ext4.g0` (definition, [line 98](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L98))

> The constant coordinate of `a · σ(a)` for `σ : X ↦ -X`.

```lean
def g0 (a : Ext4 p) : FastField p
```

`Montgomery.Native32.Ext4.g1` (definition, [line 102](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L102))

> The `X²` coordinate of `a · σ(a)`.

```lean
def g1 (a : Ext4 p) : FastField p
```

`Montgomery.Native32.Ext4.norm` (definition, [line 106](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L106))

> The norm `g₀² - W g₁²` of `a` to the base field.

```lean
def norm (a : Ext4 p) : FastField p
```

`Montgomery.Native32.Ext4.inv` (definition, [line 110](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L110))

> Inverse through the norm to the base field: `a · σ(a) = g₀ + g₁ X²` for `σ : X ↦ -X`, and
> `a⁻¹ = σ(a) (g₀ - g₁ X²) / (g₀² - W g₁²)`. The zero element maps to zero.

```lean
def inv (a : Ext4 p) : Ext4 p
```

> ### The spec field

`Montgomery.Native32.Ext4.params` (definition, [line 124](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L124))

> The binomial `X^4 - W` as extension parameters over the fast base field.

```lean
def params : BinomialParams (FastField p)
```

`Montgomery.Native32.Ext4.P` (abbreviation, [line 133](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L133))

> The spec field's parameters, the binomial as a monic modulus.

```lean
abbrev P : ExtensionParams (FastField p)
```

`Montgomery.Native32.Ext4.Spec` (abbreviation, [line 137](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L137))

> The spec field `FastField p [X] / (X^4 - W)`.

```lean
abbrev Spec : Type
```

`Montgomery.Native32.Ext4.d_eq` (theorem, [line 139](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L139))

```lean
theorem d_eq : (P p).d = 4
```

`Montgomery.Native32.Ext4.params_poly` (theorem, [line 141](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L141))

```lean
theorem params_poly : (params p).poly = X ^ 4 - C W
```

`Montgomery.Native32.Ext4.card_spec` (theorem, [line 151](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L151))

```lean
theorem card_spec : Fintype.card (Spec p) = p ^ 4
```

`Montgomery.Native32.Ext4.coord` (definition, [line 154](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L154))

> The `k`-th coordinate, or zero past the degree.

```lean
def coord (a : Ext4 p) : ℕ → FastField p
```

`Montgomery.Native32.Ext4.toSpec` (definition, [line 162](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L162))

> The same element of the spec field.

```lean
def toSpec (a : Ext4 p) : Spec p
```

`Montgomery.Native32.Ext4.ofSpec` (definition, [line 165](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L165))

> The fast element with the spec field element's coordinates.

```lean
def ofSpec (x : Spec p) : Ext4 p
```

`Montgomery.Native32.Ext4.coeffNat_toSpec` (theorem, [line 168](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L168))

```lean
theorem coeffNat_toSpec (a : Ext4 p) {k : ℕ} (hk : k < 4) :
    Ext.coeffNat (toSpec a) k = coord a k
```

`Montgomery.Native32.Ext4.spec_ext` (theorem, [line 174](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L174))

> Two spec elements agree when their first four coordinates do.

```lean
theorem spec_ext {x y : Spec p} (h : ∀ k < 4, Ext.coeffNat x k = Ext.coeffNat y k) :
    x = y
```

`Montgomery.Native32.Ext4.toSpec_ofSpec` (theorem, [line 180](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L180))

```lean
theorem toSpec_ofSpec (x : Spec p) : toSpec (ofSpec x) = x
```

`Montgomery.Native32.Ext4.ofSpec_toSpec` (theorem, [line 186](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L186))

```lean
theorem ofSpec_toSpec (a : Ext4 p) : ofSpec (toSpec a) = a
```

`Montgomery.Native32.Ext4.toSpec_injective` (theorem, [line 193](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L193))

```lean
theorem toSpec_injective : Function.Injective (toSpec (p := p))
```

`Montgomery.Native32.Ext4.toQuot_toSpec` (theorem, [line 200](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L200))

> The coordinates of `toSpec a` in the adjoined-root quotient.

```lean
theorem toQuot_toSpec (a : Ext4 p) :
    Ext.toQuot (toSpec a) =
      ι a.c0 + ι a.c1 * Ext.rt (P p) + ι a.c2 * Ext.rt (P p) ^ 2 + ι a.c3 * Ext.rt (P p) ^ 3
```

`Montgomery.Native32.Ext4.rt_pow_four` (theorem, [line 210](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L210))

> The defining relation of the root in the quotient.

```lean
theorem rt_pow_four : Ext.rt (P p) ^ 4 = ι W
```

`Montgomery.Native32.Ext4.toSpec_zero` (theorem, [line 212](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L212))

```lean
theorem toSpec_zero : toSpec (0 : Ext4 p) = 0
```

`Montgomery.Native32.Ext4.toSpec_one` (theorem, [line 218](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L218))

```lean
theorem toSpec_one : toSpec (1 : Ext4 p) = 1
```

`Montgomery.Native32.Ext4.toSpec_add` (theorem, [line 224](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L224))

```lean
theorem toSpec_add (a b : Ext4 p) : toSpec (a + b) = toSpec a + toSpec b
```

`Montgomery.Native32.Ext4.toSpec_neg` (theorem, [line 232](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L232))

```lean
theorem toSpec_neg (a : Ext4 p) : toSpec (-a) = -toSpec a
```

`Montgomery.Native32.Ext4.toSpec_sub` (theorem, [line 239](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L239))

```lean
theorem toSpec_sub (a b : Ext4 p) : toSpec (a - b) = toSpec a - toSpec b
```

`Montgomery.Native32.Ext4.toSpec_mul` (theorem, [line 247](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L247))

```lean
theorem toSpec_mul (a b : Ext4 p) : toSpec (a * b) = toSpec a * toSpec b
```

> ### Inversion

`Montgomery.Native32.Ext4.W_not_square` (theorem, [line 258](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L258))

> `W` is not a square: otherwise `X^4 - W = (X^2 - x) (X^2 + x)` would factor.

```lean
theorem W_not_square (x : FastField p) : x ^ 2 ≠ W
```

`Montgomery.Native32.Ext4.sigma` (definition, [line 269](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L269))

> The automorphism `X ↦ -X` of the quotient field.

```lean
noncomputable def sigma : AdjoinRoot (P p).poly →ₐ[FastField p] AdjoinRoot (P p).poly
```

`Montgomery.Native32.Ext4.sigma_rt` (theorem, [line 276](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L276))

```lean
theorem sigma_rt : sigma (Ext.rt (P p)) = -Ext.rt (P p)
```

`Montgomery.Native32.Ext4.g0_eq` (theorem, [line 278](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L278))

```lean
theorem g0_eq (a : Ext4 p) : g0 a = a.c0 ^ 2 + W * a.c2 ^ 2 - 2 * W * a.c1 * a.c3
```

`Montgomery.Native32.Ext4.g1_eq` (theorem, [line 281](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L281))

```lean
theorem g1_eq (a : Ext4 p) : g1 a = 2 * a.c0 * a.c2 - a.c1 ^ 2 - W * a.c3 ^ 2
```

`Montgomery.Native32.Ext4.norm_eq` (theorem, [line 284](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L284))

```lean
theorem norm_eq (a : Ext4 p) : norm a = g0 a ^ 2 - W * g1 a ^ 2
```

`Montgomery.Native32.Ext4.toQuot_mul_sigma` (theorem, [line 288](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L288))

> `a · σ(a)` lies in `F(X²)`.

```lean
theorem toQuot_mul_sigma (a : Ext4 p) :
    Ext.toQuot (toSpec a) * sigma (Ext.toQuot (toSpec a)) =
      ι (g0 a) + ι (g1 a) * Ext.rt (P p) ^ 2
```

`Montgomery.Native32.Ext4.norm_ne_zero` (theorem, [line 297](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L297))

> The norm of a nonzero element is nonzero.

```lean
theorem norm_ne_zero (a : Ext4 p) (ha : toSpec a ≠ 0) : norm a ≠ 0
```

`Montgomery.Native32.Ext4.toQuot_mul_inv` (theorem, [line 317](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L317))

> `a` times its inverse is `N · N⁻¹` for the norm `N`.

```lean
theorem toQuot_mul_inv (a : Ext4 p) :
    Ext.toQuot (toSpec a) * Ext.toQuot (toSpec a⁻¹) = ι (norm a) * ι (norm a)⁻¹
```

`Montgomery.Native32.Ext4.inv_zero'` (theorem, [line 345](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L345))

```lean
theorem inv_zero' : (0 : Ext4 p)⁻¹ = 0
```

`Montgomery.Native32.Ext4.toSpec_inv` (theorem, [line 354](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L354))

```lean
theorem toSpec_inv (a : Ext4 p) : toSpec a⁻¹ = (toSpec a)⁻¹
```

`Montgomery.Native32.Ext4.toSpec_div` (theorem, [line 363](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L363))

```lean
theorem toSpec_div (a b : Ext4 p) : toSpec (a / b) = toSpec a / toSpec b
```

`Montgomery.Native32.Ext4.toSpec_ofBase` (theorem, [line 366](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L366))

```lean
theorem toSpec_ofBase (x : FastField p) : toSpec (ofBase x) = Ext.ofBase x
```

`Montgomery.Native32.Ext4.toSpec_smul` (theorem, [line 372](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L372))

```lean
theorem toSpec_smul (x : FastField p) (a : Ext4 p) : toSpec (smul x a) = x • toSpec a
```

`Montgomery.Native32.Ext4.specEquiv` (definition, [line 381](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L381))

> The fast and spec quartic extensions are isomorphic rings.

```lean
def specEquiv : Ext4 p ≃+* Spec p
```

`Montgomery.Native32.Ext4.specEquiv_apply` (theorem, [line 389](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L389))

```lean
theorem specEquiv_apply (a : Ext4 p) : specEquiv p a = toSpec a
```

> ### Encoding

`Montgomery.Native32.Ext4.toBytes_toSpec` (theorem, [line 403](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean#L403))

> The fast and spec quartic extensions encode the same element identically.

```lean
theorem toBytes_toSpec (a : Ext4 p) : ByteCodec.toBytes (toSpec a) = ByteCodec.toBytes a
```

## Depends on

- [Serialization of field extensions](../../extension/bytes.md)
- [Finiteness and cardinality of monic quotient presentations](../../extension/cardinality.md)
- [The field structure on an extension](../../extension/field.md)
- [Serialization of the 32-bit Montgomery carrier](native32bytes.md)

## Sources

- [CompPoly/Fields/Montgomery/Native32Ext4.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Montgomery/Native32Ext4.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Montgomery.Native32Ext4.json)
