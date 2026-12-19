---
catalog: module
lean: Aesop.runRuleTac
statement: formalized
proof: formalized
---

# Expansion/Basic

`Aesop.Search.Expansion.Basic`, in [Aesop/Search/Expansion/Basic.lean](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Search/Expansion/Basic.lean), by Jannis Limperg.

`Aesop.runRuleTac` (definition, [line 17](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Search/Expansion/Basic.lean#L17))

```lean
def runRuleTac (tac : RuleTac) (ruleName : RuleName)
    (preState : Meta.SavedState) (input : RuleTacInput) :
    BaseM (Except Exception RuleTacOutput)
```

## Depends on

- [Rule Tactic Types](../../ruletac/basic.md)

## Sources

- [Aesop/Search/Expansion/Basic.lean at f87ccd51](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Search/Expansion/Basic.lean)
- [Declaration ledger](../../../../../sources/aesop/Aesop.Search.Expansion.Basic.json)
