---
catalog: module
lean: List.take_eq_of_prefix, List.find?_inits_eq_none, List.find?_isPrefix, List.false_of_isPrefix_find?
statement: formalized
proof: formalized
---

# Some miscellaneous results about lists

`Cslib.Foundations.Data.List.Miscellaneous`, in [Cslib/Foundations/Data/List/Miscellaneous.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/List/Miscellaneous.lean), by Ching-Tsun Chou.

`List.take_eq_of_prefix` (theorem, [line 20](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/List/Miscellaneous.lean#L20))

```lean
theorem take_eq_of_prefix {l : ℕ} (hp : x <+: y) (hl : l ≤ x.length) :
    y.take l = x.take l
```

`List.find?_inits_eq_none` (theorem, [line 25](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/List/Miscellaneous.lean#L25))

```lean
theorem find?_inits_eq_none (h : x.inits.find? q = none) (hz : z <+: x) : q z = false
```

`List.find?_isPrefix` (theorem, [line 28](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/List/Miscellaneous.lean#L28))

```lean
theorem find?_isPrefix (h : x.inits.find? q = some y) : y <+: x
```

`List.false_of_isPrefix_find?` (theorem, [line 31](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/List/Miscellaneous.lean#L31))

```lean
theorem false_of_isPrefix_find? (h : x.inits.find? q = some y) (hz : z <+: y)
    (hne : z ≠ y) : q z = false
```

## Depends on

Its statements use no other CSLib module's declarations.

## Sources

- [Cslib/Foundations/Data/List/Miscellaneous.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Foundations/Data/List/Miscellaneous.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Foundations.Data.List.Miscellaneous.json)
