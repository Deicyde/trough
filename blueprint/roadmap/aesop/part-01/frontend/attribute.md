---
catalog: module
lean: Aesop.Frontend.AttrConfig, Aesop.Frontend.AttrConfig.«elab»
statement: formalized
proof: formalized
---

# Attribute

`Aesop.Frontend.Attribute`, in [Aesop/Frontend/Attribute.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Frontend/Attribute.lean), by Jannis Limperg.

`Aesop.Frontend.AttrConfig` (structure, [line 29](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Frontend/Attribute.lean#L29))

```lean
structure AttrConfig where
  rules : Array RuleExpr
  deriving Inhabited
```

`Aesop.Frontend.AttrConfig.«elab»` (definition, [line 35](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Frontend/Attribute.lean#L35))

```lean
def «elab» (stx : Syntax) : TermElabM AttrConfig
```

## Depends on

- [RuleExpr](ruleexpr.md)

## Proof depends on

- [Frontend/Extension](extension.md)

## Sources

- [Aesop/Frontend/Attribute.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Frontend/Attribute.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Frontend.Attribute.json)
