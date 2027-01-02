---
catalog: module
lean: Cslib.infinite_pigeonhole_principle, Cslib.infinite_graph_ramsey, Cslib.infinite_graph_ramsey_of_finite_cover
statement: formalized
proof: formalized
---

# Ramsey theorem for infinite graphs

`Cslib.Foundations.Combinatorics.InfiniteGraphRamsey`, in [Cslib/Foundations/Combinatorics/InfiniteGraphRamsey.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Combinatorics/InfiniteGraphRamsey.lean), by Ching-Tsun Chou, Chris Henson.

> This result really should be in Mathlib, but currently it is not. We do expect
> the Ramsey theorem for infinite hypergraphs to appear in Mathlib eventually and
> this result to be derived as a corollary of the more general result.
>
> The theorem `infinite_graph_ramsey_of_finite_cover` is a corollary of `infinite_graph_ramsey` for a
> finite family of binary relations covering every ordered pair of distinct points.

`Cslib.infinite_pigeonhole_principle` (theorem, [line 34](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Combinatorics/InfiniteGraphRamsey.lean#L34))

> An infinite pigeonhole principle.

```lean
theorem infinite_pigeonhole_principle {X Y : Type*} [Finite Y] (f : X → Y) {s : Set X}
    (h_inf : s.Infinite) : ∃ y, ∃ t, t.Infinite ∧ t ⊆ s ∧ ∀ x ∈ t, f x = y
```

`Cslib.infinite_graph_ramsey` (theorem, [line 128](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Combinatorics/InfiniteGraphRamsey.lean#L128))

> If the edges of an infinite complete graph is assigned a finite number of colors,
> then there must exist a color `c` and an infinite set `s` of vertices such that the edge
> between any two vertices of `s` is assigned the same color `c`.

```lean
theorem infinite_graph_ramsey :
    ∃ c : Color, ∃ s : Set Vertex, s.Infinite ∧
      ∀ e : Finset Vertex, e.card = 2 → ↑e ⊆ s → color e = c
```

`Cslib.infinite_graph_ramsey_of_finite_cover` (theorem, [line 155](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Combinatorics/InfiniteGraphRamsey.lean#L155))

> Given a finite family of relations covering an infinite set, for one of these relations there
> exists an infinite sequence of distinct points such that each point in the sequence is related to
> all subsequent points.

```lean
theorem infinite_graph_ramsey_of_finite_cover {X C : Type*} [Infinite X] [Finite C]
    {R : C → X → X → Prop} (cover : Pairwise fun x y ↦ ∃ b, R b x y) :
    ∃ b, ∃ f : ℕ ↪ X, ∀ ⦃i j⦄, i < j → R b (f i) (f j)
```

## Depends on

Its statements use no other CSLib module's declarations.

## Proof depends on

- [Segments defined by a strictly monotonic function on Nat](../data/nat/segment.md)

## Sources

- [Cslib/Foundations/Combinatorics/InfiniteGraphRamsey.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Foundations/Combinatorics/InfiniteGraphRamsey.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.Combinatorics.InfiniteGraphRamsey.json)
