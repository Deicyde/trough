---
catalog: module
lean: Aesop.GoalWithMVars, Aesop.GoalWithMVars.ofMVarId
statement: formalized
proof: formalized
---

# GoalWithMVars

`Aesop.Script.GoalWithMVars`, in [Aesop/Script/GoalWithMVars.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Script/GoalWithMVars.lean).

`Aesop.GoalWithMVars` (structure, [line 12](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Script/GoalWithMVars.lean#L12))

```lean
structure GoalWithMVars where
  goal : MVarId
  mvars : Std.HashSet MVarId
  deriving Inhabited
```

`Aesop.GoalWithMVars.ofMVarId` (definition, [line 26](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Script/GoalWithMVars.lean#L26))

```lean
def ofMVarId (goal : MVarId) : MetaM GoalWithMVars
```

## Depends on

Its statements use no other Aesop module's declarations.

## Sources

- [Aesop/Script/GoalWithMVars.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Script/GoalWithMVars.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Script.GoalWithMVars.json)
