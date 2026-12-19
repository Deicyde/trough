---
catalog: module
lean: Aesop.LevelIndex
statement: formalized
proof: formalized
---

# LevelIndex

`Aesop.Forward.LevelIndex`, in [Aesop/Forward/LevelIndex.lean](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Forward/LevelIndex.lean), by Jannis Limperg.

`Aesop.LevelIndex` (structure, [line 12](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Forward/LevelIndex.lean#L12))

```lean
structure LevelIndex where
  toNat : Nat
  deriving Inhabited, BEq, Hashable, DecidableEq, Ord
```

## Depends on

Its statements use no other Aesop module's declarations.

## Sources

- [Aesop/Forward/LevelIndex.lean at f87ccd51](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Forward/LevelIndex.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Forward.LevelIndex.json)
