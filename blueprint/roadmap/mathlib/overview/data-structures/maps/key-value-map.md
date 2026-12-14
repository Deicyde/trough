# Key-value map

`AList β` is a key-value map stored as a `List` \(i.e. a linked list\).
It is a wrapper around certain `List` functions with the added constraint
that the list have unique keys.

```lean
AList.{u, v} {α : Type u} (β : α → Type v) : Type (max u v)
```

## Depends on

- [List](../list-like-structures/list.md)

## Sources

- [Mathlib documentation: `AList`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/List/AList.html#AList)
- [Source of `AList` in Mathlib/Data/List/AList.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/Data/List/AList.lean#L47)
- [Mathlib overview: Data structures › Maps](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/overview.yaml#L585)
