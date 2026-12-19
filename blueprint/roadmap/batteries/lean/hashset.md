---
catalog: module
lean: Std.HashSet.anyM, Std.HashSet.allM
statement: formalized
proof: formalized
---

# HashSet

`Batteries.Lean.HashSet`, in [Batteries/Lean/HashSet.lean](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Lean/HashSet.lean), by Jannis Limperg.

`Std.HashSet.anyM` (definition, [line 20](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Lean/HashSet.lean#L20))

> `O(n)`. Returns `true` if `f` returns `true` for any element of the set.

```lean
def anyM [Monad m] (s : HashSet α) (f : α → m Bool) : m Bool
```

`Std.HashSet.allM` (definition, [line 30](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Lean/HashSet.lean#L30))

> `O(n)`. Returns `true` if `f` returns `true` for all elements of the set.

```lean
def allM [Monad m] (s : HashSet α) (f : α → m Bool) : m Bool
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Lean/HashSet.lean at 208461cb](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Lean/HashSet.lean)
- [Declaration ledger](../../../sources/batteries/Batteries.Lean.HashSet.json)
