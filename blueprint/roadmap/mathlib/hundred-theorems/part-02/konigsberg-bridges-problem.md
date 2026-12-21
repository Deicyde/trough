# Königsberg Bridges Problem

The Königsberg graph is not Eulerian.

```lean
Konigsberg.not_isEulerian {u v : Konigsberg.Verts} (p : Konigsberg.graph.Walk u v)
  (h : p.IsEulerian) : False
```

## Depends on

- [List](../../overview/data-structures/list-like-structures/list.md)
- [Natural number](../../overview/general-algebra/numbers/natural-number.md)
- [Simple graph](../../overview/combinatorics/graph-theory/simple-graph.md)

## Proof depends on

- [Characteristic zero](../../overview/general-algebra/field-theory/characteristic-zero.md)
- [Finite set](../../overview/data-structures/sets/finite-set.md)

## Sources

- [Mathlib documentation: `Konigsberg.not_isEulerian`](https://leanprover-community.github.io/mathlib4_docs/Archive/Wiedijk100Theorems/Konigsberg.html#Konigsberg.not_isEulerian)
- [Source of `Konigsberg.not_isEulerian` in Archive/Wiedijk100Theorems/Konigsberg.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Archive/Wiedijk100Theorems/Konigsberg.lean#L79)
- [Freek Wiedijk's 100 theorems, no. 54](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/100.yaml#L279)
