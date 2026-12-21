# Intermediate value theorem

**Intermediate Value Theorem** for continuous functions on closed intervals, case
`f a ≤ t ≤ f b`.

```lean
intermediate_value_Icc.{u, u_1} {X : Type u} [TopologicalSpace X]
  [ConditionallyCompleteLinearOrder X] [OrderTopology X] [DenselyOrdered X] {Y : Type u_1}
  [LinearOrder Y] [TopologicalSpace Y] [OrderClosedTopology Y] {a b : X} (hab : a ≤ b) {f : X → Y}
  (hf : ContinuousOn f (Set.Icc a b)) : Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b
```

## Depends on

- [Limit of a map with respect to filters](../general-topology/part-01/limit-of-a-map-with-respect-to-filters.md)
- [Order topology](order-topology.md)

## Proof depends on

- [Closure](../general-topology/part-01/closure.md)
- [Continuous function](../general-topology/part-01/continuous-function.md)

## Sources

- [Mathlib documentation: `intermediate_value_Icc`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Order/IntermediateValue.html#intermediate_value_Icc)
- [Source of `intermediate_value_Icc` in Mathlib/Topology/Order/IntermediateValue.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Topology/Order/IntermediateValue.lean#L579)
- [Mathlib overview: Topology › Topological algebra](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/overview.yaml#L248)
- [Mathlib undergraduate list: Single Variable Real Analysis › Real-valued functions defined on a subset of $\R$](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/undergrad.yaml#L309)
- [Freek Wiedijk's 100 theorems, no. 79](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/100.yaml#L401)
- [1000+ theorems list: Q245098](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/1000.yaml#L263)
- [1000+ theorems project: Q245098](https://1000-plus.github.io/all.html?length=-1#Q245098)
- [Wikipedia: Intermediate value theorem](https://en.wikipedia.org/wiki/Intermediate_value_theorem)
- [Wikidata: Q245098](https://www.wikidata.org/wiki/Q245098)
