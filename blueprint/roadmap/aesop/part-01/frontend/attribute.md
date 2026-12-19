---
catalog: module
lean: Aesop.Frontend.AttrConfig, Aesop.Frontend.AttrConfig.«elab»
statement: formalized
proof: formalized
---

# Attribute

`Aesop.Frontend.Attribute`, in [Aesop/Frontend/Attribute.lean](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Frontend/Attribute.lean), by Jannis Limperg.

`Aesop.Frontend.AttrConfig` (structure, [line 29](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Frontend/Attribute.lean#L29))

```lean
structure AttrConfig where
  rules : Array RuleExpr
  deriving Inhabited
```

`Aesop.Frontend.AttrConfig.«elab»` (definition, [line 35](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Frontend/Attribute.lean#L35))

```lean
def «elab» (stx : Syntax) : TermElabM AttrConfig
```

## Depends on

- [RuleExpr](ruleexpr.md)

## Proof depends on

- [Frontend/Extension](extension.md)

## Sources

- [Aesop/Frontend/Attribute.lean at f87ccd51](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Frontend/Attribute.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Frontend.Attribute.json)
