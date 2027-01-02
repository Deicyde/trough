---
catalog: module
lean: Cslib.Logic.InferenceSystem.IsIntuitionistic, Cslib.Logic.InferenceSystem.derivableIn_bot_imp, Cslib.Logic.InferenceSystem.IsClassical, Cslib.Logic.InferenceSystem.derivableIn_dne, Cslib.Logic.InferenceSystem.IsInconsistent, Cslib.Logic.InferenceSystem.IsConsistent, Cslib.Logic.InferenceSystem.isInconsistent_iff_not_isConsistent
statement: formalized
proof: formalized
---

# API for inference systems

`Cslib.Foundations.Logic.InferenceSystem.Basic`, in [Cslib/Foundations/Logic/InferenceSystem/Basic.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Logic/InferenceSystem/Basic.lean), by Thomas Waring.

`Cslib.Logic.InferenceSystem.IsIntuitionistic` (class, [line 19](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Logic/InferenceSystem/Basic.lean#L19))

> Intuitionistic inference systems derive the principle of explosion.

```lean
class IsIntuitionistic (S α : Type*) [Bot α] [HasImp α] [InferenceSystem S α] where
  /-- A chosen derivation of `⊥ → a`. -/
  derivationBotImp (a : α) : S⇓(⊥ → a)
```

`Cslib.Logic.InferenceSystem.derivableIn_bot_imp` (lemma, [line 23](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Logic/InferenceSystem/Basic.lean#L23))

```lean
lemma derivableIn_bot_imp {S α : Type*} [Bot α] [HasImp α] [InferenceSystem S α]
    [IsIntuitionistic S α] (a : α) : DerivableIn S (⊥ → a)
```

`Cslib.Logic.InferenceSystem.IsClassical` (class, [line 28](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Logic/InferenceSystem/Basic.lean#L28))

> Classical inference systems derive double-negation elimination.

```lean
class IsClassical (S α : Type*) [HasNot α] [HasImp α] [InferenceSystem S α] where
  /-- A chosen derivation of `¬¬a → a`. -/
  derivationDNE (a : α) : S⇓(¬¬a → a)
```

`Cslib.Logic.InferenceSystem.derivableIn_dne` (lemma, [line 32](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Logic/InferenceSystem/Basic.lean#L32))

```lean
lemma derivableIn_dne {S α : Type*} [HasNot α] [HasImp α] [InferenceSystem S α]
    [IsClassical S α] (a : α) : DerivableIn S (¬¬a → a)
```

`Cslib.Logic.InferenceSystem.IsInconsistent` (definition, [line 37](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Logic/InferenceSystem/Basic.lean#L37))

> An inference system is inconsistent if it derives every proposition.

```lean
def IsInconsistent (S α : Type*) [InferenceSystem S α] : Prop
```

`Cslib.Logic.InferenceSystem.IsConsistent` (definition, [line 40](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Logic/InferenceSystem/Basic.lean#L40))

> An inference system is consistent if some proposition is not derivable.

```lean
def IsConsistent (S α : Type*) [InferenceSystem S α] : Prop
```

`Cslib.Logic.InferenceSystem.isInconsistent_iff_not_isConsistent` (lemma, [line 42](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Logic/InferenceSystem/Basic.lean#L42))

```lean
lemma isInconsistent_iff_not_isConsistent {S α : Type*} [InferenceSystem S α] :
  IsInconsistent S α ↔ ¬ IsConsistent S α
```

## Depends on

- [Inference systems](defs.md)
- [Logical operators](../operators.md)

## Sources

- [Cslib/Foundations/Logic/InferenceSystem/Basic.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Logic/InferenceSystem/Basic.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Logic.InferenceSystem.Basic.json)
