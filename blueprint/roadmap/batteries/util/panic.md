---
catalog: module
lean: Batteries.panicWith, Batteries.panicWith_eq
statement: formalized
proof: formalized
---

# Panic

`Batteries.Util.Panic`, in [Batteries/Util/Panic.lean](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Util/Panic.lean), by François G. Dorais.

`Batteries.panicWith` (definition, [line 13](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Util/Panic.lean#L13))

> Panic with a specific default value `v`.

```lean
def panicWith (v : α) (msg : String) : α
```

`Batteries.panicWith_eq` (theorem, [line 15](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Util/Panic.lean#L15))

```lean
theorem panicWith_eq (v : α) (msg) : panicWith v msg = v
```

## Depends on

Its statements use no other Batteries module's declarations.

## Sources

- [Batteries/Util/Panic.lean at 16e5a1e0](https://github.com/leanprover-community/batteries/blob/16e5a1e07ac6a260797ded8a9ec8e492f96295aa/Batteries/Util/Panic.lean)
- [Declaration ledger](../../../sources/batteries/Batteries.Util.Panic.json)
