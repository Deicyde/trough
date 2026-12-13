---
catalog: module
lean: KoalaBear.Fast.Ext5, KoalaBear.Fast.Ext5.ofBase, KoalaBear.Fast.Ext5.smul, KoalaBear.Fast.Ext5.mul, KoalaBear.Fast.Ext5.pow, KoalaBear.Fast.Ext5.invExp, KoalaBear.Fast.Ext5.inv, KoalaBear.Fast.Ext5.inv_def, KoalaBear.Fast.Ext5.params, KoalaBear.Fast.Ext5.params_eq_map, KoalaBear.Fast.Ext5.Spec, KoalaBear.Fast.Ext5.card_spec, KoalaBear.Fast.Ext5.P, KoalaBear.Fast.Ext5.coord, KoalaBear.Fast.Ext5.toSpec, KoalaBear.Fast.Ext5.ofSpec, KoalaBear.Fast.Ext5.d_eq, KoalaBear.Fast.Ext5.coeffNat_toSpec, KoalaBear.Fast.Ext5.spec_ext, KoalaBear.Fast.Ext5.ext', KoalaBear.Fast.Ext5.toSpec_ofSpec, KoalaBear.Fast.Ext5.ofSpec_toSpec, KoalaBear.Fast.Ext5.toSpec_injective, KoalaBear.Fast.Ext5.toQuot_toSpec, KoalaBear.Fast.Ext5.rt_pow_five, KoalaBear.Fast.Ext5.toSpec_zero, KoalaBear.Fast.Ext5.toSpec_one, KoalaBear.Fast.Ext5.toSpec_add, KoalaBear.Fast.Ext5.toSpec_neg, KoalaBear.Fast.Ext5.toSpec_sub, KoalaBear.Fast.Ext5.toSpec_mul, KoalaBear.Fast.Ext5.toSpec_pow, KoalaBear.Fast.Ext5.toSpec_inv, KoalaBear.Fast.Ext5.toSpec_div, KoalaBear.Fast.Ext5.toSpec_ofBase, KoalaBear.Fast.Ext5.toSpec_smul, KoalaBear.Fast.Ext5.specEquiv, KoalaBear.Fast.Ext5.specEquiv_apply, KoalaBear.Fast.Ext5.ringEquivZMod, KoalaBear.Fast.Ext5.toBytes_toSpec
statement: formalized
proof: formalized
---

# The degree-5 extension of KoalaBear over the fast carrier

`CompPoly.Fields.KoalaBear.FastExt5`, in [CompPoly/Fields/KoalaBear/FastExt5.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean), by Gregor Mitscha-Baude.

> `KoalaBear.Fast.Ext5` is `KoalaBear[X] / (X^5 + X^2 - 1)` with five Montgomery coefficients, the
> same field as Plonky3's `QuinticTrinomialExtensionField<KoalaBear>`.
>
> * Multiplication reduces the schoolbook product by `X^5 = 1 - X^2`. The reduction is folded into
>   the right factors, so every output coefficient is a sum of five products: four go through
>   `mulAdd4` with a single Montgomery reduction, the fifth is one more product.
> * Inversion is Fermat's `a⁻¹ = a ^ (p^5 - 2)` by binary exponentiation.
>
> The spec field `Ext5.Spec` is the framework's `Ext` over the fast base field itself
> (`Ext5.params`). Its irreducibility certificate is `KoalaBear.quinticPoly_irreducible` for the spec
> `KoalaBear.Ext5` over `KoalaBear.Field`, transferred along `ringEquiv` (`params_eq_map`).
> `toSpec` maps into the spec field, and `toSpec_add`, `toSpec_mul`, `toSpec_inv`, … show that every
> operation agrees with it; `specEquiv` packages it as a ring isomorphism. The byte encoding is the
> five coefficient encodings in ascending order, as for the spec field and Plonky3
> (`toBytes_toSpec`).

`KoalaBear.Fast.Ext5` (structure, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L42))

> `c0 + c1 X + c2 X^2 + c3 X^3 + c4 X^4` in `KoalaBear[X] / (X^5 + X^2 - 1)`, with fast
> coefficients.

```lean
structure Ext5 where
  c0 : Field
  c1 : Field
  c2 : Field
  c3 : Field
  c4 : Field
deriving DecidableEq
```

`KoalaBear.Fast.Ext5.ofBase` (definition, [line 62](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L62))

> A base-field element.

```lean
def ofBase (x : Field) : Ext5
```

`KoalaBear.Fast.Ext5.smul` (definition, [line 65](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L65))

> Multiplication by a base-field element.

```lean
def smul (x : Field) (a : Ext5) : Ext5
```

`KoalaBear.Fast.Ext5.mul` (definition, [line 71](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L71))

> Product modulo `X^5 + X^2 - 1`. With `X^5 = 1 - X^2`, `X^6 = X - X^3`, `X^7 = X^2 - X^4` and
> `X^8 = X^3 + X^2 - 1`, the reduction is folded into the differences `u`, `v`, `w`, `z` of the
> right factor's coefficients.

```lean
def mul (a b : Ext5) : Ext5
```

`KoalaBear.Fast.Ext5.pow` (definition, [line 85](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L85))

> Exponentiation by repeated squaring.

```lean
def pow (a : Ext5) (n : ℕ) : Ext5
```

`KoalaBear.Fast.Ext5.invExp` (definition, [line 88](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L88))

> The Fermat inversion exponent `p^5 - 2`.

```lean
def invExp : ℕ
```

`KoalaBear.Fast.Ext5.inv` (definition, [line 91](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L91))

> Inverse by Fermat's little theorem, `a⁻¹ = a ^ (p^5 - 2)`. The zero element maps to zero.

```lean
def inv (a : Ext5) : Ext5
```

`KoalaBear.Fast.Ext5.inv_def` (theorem, [line 95](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L95))

```lean
theorem inv_def (a : Ext5) : a⁻¹ = inv a
```

`KoalaBear.Fast.Ext5.params` (definition, [line 100](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L100))

> The spec field's parameters: `X^5 + X^2 - 1` over the fast carrier, the lower coefficients
> `(-1, 0, 1, 0, 0)`.

```lean
def params : ExtensionParams Field
```

`KoalaBear.Fast.Ext5.params_eq_map` (theorem, [line 107](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L107))

> The spec field's parameters are those of `KoalaBear.Ext5`, mapped to the fast carrier.

```lean
theorem params_eq_map : params = ext5Params.map (ringEquiv.symm : KoalaBear.Field →+* Field)
```

`KoalaBear.Fast.Ext5.Spec` (abbreviation, [line 123](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L123))

> The spec field `Field[X] / (X^5 + X^2 - 1)`.

```lean
abbrev Spec : Type
```

`KoalaBear.Fast.Ext5.card_spec` (theorem, [line 125](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L125))

```lean
theorem card_spec : Fintype.card Spec = fieldSize ^ 5
```

`KoalaBear.Fast.Ext5.P` (abbreviation, [line 128](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L128))

> The spec field's parameters.

```lean
abbrev P : ExtensionParams Field
```

`KoalaBear.Fast.Ext5.coord` (definition, [line 131](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L131))

> The `k`-th coordinate, or zero past the degree.

```lean
def coord (a : Ext5) : ℕ → Field
```

`KoalaBear.Fast.Ext5.toSpec` (definition, [line 140](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L140))

> The same element of the spec field.

```lean
def toSpec (a : Ext5) : Spec
```

`KoalaBear.Fast.Ext5.ofSpec` (definition, [line 143](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L143))

> The fast element with the spec field element's coordinates.

```lean
def ofSpec (x : Spec) : Ext5
```

`KoalaBear.Fast.Ext5.d_eq` (theorem, [line 146](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L146))

```lean
theorem d_eq : P.d = 5
```

`KoalaBear.Fast.Ext5.coeffNat_toSpec` (theorem, [line 148](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L148))

```lean
theorem coeffNat_toSpec (a : Ext5) {k : ℕ} (hk : k < 5) :
    Ext.coeffNat (toSpec a) k = coord a k
```

`KoalaBear.Fast.Ext5.spec_ext` (theorem, [line 154](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L154))

> Two spec elements agree when their first five coordinates do.

```lean
theorem spec_ext {x y : Spec} (h : ∀ k < 5, Ext.coeffNat x k = Ext.coeffNat y k) :
    x = y
```

`KoalaBear.Fast.Ext5.ext'` (theorem, [line 160](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L160))

```lean
theorem ext' {a b : Ext5} (h0 : a.c0 = b.c0) (h1 : a.c1 = b.c1) (h2 : a.c2 = b.c2)
    (h3 : a.c3 = b.c3) (h4 : a.c4 = b.c4) : a = b
```

`KoalaBear.Fast.Ext5.toSpec_ofSpec` (theorem, [line 164](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L164))

```lean
theorem toSpec_ofSpec (x : Spec) : toSpec (ofSpec x) = x
```

`KoalaBear.Fast.Ext5.ofSpec_toSpec` (theorem, [line 170](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L170))

```lean
theorem ofSpec_toSpec (a : Ext5) : ofSpec (toSpec a) = a
```

`KoalaBear.Fast.Ext5.toSpec_injective` (theorem, [line 178](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L178))

```lean
theorem toSpec_injective : Function.Injective toSpec
```

`KoalaBear.Fast.Ext5.toQuot_toSpec` (theorem, [line 185](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L185))

> The coordinates of `toSpec a` in the adjoined-root quotient.

```lean
theorem toQuot_toSpec (a : Ext5) :
    Ext.toQuot (toSpec a) =
      ι a.c0 + ι a.c1 * Ext.rt P + ι a.c2 * Ext.rt P ^ 2 + ι a.c3 * Ext.rt P ^ 3 +
        ι a.c4 * Ext.rt P ^ 4
```

`KoalaBear.Fast.Ext5.rt_pow_five` (theorem, [line 197](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L197))

> The defining relation of the root in the quotient.

```lean
theorem rt_pow_five : Ext.rt P ^ 5 = 1 - Ext.rt P ^ 2
```

`KoalaBear.Fast.Ext5.toSpec_zero` (theorem, [line 207](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L207))

```lean
theorem toSpec_zero : toSpec 0 = 0
```

`KoalaBear.Fast.Ext5.toSpec_one` (theorem, [line 213](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L213))

```lean
theorem toSpec_one : toSpec 1 = 1
```

`KoalaBear.Fast.Ext5.toSpec_add` (theorem, [line 219](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L219))

```lean
theorem toSpec_add (a b : Ext5) : toSpec (a + b) = toSpec a + toSpec b
```

`KoalaBear.Fast.Ext5.toSpec_neg` (theorem, [line 227](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L227))

```lean
theorem toSpec_neg (a : Ext5) : toSpec (-a) = -toSpec a
```

`KoalaBear.Fast.Ext5.toSpec_sub` (theorem, [line 234](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L234))

```lean
theorem toSpec_sub (a b : Ext5) : toSpec (a - b) = toSpec a - toSpec b
```

`KoalaBear.Fast.Ext5.toSpec_mul` (theorem, [line 242](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L242))

```lean
theorem toSpec_mul (a b : Ext5) : toSpec (a * b) = toSpec a * toSpec b
```

> ### Inversion

`KoalaBear.Fast.Ext5.toSpec_pow` (theorem, [line 263](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L263))

> `toSpec` turns fast powers into spec powers.

```lean
theorem toSpec_pow (a : Ext5) (n : ℕ) : toSpec (pow a n) = toSpec a ^ n
```

`KoalaBear.Fast.Ext5.toSpec_inv` (theorem, [line 270](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L270))

```lean
theorem toSpec_inv (a : Ext5) : toSpec a⁻¹ = (toSpec a)⁻¹
```

`KoalaBear.Fast.Ext5.toSpec_div` (theorem, [line 281](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L281))

```lean
theorem toSpec_div (a b : Ext5) : toSpec (a / b) = toSpec a / toSpec b
```

`KoalaBear.Fast.Ext5.toSpec_ofBase` (theorem, [line 284](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L284))

```lean
theorem toSpec_ofBase (x : Field) : toSpec (ofBase x) = Ext.ofBase x
```

`KoalaBear.Fast.Ext5.toSpec_smul` (theorem, [line 290](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L290))

```lean
theorem toSpec_smul (x : Field) (a : Ext5) : toSpec (smul x a) = x • toSpec a
```

`KoalaBear.Fast.Ext5.specEquiv` (definition, [line 298](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L298))

> The fast and spec quintic extensions are isomorphic rings.

```lean
def specEquiv : Ext5 ≃+* Spec
```

`KoalaBear.Fast.Ext5.specEquiv_apply` (theorem, [line 306](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L306))

```lean
theorem specEquiv_apply (a : Ext5) : specEquiv a = toSpec a
```

`KoalaBear.Fast.Ext5.ringEquivZMod` (definition, [line 309](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L309))

> The fast quintic extension is isomorphic to the quintic extension over `KoalaBear.Field`.

```lean
noncomputable def ringEquivZMod : Ext5 ≃+* KoalaBear.Ext5
```

> ### Encoding

`KoalaBear.Fast.Ext5.toBytes_toSpec` (theorem, [line 325](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean#L325))

> The fast and spec quintic extensions encode the same element identically.

```lean
theorem toBytes_toSpec (a : Ext5) : ByteCodec.toBytes (toSpec a) = ByteCodec.toBytes a
```

## Depends on

- [Serialization of field extensions](../extension/bytes.md)
- [Base change of extension parameters](../extension/map.md)
- [The degree-5 extension of KoalaBear](ext5.md)
- [Fast KoalaBear Field](fast.md)
- [Serialization of the 32-bit Montgomery carrier](../montgomery/part-01/native32bytes.md)

## Sources

- [CompPoly/Fields/KoalaBear/FastExt5.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/KoalaBear/FastExt5.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Fields.KoalaBear.FastExt5.json)
