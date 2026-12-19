---
catalog: module
lean: Bool.lt_wfRel, Bool.gt_wfRel
statement: formalized
proof: formalized
---

# Bool

`Batteries.Data.Bool`, in [Batteries/Data/Bool.lean](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Data/Bool.lean), by Chad Sharp.

> This file contains `WellFoundedRelation` instances `Bool`.
>
> They are provided as defs rather than instances, despite WellFoundedRelation being a class, as we
> provide versions for both < and >. If you need instances, you may use the WellFoundedLT and
> WellFoundedGT classes available in Mathlib.

`Bool.lt_wfRel` (definition, [line 20](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Data/Bool.lean#L20))

> Boolean '<' is well founded

```lean
def Bool.lt_wfRel : WellFoundedRelation Bool
```

`Bool.gt_wfRel` (definition, [line 28](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Data/Bool.lean#L28))

> Boolean '>' is well founded

```lean
def Bool.gt_wfRel : WellFoundedRelation Bool
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Data/Bool.lean at 208461cb](https://github.com/leanprover-community/batteries/blob/208461cbfb241b1a1c2bcb0b3f8e5d8f26a0d5a4/Batteries/Data/Bool.lean)
- [Declaration ledger](../../../../sources/batteries/Batteries.Data.Bool.json)
