---
catalog: module
lean: Aesop.LocalRuleSet.mkInitialForwardState
statement: formalized
proof: formalized
---

# Initial

`Aesop.Forward.State.Initial`, in [Aesop/Forward/State/Initial.lean](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Forward/State/Initial.lean), by Jannis Limperg.

`Aesop.LocalRuleSet.mkInitialForwardState` (definition, [line 17](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Forward/State/Initial.lean#L17))

```lean
def mkInitialForwardState (goal : MVarId) (rs : LocalRuleSet) :
    BaseM (ForwardState × Array ForwardRuleMatch)
```

## Depends on

- [Forward/State](../state.md)
- [RuleSet](../../../part-02/ruleset.md)

## Sources

- [Aesop/Forward/State/Initial.lean at f87ccd51](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Forward/State/Initial.lean)
- [Declaration ledger](../../../../../sources/aesop/Aesop.Forward.State.Initial.json)
