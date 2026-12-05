---
catalog: module
lean: Aesop.LevelIndex
statement: formalized
proof: formalized
---

# LevelIndex

`Aesop.Forward.LevelIndex`, in [Aesop/Forward/LevelIndex.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Forward/LevelIndex.lean), by Jannis Limperg.

`Aesop.LevelIndex` (structure, [line 12](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Forward/LevelIndex.lean#L12))

```lean
structure LevelIndex where
  toNat : Nat
  deriving Inhabited, BEq, Hashable, DecidableEq, Ord
```

## Depends on

Its statements use no other Aesop module's declarations.

## Sources

- [Aesop/Forward/LevelIndex.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Forward/LevelIndex.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Forward.LevelIndex.json)
