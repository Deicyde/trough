---
declaration: theorem
origin: cited
lean: Erdos916.erdos_916
statement: formalized
---

# Erdős Problem 916

> *References:*
> - [erdosproblems.com/916](https://www.erdosproblems.com/916)
> - [Di60] Dirac, Gabriel Andrew, *In abstrakten Graphen vorhandene vollständige 4-Graphen und ihre
>   Unterteilungen*. Math. Nachr. (1960), 61-85.
> - [Er67b] Erdős, Paul, *Extremal problems in graph theory*. A Seminar on Graph Theory (1967),
>   54-59.
> - [Th74] Thomassen, Carsten, *A minimal condition implying a special $K_4$-subdivision in a
>   graph*. Arch. Math. (Basel) (1974), 210--215.
> - [Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000034)

*Quoted from [FormalConjectures/ErdosProblems/916.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/916.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/916](https://www.erdosproblems.com/916).

The file states 1 research or textbook statement: 1 solved.

## `Erdos916.erdos_916`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000034](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000034).

> Does every graph with $n$ vertices and $2n-2$ edges contain a cycle and another vertex adjacent
> to three vertices on the cycle?
>
> This would be a stronger form of the result of Dirac [Di60] that every such graph contains a
> subgraph homeomorphic to $K_4$. The answer is yes, as proved by Thomassen [Th74].
>
> We assume $n \geq 2$: the graph on one vertex has $2 \cdot 1 - 2 = 0$ edges and no cycle. For
> $n = 2, 3$ no graph has $2n-2$ edges, so these cases hold vacuously.

```lean
theorem erdos_916 :
    ∀ n ≥ 2, ∀ (V : Type) [Fintype V] (G : SimpleGraph V),
      Fintype.card V = n → G.edgeSet.ncard = 2 * n - 2 →
        ∃ (u : V) (c : G.Walk u u), c.IsCycle ∧ ∃ v ∉ c.support,
          ∃ s : Finset V, s.card = 3 ∧ ∀ w ∈ s, w ∈ c.support ∧ G.Adj v w
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/916.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/916.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/916.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/916.lean)
- [erdosproblems.com/916](https://www.erdosproblems.com/916)
