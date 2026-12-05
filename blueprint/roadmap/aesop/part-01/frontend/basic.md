---
catalog: module
lean: Aesop.Frontend.elabBoolLit
statement: formalized
proof: formalized
---

# Frontend/Basic

`Aesop.Frontend.Basic`, in [Aesop/Frontend/Basic.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Frontend/Basic.lean), by Jannis Limperg.

`Aesop.Frontend.elabBoolLit` (definition, [line 23](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Frontend/Basic.lean#L23))

```lean
def elabBoolLit [Monad m] [MonadRef m] [MonadExceptOf Exception m]
    (stx : TSyntax `Aesop.bool_lit) : m Bool
```

## Depends on

Its statements use no other Aesop module's declarations.

## Sources

- [Aesop/Frontend/Basic.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Frontend/Basic.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Frontend.Basic.json)
