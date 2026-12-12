---
catalog: module
lean: Lean.withoutModifyingState'
statement: formalized
proof: formalized
---

# MonadBacktrack

`Batteries.Lean.MonadBacktrack`, in [Batteries/Lean/MonadBacktrack.lean](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Lean/MonadBacktrack.lean), by Jannis Limperg.

`Lean.withoutModifyingState'` (definition, [line 18](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Lean/MonadBacktrack.lean#L18))

> Execute the action `x`, then restore the initial state. Returns the state after
> `x` finished.

```lean
def withoutModifyingState' [Monad m] [MonadBacktrack s m] [MonadFinally m]
    (x : m α) : m (α × s)
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Lean/MonadBacktrack.lean at 7ff8340f](https://github.com/leanprover-community/batteries/blob/7ff8340f517efe4a0ffb8c43926d8e464bfe982b/Batteries/Lean/MonadBacktrack.lean)
- [Declaration ledger](../../../sources/batteries/Batteries.Lean.MonadBacktrack.json)
