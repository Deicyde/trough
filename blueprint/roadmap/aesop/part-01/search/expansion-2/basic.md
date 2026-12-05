---
catalog: module
lean: Aesop.runRuleTac
statement: formalized
proof: formalized
---

# Expansion/Basic

`Aesop.Search.Expansion.Basic`, in [Aesop/Search/Expansion/Basic.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Search/Expansion/Basic.lean), by Jannis Limperg.

`Aesop.runRuleTac` (definition, [line 17](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Search/Expansion/Basic.lean#L17))

```lean
def runRuleTac (tac : RuleTac) (ruleName : RuleName)
    (preState : Meta.SavedState) (input : RuleTacInput) :
    BaseM (Except Exception RuleTacOutput)
```

## Depends on

- [Rule Tactic Types](../../ruletac/basic.md)

## Sources

- [Aesop/Search/Expansion/Basic.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Search/Expansion/Basic.lean)
- [Declaration ledger](../../../../../sources/aesop/Aesop.Search.Expansion.Basic.json)
