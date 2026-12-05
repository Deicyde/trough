---
catalog: module
lean: Aesop.BuiltinRules.applyHyp, Aesop.BuiltinRules.applyHyps
statement: formalized
proof: formalized
---

# ApplyHyps

`Aesop.BuiltinRules.ApplyHyps`, in [Aesop/BuiltinRules/ApplyHyps.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/ApplyHyps.lean), by Jannis Limperg.

`Aesop.BuiltinRules.applyHyp` (definition, [line 17](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/ApplyHyps.lean#L17))

```lean
meta def applyHyp (hyp : FVarId) (goal : MVarId) (md : TransparencyMode) :
    BaseM RuleApplication
```

`Aesop.BuiltinRules.applyHyps` (definition, [line 36](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/ApplyHyps.lean#L36))

```lean
meta def applyHyps : RuleTac
```

## Depends on

- [Rule Tactic Types](../ruletac/basic.md)
- [SpecificTactics](../script/specifictactics.md)

## Sources

- [Aesop/BuiltinRules/ApplyHyps.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/ApplyHyps.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.BuiltinRules.ApplyHyps.json)
