---
catalog: module
lean: Aesop.Script.UScript.checkIfEnabled, Aesop.checkRenderedScriptIfEnabled
statement: formalized
proof: formalized
---

# Script/Check

`Aesop.Script.Check`, in [Aesop/Script/Check.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Script/Check.lean), by Jannis Limperg.

`Aesop.Script.UScript.checkIfEnabled` (definition, [line 18](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Script/Check.lean#L18))

```lean
def UScript.checkIfEnabled (uscript : UScript) : MetaM Unit
```

`Aesop.checkRenderedScriptIfEnabled` (definition, [line 28](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Script/Check.lean#L28))

```lean
def checkRenderedScriptIfEnabled (script : TSyntax ``tacticSeq)
    (preState : Meta.SavedState) (goal : MVarId) (expectCompleteProof : Bool) :
    MetaM Unit
```

## Depends on

- [Aesop/Check](../check.md)
- [UScript](uscript.md)

## Sources

- [Aesop/Script/Check.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Script/Check.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Script.Check.json)
