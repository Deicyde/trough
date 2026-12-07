# Szpilrajn extension theorem

**Szpilrajn extension theorem**: any partial order can be extended to a linear order.

```lean
extend_partialOrder.{u} {α : Type u} (r : α → α → Prop) [IsPartialOrder α r] :
  ∃ s, IsLinearOrder α s ∧ r ≤ s
```

## Depends on

Its statement uses no other concept on these lists.

## Proof depends on

- [Set](../../overview/data-structures/sets/set.md)

## Sources

- [Mathlib documentation: `extend_partialOrder`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Order/Extension/Linear.html#extend_partialOrder)
- [Source of `extend_partialOrder` in Mathlib/Order/Extension/Linear.lean](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/Mathlib/Order/Extension/Linear.lean#L26)
- [1000+ theorems list: Q869647](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/docs/1000.yaml#L1022)
- [1000+ theorems project: Q869647](https://1000-plus.github.io/all.html?length=-1#Q869647)
- [Wikipedia: Szpilrajn extension theorem](https://en.wikipedia.org/wiki/Szpilrajn_extension_theorem)
- [Wikidata: Q869647](https://www.wikidata.org/wiki/Q869647)
