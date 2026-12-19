---
catalog: module
lean: Aesop.Nanos, Aesop.Nanos.printAsMillis
statement: formalized
proof: formalized
---

# Nanos

`Aesop.Nanos`, in [Aesop/Nanos.lean](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Nanos.lean), by Jannis Limperg.

`Aesop.Nanos` (structure, [line 16](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Nanos.lean#L16))

```lean
structure Nanos where
  nanos : Nat
  deriving Inhabited, BEq, Ord
```

`Aesop.Nanos.printAsMillis` (definition, [line 46](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Nanos.lean#L46))

```lean
def printAsMillis (n : Nanos) : String
```

## Depends on

Its statements use no other Aesop module's declarations.

## Sources

- [Aesop/Nanos.lean at f87ccd51](https://github.com/leanprover-community/aesop/blob/f87ccd51e281863b9c2122609584fed4e6146ead/Aesop/Nanos.lean)
- [Declaration ledger](../../../sources/aesop/Aesop.Nanos.json)
