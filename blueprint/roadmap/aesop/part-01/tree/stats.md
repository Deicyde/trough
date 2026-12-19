---
catalog: module
lean: Aesop.Goal.stats, Aesop.collectGoalStatsIfEnabled
statement: formalized
proof: formalized
---

# Stats

`Aesop.Tree.Stats`, in [Aesop/Tree/Stats.lean](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Tree/Stats.lean), by Jannis Limperg.

`Aesop.Goal.stats` (definition, [line 15](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Tree/Stats.lean#L15))

```lean
def Goal.stats (g : Goal) : TreeM GoalStats
```

`Aesop.collectGoalStatsIfEnabled` (definition, [line 28](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Tree/Stats.lean#L28))

```lean
def collectGoalStatsIfEnabled : TreeM Unit
```

## Depends on

- [Traversal](traversal.md)
- [TreeM](treem.md)

## Sources

- [Aesop/Tree/Stats.lean at f87ccd51](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Tree/Stats.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Tree.Stats.json)
