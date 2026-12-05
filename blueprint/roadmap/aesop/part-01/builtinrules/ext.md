---
catalog: module
lean: Aesop.BuiltinRules.extCore, Aesop.BuiltinRules.ext
statement: formalized
proof: formalized
---

# BuiltinRules/Ext

`Aesop.BuiltinRules.Ext`, in [Aesop/BuiltinRules/Ext.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/Ext.lean), by Jannis Limperg.

`Aesop.BuiltinRules.extCore` (definition, [line 16](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/Ext.lean#L16))

```lean
meta def extCore (goal : MVarId) : ScriptM (Option (Array MVarId))
```

`Aesop.BuiltinRules.ext` (definition, [line 25](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/Ext.lean#L25))

```lean
meta def ext : RuleTac
```

## Depends on

- [Rule Tactic Types](../ruletac/basic.md)
- [SpecificTactics](../script/specifictactics.md)

## Sources

- [Aesop/BuiltinRules/Ext.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/BuiltinRules/Ext.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.BuiltinRules.Ext.json)
