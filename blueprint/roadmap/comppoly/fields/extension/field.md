---
catalog: module
lean: CompPoly.Extension.Ext.instNontrivial, CompPoly.Extension.Ext.four_le_card_pow, CompPoly.Extension.Ext.toQuot_surjective, CompPoly.Extension.Ext.toQuot_bijective, CompPoly.Extension.Ext.ringEquivQuot, CompPoly.Extension.Ext.ringEquivQuot_apply, CompPoly.Extension.Ext.instFintypeQuot, CompPoly.Extension.Ext.card_quot, CompPoly.Extension.Ext.inv_zero', CompPoly.Extension.Ext.mul_inv_cancel', CompPoly.Extension.Ext.normQuad_ne_zero, CompPoly.Extension.Ext.inv_eq_invQuad, CompPoly.Extension.Ext.fieldInv, CompPoly.Extension.Ext.fieldInvFast, CompPoly.Extension.Ext.fieldInv_eq_fieldInvFast, CompPoly.Extension.Ext.instField
statement: formalized
proof: formalized
---

# The field structure on an extension

`CompPoly.Fields.Extension.Field`, in [CompPoly/Fields/Extension/Field.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean), by Derek Sorensen.

> `toQuot` is not just injective but bijective: every class in `F[X] / f` has a unique
> representative of degree `< d`. That gives `Ext.ringEquivQuot : Ext P ≃+* AdjoinRoot P.poly`,
> and the separately certified base cardinality gives `Nat.card (Ext P) = q ^ d`. A `Field`
> structure requires `[Finite F]`, `[Fact (Nat.card F = P.q)]`, and irreducibility of the defining
> polynomial.
>
> Inversion is specified by Fermat's little theorem, `x⁻¹ = x ^ (q^d - 2)`, matching how
> `CompPoly/Fields/Montgomery/Native32Field.lean` inverts in the base field. Exponentiation is
> binary, so this costs `O(d · log q)` extension multiplications. At degree two, compiled code
> runs the norm formula of `Extension/Quadratic.lean` instead. The field's inverse is `fieldInv`.
> The `@[csimp]` lemma `fieldInv_eq_fieldInvFast` replaces it with `fieldInvFast`, which
> dispatches on `P.d = 2`. The replacement needs the certificates, so it lives at the field level
> rather than on `Ext.inv`, which also serves parameters without them.
>
> The instance is assembled by hand rather than via `Function.Injective.field`, for the same
> reason as `Ext.instCommRing`: that transport takes `toQuot` as data and would make the whole
> structure `noncomputable`, which then shadows the computable `Mul` and `Pow`. The `qsmul` /
> `nnqsmul` fields use the `castRec` defaults, following `mkDivisionRingInstance` in
> `CompPoly/Fields/Binary/Tower/Concrete/Core.lean`.
>
> ## Main definitions and statements
>
> * `Ext.toQuot_surjective`, `Ext.ringEquivQuot`: `Ext P ≃+* AdjoinRoot P.poly`.
> * `Ext.inv`: Fermat inversion.
> * `Ext.inv_eq_invQuad`: at degree two, Fermat inversion agrees with the norm inverse.
> * `Ext.fieldInv`, `Ext.fieldInvFast`: the field inverse and its compiled implementation.
> * `Ext.instField`: the `Field` structure, given finite base field, certified `Nat.card F = P.q`,
>   and irreducibility of `P.poly`.
>
> ## Implementation notes
>
> The inverse candidate is defined in `Extension/Arithmetic.lean`; its correctness depends on
> the certificates above. `Extension/Cardinality.lean` supplies the finite-coordinate facts
> without importing the polynomial quotient bridge.

`CompPoly.Extension.Ext.instNontrivial` (instance, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L60))

```lean
instance instNontrivial : Nontrivial (Ext P)
```

`CompPoly.Extension.Ext.four_le_card_pow` (theorem, [line 67](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L67))

> `4 ≤ q ^ d`, since `2 ≤ q` and `2 ≤ d`. Used to justify the Fermat exponent `q ^ d - 2`.

```lean
theorem four_le_card_pow [Finite F] [Fact (Nat.card F = P.q)] : 4 ≤ P.q ^ P.d
```

> ### Surjectivity and the ring equivalence

`CompPoly.Extension.Ext.toQuot_surjective` (theorem, [line 76](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L76))

```lean
theorem toQuot_surjective : Function.Surjective (toQuot (P := P))
```

`CompPoly.Extension.Ext.toQuot_bijective` (theorem, [line 96](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L96))

```lean
theorem toQuot_bijective : Function.Bijective (toQuot (P := P))
```

`CompPoly.Extension.Ext.ringEquivQuot` (definition, [line 100](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L100))

> The extension is isomorphic to its specification `F[X] / f`.

```lean
noncomputable def ringEquivQuot (P : ExtensionParams F) : Ext P ≃+* Quot[P]
```

`CompPoly.Extension.Ext.ringEquivQuot_apply` (theorem, [line 103](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L103))

```lean
theorem ringEquivQuot_apply (x : Ext P) : ringEquivQuot P x = toQuot x
```

`CompPoly.Extension.Ext.instFintypeQuot` (instance, [line 106](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L106))

> The quotient is finite, transported along the ring equivalence.

```lean
noncomputable instance instFintypeQuot [Fintype F] : Fintype Quot[P]
```

`CompPoly.Extension.Ext.card_quot` (theorem, [line 109](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L109))

```lean
theorem card_quot [Fintype F] [Fact (Nat.card F = P.q)] : Fintype.card Quot[P] = P.q ^ P.d
```

> ### Inversion
>
> The canonical inverse candidate and its `Inv`/`Div` instances come from the raw arithmetic
> module. The following laws require certified cardinality; cancellation also requires
> irreducibility.

`CompPoly.Extension.Ext.inv_zero'` (theorem, [line 119](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L119))

```lean
theorem inv_zero' [Finite F] [Fact (Nat.card F = P.q)] : (0 : Ext P)⁻¹ = 0
```

> ### The field structure

`CompPoly.Extension.Ext.mul_inv_cancel'` (theorem, [line 129](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L129))

```lean
theorem mul_inv_cancel' {x : Ext P} (hx : x ≠ 0) : x * x⁻¹ = 1
```

`CompPoly.Extension.Ext.normQuad_ne_zero` (theorem, [line 142](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L142))

> At degree two the norm of a nonzero element is nonzero: otherwise its conjugate, which is
> `x⁻¹ · x · conj(x) = x⁻¹ · N(x)`, would vanish.

```lean
theorem normQuad_ne_zero (h : P.d = 2) {x : Ext P} (hx : x ≠ 0) : normQuad h x ≠ 0
```

`CompPoly.Extension.Ext.inv_eq_invQuad` (theorem, [line 150](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L150))

> At degree two, Fermat inversion agrees with the norm inverse.

```lean
theorem inv_eq_invQuad (h : P.d = 2) (x : Ext P) : x⁻¹ = invQuad h x
```

`CompPoly.Extension.Ext.fieldInv` (definition, [line 167](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L167))

> The field inverse: Fermat inversion, carrying the certificates as arguments.
>
> It is reducible, so `(inferInstance : Field (Ext P)).inv x` unfolds to `Ext.inv x`.
> It exists so that `fieldInv_eq_fieldInvFast` can use the certificates: the norm inverse is not
> the Fermat candidate for parameters without them.

```lean
def fieldInv [Finite F] [Fact (Nat.card F = P.q)] [Fact (Irreducible P.poly)]
    (x : Ext P) : Ext P
```

`CompPoly.Extension.Ext.fieldInvFast` (definition, [line 172](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L172))

> The compiled implementation of `fieldInv`: the norm inverse at degree two, Fermat inversion
> at degree three and above.

```lean
def fieldInvFast [Finite F] [Fact (Nat.card F = P.q)] [Fact (Irreducible P.poly)]
    (x : Ext P) : Ext P
```

`CompPoly.Extension.Ext.fieldInv_eq_fieldInvFast` (theorem, [line 176](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L176))

```lean
theorem fieldInv_eq_fieldInvFast : @fieldInv = @fieldInvFast
```

`CompPoly.Extension.Ext.instField` (instance, [line 192](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean#L192))

> The field structure. Every operation is computable. `inv` is `fieldInv`: Fermat exponentiation
> in the proofs, and the norm formula in compiled code at degree two. `div` is `x * y⁻¹`, and the
> rational-scalar fields use the generic `castRec` definitions.

```lean
instance instField : Field (Ext P)
```

## Depends on

- [Bridging `Ext P` to `AdjoinRoot P.poly`](bridge.md)
- [Inversion through the norm at degree two](quadratic.md)

## Proof depends on

- [Finiteness and cardinality of monic quotient presentations](cardinality.md)

## Sources

- [CompPoly/Fields/Extension/Field.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Extension/Field.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Fields.Extension.Field.json)
