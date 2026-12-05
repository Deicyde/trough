---
catalog: module
lean: Aesop.BuiltinRules.splitTarget, Aesop.BuiltinRules.splitHypothesesCore, Aesop.BuiltinRules.splitHypotheses
statement: formalized
proof: formalized
---

# Split

`Aesop.BuiltinRules.Split`, in [Aesop/BuiltinRules/Split.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/Split.lean), by Sebastian Ullrich, Jannis Limperg.

`Aesop.BuiltinRules.splitTarget` (definition, [line 18](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/Split.lean#L18))

```lean
meta def splitTarget : RuleTac
```

`Aesop.BuiltinRules.splitHypothesesCore` (definition, [line 24](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/Split.lean#L24))

```lean
meta partial def splitHypothesesCore (goal : MVarId) :
    ScriptM (Option (Array MVarId))
```

`Aesop.BuiltinRules.splitHypotheses` (definition, [line 38](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/Split.lean#L38))

```lean
meta def splitHypotheses : RuleTac
```

## Depends on

- [Rule Tactic Types](../ruletac/basic.md)
- [SpecificTactics](../script/specifictactics.md)

## Sources

- [Aesop/BuiltinRules/Split.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/Split.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.BuiltinRules.Split.json)
