---
catalog: module
lean: Lean.TSyntax.replaceM
statement: formalized
proof: formalized
---

# Helper functions for working with typed syntaxes

`Batteries.Lean.Syntax`, in [Batteries/Lean/Syntax.lean](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Lean/Syntax.lean), by Gabriel Ebner.

`Lean.TSyntax.replaceM` (definition, [line 24](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Lean/Syntax.lean#L24))

> Applies the given function to every subsyntax.
>
> Like `Syntax.replaceM` but for typed syntax.
> (Note there are no guarantees of type correctness here.)

```lean
def TSyntax.replaceM [Monad M] (f : Syntax → M (Option Syntax)) (stx : TSyntax k) : M (TSyntax k)
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Lean/Syntax.lean at 208461cb](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Lean/Syntax.lean)
- [Declaration ledger](../../../sources/batteries/Batteries.Lean.Syntax.json)
