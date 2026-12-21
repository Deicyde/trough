# Extension by continuity

If `i : X → Y` is a dense inducing, then any function `f : X → Z` "extends" to a function `g =
  IsDenseInducing.extend di f : Y → Z`. If `Z` is Hausdorff and `f` has a continuous extension, then
`g` is the unique such extension. In general, `g` might not be continuous or even extend `f`.

```lean
IsDenseInducing.extend.{u_1, u_2, u_3} {X : Type u_1} {Y : Type u_2} {Z : Type u_3}
  [TopologicalSpace X] [TopologicalSpace Y] {i : X → Y} [TopologicalSpace Z]
  (di : IsDenseInducing i) (f : X → Z) (b : Y) : Z
```

## Depends on

- [Closure](closure.md)
- [Filter](filter.md)
- [Induced topology](induced-topology.md)

## Sources

- [Mathlib documentation: `IsDenseInducing.extend`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/DenseEmbedding.html#IsDenseInducing.extend)
- [Source of `IsDenseInducing.extend` in Mathlib/Topology/DenseEmbedding.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Topology/DenseEmbedding.lean#L134)
- [Mathlib overview: Topology › General topology](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/overview.yaml#L227)
