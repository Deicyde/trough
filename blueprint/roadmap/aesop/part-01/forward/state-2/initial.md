---
catalog: module
lean: Aesop.LocalRuleSet.mkInitialForwardState
statement: formalized
proof: formalized
---

# Initial

`Aesop.Forward.State.Initial`, in [Aesop/Forward/State/Initial.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Forward/State/Initial.lean), by Jannis Limperg.

`Aesop.LocalRuleSet.mkInitialForwardState` (definition, [line 17](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Forward/State/Initial.lean#L17))

```lean
def mkInitialForwardState (goal : MVarId) (rs : LocalRuleSet) :
    BaseM (ForwardState × Array ForwardRuleMatch)
```

## Depends on

- [Forward/State](../state.md)
- [RuleSet](../../../part-02/ruleset.md)

## Sources

- [Aesop/Forward/State/Initial.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Forward/State/Initial.lean)
- [Declaration ledger](../../../../../sources/aesop/Aesop.Forward.State.Initial.json)
