---
catalog: module
lean: Cslib.Pi.instRelationAlgebra, Cslib.RelationAlgebraHom.pi, Cslib.RelationAlgebraHom.pi_apply, Cslib.RelationAlgebraHom.injective_pi_iff, Cslib.RelationAlgebraHom.injective_pi_iff_forall_map_eq_bot, Cslib.RelationAlgebraHom.eval, Cslib.RelationAlgebraHom.eval_apply, Cslib.RelationAlgebraHom.piEquiv
statement: formalized
proof: formalized
---

# Products of relation algebras

`Cslib.Foundations.RelationAlgebra.Pi`, in [Cslib/Foundations/RelationAlgebra/Pi.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Pi.lean), by Chris Henson.

> This module defines the relation algebra structure over products. This is a key component of
> the representation of a relation algebra.

`Cslib.Pi.instRelationAlgebra` (instance, [line 24](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Pi.lean#L24))

```lean
instance Pi.instRelationAlgebra {ι : Type*} {β : ι → Type*} [∀ i, RelationAlgebra (β i)] :
    RelationAlgebra (∀ i, β i)
```

`Cslib.RelationAlgebraHom.pi` (definition, [line 35](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Pi.lean#L35))

> The product of `RelationAlgebraHom`s is a `RelationAlgebraHom` into a product.

```lean
def pi (f : ∀ i, RelationAlgebraHom α (β i)) : RelationAlgebraHom α (∀ i, β i)
```

`Cslib.RelationAlgebraHom.pi_apply` (theorem, [line 45](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Pi.lean#L45))

```lean
theorem pi_apply (f : ∀ i, RelationAlgebraHom α (β i)) (a : α) (i : ι) : pi f a i = f i a
```

`Cslib.RelationAlgebraHom.injective_pi_iff` (theorem, [line 48](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Pi.lean#L48))

```lean
theorem injective_pi_iff (f : ∀ i, RelationAlgebraHom α (β i)) :
    Function.Injective (pi f) ↔ ∀ a : α, a ≠ ⊥ → ∃ i, f i a ≠ ⊥
```

`Cslib.RelationAlgebraHom.injective_pi_iff_forall_map_eq_bot` (theorem, [line 52](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Pi.lean#L52))

```lean
theorem injective_pi_iff_forall_map_eq_bot (f : ∀ i, RelationAlgebraHom α (β i)) :
    Function.Injective (pi f) ↔ ∀ a : α, (∀ i, f i a = ⊥) → a = ⊥
```

`Cslib.RelationAlgebraHom.eval` (definition, [line 58](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Pi.lean#L58))

> The `RelationAlgebraHom` into a single fiber.

```lean
def eval (i : ι) : RelationAlgebraHom (∀ i, β i) (β i)
```

`Cslib.RelationAlgebraHom.eval_apply` (theorem, [line 67](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Pi.lean#L67))

```lean
theorem eval_apply (i : ι) (b : ∀ i, β i) : eval β i b = b i
```

`Cslib.RelationAlgebraHom.piEquiv` (definition, [line 73](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Pi.lean#L73))

> The equivalence between products of `RelationAlgebraHom` and the `RelationAlgebraHom` into a
> product that is given by composition of `eval`.

```lean
def piEquiv : (∀ i, RelationAlgebraHom α (β i)) ≃ RelationAlgebraHom α (∀ i, β i)
```

## Depends on

- [Morphisms and isomorphisms of relation algebras](hom.md)

## Sources

- [Cslib/Foundations/RelationAlgebra/Pi.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Pi.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.RelationAlgebra.Pi.json)
