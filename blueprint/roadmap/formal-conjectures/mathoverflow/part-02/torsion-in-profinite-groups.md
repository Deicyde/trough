---
declaration: theorem
origin: cited
lean: Mathoverflow196154.exists_profinite_power_mem_closed_infinite_index, Mathoverflow196154.exists_pro_p_power_mem_closed_infinite_index
statement: formalized
---

# Torsion in profinite groups

> *Reference:* [mathoverflow/196154](https://mathoverflow.net/questions/196154)
> asked by user [*Pablo*](https://mathoverflow.net/users/38889/pablo)
>
> A profinite group is a compact, Hausdorff, totally disconnected topological group. It is finitely
> generated (topologically) if some finite subset generates a dense subgroup.

*Quoted from [FormalConjectures/Mathoverflow/196154.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/196154.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow196154.exists_profinite_power_mem_closed_infinite_index`

Open: stated without proof.

> Is there a finitely generated profinite group $G$ with a closed subgroup $K$ of infinite index
> such that for every $g \in G$ there is some $n \geq 1$ with $g^n \in K$?

```lean
theorem exists_profinite_power_mem_closed_infinite_index :
    ∃ (G : Type) (_ : Group G) (_ : TopologicalSpace G) (_ : IsTopologicalGroup G)
      (_ : CompactSpace G) (_ : T2Space G) (_ : TotallyDisconnectedSpace G),
      (∃ S : Finset G, (Subgroup.closure (S : Set G)).topologicalClosure = ⊤) ∧
      ∃ K : Subgroup G, IsClosed (K : Set G) ∧ ¬ K.FiniteIndex ∧
        ∀ g : G, ∃ n : ℕ, 0 < n ∧ g ^ n ∈ K
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md), [22 Topological groups, Lie groups](../../by-subject/part-01/22-topological-groups-lie-groups/README.md). Declared in [FormalConjectures/Mathoverflow/196154.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/196154.lean#L39).

## `Mathoverflow196154.exists_pro_p_power_mem_closed_infinite_index`

Open: stated without proof.

> Can such a $G$ be a pro-$p$ group for some prime $p$, i.e. every open normal subgroup has index a
> power of $p$?

```lean
theorem exists_pro_p_power_mem_closed_infinite_index :
    ∃ (p : ℕ) (_ : p.Prime) (G : Type) (_ : Group G) (_ : TopologicalSpace G)
      (_ : IsTopologicalGroup G) (_ : CompactSpace G) (_ : T2Space G)
      (_ : TotallyDisconnectedSpace G),
      (∀ U : Subgroup G, IsOpen (U : Set G) → U.Normal → ∃ k : ℕ, U.index = p ^ k) ∧
      (∃ S : Finset G, (Subgroup.closure (S : Set G)).topologicalClosure = ⊤) ∧
      ∃ K : Subgroup G, IsClosed (K : Set G) ∧ ¬ K.FiniteIndex ∧
        ∀ g : G, ∃ n : ℕ, 0 < n ∧ g ^ n ∈ K
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md), [22 Topological groups, Lie groups](../../by-subject/part-01/22-topological-groups-lie-groups/README.md). Declared in [FormalConjectures/Mathoverflow/196154.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/196154.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/196154.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/196154.lean)
- [mathoverflow/196154](https://mathoverflow.net/questions/196154)
