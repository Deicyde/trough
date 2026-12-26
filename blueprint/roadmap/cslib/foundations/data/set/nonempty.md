---
catalog: module
lean: Set.instSingletonNonempty, Set.val_singleton_nonempty
statement: formalized
proof: formalized
---

# Nonempty sets

`Cslib.Foundations.Data.Set.Nonempty`, in [Cslib/Foundations/Data/Set/Nonempty.lean](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Foundations/Data/Set/Nonempty.lean), by Fabrizio Montesi.

> API for the type `{S : Set α // S.Nonempty}` of nonempty sets.

`Set.instSingletonNonempty` (instance, [line 24](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Foundations/Data/Set/Nonempty.lean#L24))

> Singletons are nonempty sets.

```lean
instance instSingletonNonempty : Singleton α {S : Set α // S.Nonempty}
```

`Set.val_singleton_nonempty` (theorem, [line 28](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Foundations/Data/Set/Nonempty.lean#L28))

```lean
theorem val_singleton_nonempty (a : α) : ({a} : {S : Set α // S.Nonempty}).val = {a}
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Foundations/Data/Set/Nonempty.lean at 2fd7d778](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Foundations/Data/Set/Nonempty.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Data.Set.Nonempty.json)
