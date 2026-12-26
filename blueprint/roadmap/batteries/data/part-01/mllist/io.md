---
catalog: module
lean: MLList.ofTaskList
statement: formalized
proof: formalized
---

# IO operations using monadic lazy lists

`Batteries.Data.MLList.IO`, in [Batteries/Data/MLList/IO.lean](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/MLList/IO.lean), by Kim Morrison.

`MLList.ofTaskList` (definition, [line 22](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/MLList/IO.lean#L22))

> Give a list of tasks, return the monadic lazy list which
> returns the values as they become available.

```lean
def ofTaskList (tasks : List (Task α)) : MLList BaseIO α
```

## Depends on

- [Monadic lazy lists](basic.md)

## Sources

- [Batteries/Data/MLList/IO.lean at 5da06888](https://github.com/leanprover-community/batteries/blob/5da06888b1dbd455c80946ed0e5cf438795979c5/Batteries/Data/MLList/IO.lean)
- [Declaration ledger](../../../../../sources/batteries/Batteries.Data.MLList.IO.json)
