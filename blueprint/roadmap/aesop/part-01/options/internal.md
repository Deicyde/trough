---
catalog: module
lean: Aesop.Options', Aesop.Options.toOptions'
statement: formalized
proof: formalized
---

# Internal

`Aesop.Options.Internal`, in [Aesop/Options/Internal.lean](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Options/Internal.lean), by Jannis Limperg.

`Aesop.Options'` (structure, [line 18](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Options/Internal.lean#L18))

```lean
structure Options' extends Options where
  generateScript : Bool
  forwardMaxDepth? : Option Nat
  deriving Inhabited
```

`Aesop.Options.toOptions'` (definition, [line 23](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Options/Internal.lean#L23))

```lean
def Options.toOptions' [Monad m] [MonadOptions m] (opts : Options)
    (forwardMaxDepth? : Option Nat := none) : m Options'
```

## Depends on

- [Aesop/Check](../check.md)
- [Public](public.md)

## Sources

- [Aesop/Options/Internal.lean at b6c08e4a](https://github.com/leanprover-community/aesop/blob/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7/Aesop/Options/Internal.lean)
- [Declaration ledger](../../../../sources/aesop/Aesop.Options.Internal.json)
