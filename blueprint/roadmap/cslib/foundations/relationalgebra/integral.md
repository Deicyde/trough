---
catalog: module
lean: Cslib.RelationAlgebra.IsIntegral.relDom_eq_one, Cslib.RelationAlgebra.isIntegral_iff_forall_relDom, Cslib.RelationAlgebra.IsIntegral.relCod_eq_one, Cslib.RelationAlgebra.isIntegral_iff_forall_relCod, Cslib.RelationAlgebra.IsIntegral.mul_eq_bot_iff, Cslib.RelationAlgebra.isIntegral_tfae
statement: formalized
proof: formalized
---

# Integral relation algebras

`Cslib.Foundations.RelationAlgebra.Integral`, in [Cslib/Foundations/RelationAlgebra/Integral.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Integral.lean), by Thomas Waring.

`Cslib.RelationAlgebra.IsIntegral.relDom_eq_one` (lemma, [line 21](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Integral.lean#L21))

```lean
lemma IsIntegral.relDom_eq_one [IsIntegral α] (ha : a ≠ ⊥) : relDom a = 1
```

`Cslib.RelationAlgebra.isIntegral_iff_forall_relDom` (theorem, [line 26](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Integral.lean#L26))

> A relation algebra is integral iff it is nontrivial, and every non-bot element has full
> domain.

```lean
theorem isIntegral_iff_forall_relDom :
    IsIntegral α ↔ Nontrivial α ∧ ∀ a : α, a ≠ ⊥ → relDom a = 1
```

`Cslib.RelationAlgebra.IsIntegral.relCod_eq_one` (lemma, [line 36](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Integral.lean#L36))

```lean
lemma IsIntegral.relCod_eq_one [IsIntegral α] (ha : a ≠ ⊥) : relCod a = 1
```

`Cslib.RelationAlgebra.isIntegral_iff_forall_relCod` (theorem, [line 41](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Integral.lean#L41))

> A relation algebra is integral iff it is nontrivial, and every non-bot element has full
> codomain.

```lean
theorem isIntegral_iff_forall_relCod :
    IsIntegral α ↔ Nontrivial α ∧ ∀ a : α, a ≠ ⊥ → relCod a = 1
```

`Cslib.RelationAlgebra.IsIntegral.mul_eq_bot_iff` (lemma, [line 47](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Integral.lean#L47))

```lean
lemma IsIntegral.mul_eq_bot_iff [IsIntegral α] : a * b = ⊥ ↔ a = ⊥ ∨ b = ⊥
```

`Cslib.RelationAlgebra.isIntegral_tfae` (theorem, [line 57](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Integral.lean#L57))

```lean
theorem isIntegral_tfae (α : Type*) [RelationAlgebra α] [Nontrivial α] :
    [IsIntegral α, ∀ a b : α, a * b = ⊥ → a = ⊥ ∨ b = ⊥,
      ∀ a : α, a ≠ ⊥ → relDom a = 1, ∀ a : α, a ≠ ⊥ → relCod a = 1,
      ∀ a : α, a ≠ ⊥ → a * ⊤ = ⊤, ∀ a : α, a ≠ ⊥ → ⊤ * a = ⊤].TFAE
```

## Depends on

- [Element properties for relation algebras](specialelements.md)

## Sources

- [Cslib/Foundations/RelationAlgebra/Integral.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/RelationAlgebra/Integral.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.RelationAlgebra.Integral.json)
