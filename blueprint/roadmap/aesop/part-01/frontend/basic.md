---
catalog: module
lean: Aesop.Frontend.elabBoolLit
statement: formalized
proof: formalized
---

# Frontend/Basic

`Aesop.Frontend.Basic`, in [Aesop/Frontend/Basic.lean](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Frontend/Basic.lean), by Jannis Limperg.

`Aesop.Frontend.elabBoolLit` (definition, [line 23](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Frontend/Basic.lean#L23))

```lean
def elabBoolLit [Monad m] [MonadRef m] [MonadExceptOf Exception m]
    (stx : TSyntax `Aesop.bool_lit) : m Bool
```

## Depends on

Its statements use no other Aesop module's declarations.

## Sources

- [Aesop/Frontend/Basic.lean at f87ccd51](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Frontend/Basic.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Frontend.Basic.json)
