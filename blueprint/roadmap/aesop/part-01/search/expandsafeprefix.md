---
catalog: module
lean: Aesop.SafeExpansionM.State, Aesop.SafeExpansionM, Aesop.expandSafePrefix
statement: formalized
proof: formalized
---

# ExpandSafePrefix

`Aesop.Search.ExpandSafePrefix`, in [Aesop/Search/ExpandSafePrefix.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Search/ExpandSafePrefix.lean), by Jannis Limperg.

`Aesop.SafeExpansionM.State` (structure, [line 21](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Search/ExpandSafePrefix.lean#L21))

```lean
structure SafeExpansionM.State where
  numRapps : Nat := 0
```

`Aesop.SafeExpansionM` (abbreviation, [line 24](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Search/ExpandSafePrefix.lean#L24))

```lean
abbrev SafeExpansionM Q [Queue Q]
```

`Aesop.expandSafePrefix` (definition, [line 74](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Search/ExpandSafePrefix.lean#L74))

```lean
def expandSafePrefix : SearchM Q Bool
```

## Depends on

- [SearchM](searchm.md)

## Proof depends on

- [Expansion](expansion.md)

## Sources

- [Aesop/Search/ExpandSafePrefix.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Search/ExpandSafePrefix.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Search.ExpandSafePrefix.json)
