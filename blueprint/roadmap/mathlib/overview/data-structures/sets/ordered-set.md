# Ordered set

An `Ordset α` is a finite set of values, represented as a tree. The operations on this type
maintain that the tree is balanced and correctly stores subtree sizes at each level. The
correctness property of the tree is baked into the type, so all operations on this type are correct
by construction.

```lean
Ordset.{u_2} (α : Type u_2) [Preorder α] : Type u_2
```

## Depends on

- [Size-balanced binary search tree](../trees/size-balanced-binary-search-tree.md)

## Sources

- [Mathlib documentation: `Ordset`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Ordmap/Ordset.html#Ordset)
- [Source of `Ordset` in Mathlib/Data/Ordmap/Ordset.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Data/Ordmap/Ordset.lean#L653)
- [Mathlib overview: Data structures › Sets](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/overview.yaml#L583)
