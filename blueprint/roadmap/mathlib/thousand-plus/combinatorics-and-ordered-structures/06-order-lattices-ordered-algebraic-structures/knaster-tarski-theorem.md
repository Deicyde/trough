# Knaster–Tarski theorem

**Knaster-Tarski Theorem**: The fixed points of `f` form a complete lattice.

```lean
fixedPoints.completeLattice.{u} {α : Type u} [CompleteLattice α] (f : α →o α) :
  CompleteLattice ↑(Function.fixedPoints ⇑f)
```

## Depends on

- [Fixed points](../../../overview/dynamics/general-theory/fixed-points.md)

## Sources

- [Mathlib documentation: `fixedPoints.completeLattice`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Order/FixedPoints.html#fixedPoints.completeLattice)
- [Source of `fixedPoints.completeLattice` in Mathlib/Order/FixedPoints.lean](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/Mathlib/Order/FixedPoints.lean#L254)
- [1000+ theorems list: Q609612](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/docs/1000.yaml#L623)
- [1000+ theorems project: Q609612](https://1000-plus.github.io/all.html?length=-1#Q609612)
- [Wikipedia: Knaster–Tarski theorem](https://en.wikipedia.org/wiki/Knaster%E2%80%93Tarski_theorem)
- [Wikidata: Q609612](https://www.wikidata.org/wiki/Q609612)
