---
catalog: module
lean: Aesop.Script.UScript.checkIfEnabled, Aesop.checkRenderedScriptIfEnabled
statement: formalized
proof: formalized
---

# Script/Check

`Aesop.Script.Check`, in [Aesop/Script/Check.lean](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Script/Check.lean), by Jannis Limperg.

`Aesop.Script.UScript.checkIfEnabled` (definition, [line 18](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Script/Check.lean#L18))

```lean
def UScript.checkIfEnabled (uscript : UScript) : MetaM Unit
```

`Aesop.checkRenderedScriptIfEnabled` (definition, [line 28](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Script/Check.lean#L28))

```lean
def checkRenderedScriptIfEnabled (script : TSyntax ``tacticSeq)
    (preState : Meta.SavedState) (goal : MVarId) (expectCompleteProof : Bool) :
    MetaM Unit
```

## Depends on

- [Aesop/Check](../check.md)
- [UScript](uscript.md)

## Sources

- [Aesop/Script/Check.lean at f87ccd51](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Script/Check.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Script.Check.json)
