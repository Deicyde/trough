---
catalog: module
lean: Lean.Meta.evalExprWithSorryCheck
statement: formalized
---

# Eval

`Batteries.Util.Eval`, in [Batteries/Util/Eval.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Util/Eval.lean), by Robin Arnez.

`Lean.Meta.evalExprWithSorryCheck` (definition, [line 21](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Util/Eval.lean#L21)). Its value holds `sorry`.

> An alternative of `evalExpr` that also errors in the presence of `sorry` unless `allowSorry` is
> true. If there is an alternative command that does allow `sorry`s, you can specify it in
> `alternative?`.

```lean
unsafe def Lean.Meta.evalExprWithSorryCheck (α) (type value : Expr)
    (safety := DefinitionSafety.safe) (checkMeta : Bool := true)
    (allowSorry : Bool := false) (alternative? : Option String := none) : MetaM α
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Util/Eval.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Util/Eval.lean)
- [Declaration ledger](../../../sources/batteries/Batteries.Util.Eval.json)
