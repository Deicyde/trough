---
catalog: module
lean: Aesop.SlotIndex
statement: formalized
proof: formalized
---

# SlotIndex

`Aesop.Forward.SlotIndex`, in [Aesop/Forward/SlotIndex.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Forward/SlotIndex.lean), by Jannis Limperg.

`Aesop.SlotIndex` (structure, [line 12](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Forward/SlotIndex.lean#L12))

```lean
structure SlotIndex where
  toNat : Nat
  deriving Inhabited, BEq, Hashable, DecidableEq, Ord
```

## Depends on

Its statements use no other Aesop module's declarations.

## Sources

- [Aesop/Forward/SlotIndex.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Forward/SlotIndex.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Forward.SlotIndex.json)
