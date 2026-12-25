---
declaration: theorem
origin: cited
lean: Erdos638.erdos_638, Erdos638.erdos_638.variants.subgraph_closed
statement: formalized
---

# Erdős Problem 638

> *References:*
> - [erdosproblems.com/638](https://www.erdosproblems.com/638)
> - [Er97d] Erdős, Paul, *Some recent problems and results in graph theory*. Discrete Math.
>   (1997), 81-85.
> - [Sa26] Saturnino, Brian, *A counterexample to a hereditary triangle Ramsey compactness
>   problem* (2026).
> - [SF26] Star Fleet Math, *Erdős Problem 638: No — Even for the Hereditary Reading* (2026).

*Quoted from [FormalConjectures/ErdosProblems/638.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/638.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/638](https://www.erdosproblems.com/638).

The file states 2 research or textbook statements: 2 solved.

## `Erdos638.erdos_638`

Solved: stated here without proof.

> Let $S$ be a family of finite graphs such that for every $n$ there is some $G_n\in S$
> such that if the edges of $G_n$ are coloured with $n$ colours then there is a monochromatic
> triangle.
>
> Is it true that for every infinite cardinal $\aleph$ there is a graph $G$ of which every
> finite subgraph is in $S$ and if the edges of $G$ are coloured with $\aleph$ many colours
> then there is a monochromatic triangle.
>
> The literal answer is no. A family consisting of graphs containing a triangle satisfies
> all finite-colour hypotheses but excludes the one-vertex subgraph of every nonempty host.
> The linked formalization proves this counterexample [SF26]. Infinite colour cardinals are
> represented by infinite colour types; the host may live in the next universe.
>
> See the [formal Lean proof and statement bridge](https://github.com/AItoBit/formal-conjectures/blob/3b1d20570f88d7d0d7ad4271db811c2b22f7501f/proofs/erdos638/Bridge638.lean).

```lean
theorem erdos_638.{u} :
    ¬ ∀ S : (n : ℕ) → Set (SimpleGraph (Fin n)), IsoClosed S → FiniteRamseyRich S →
      ∀ C : Type u, Infinite C → ∃ (V : Type (u + 1)) (G : SimpleGraph V),
        FiniteSubgraphsIn S G ∧ ArrowsTriangle G C
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/638.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/638.lean#L78).

## `Erdos638.erdos_638.variants.subgraph_closed`

Solved: stated here without proof.

> Does the assertion in Erdős Problem 638 hold when $S$ is closed under taking ordinary
> finite subgraphs?
>
> This also has a negative answer. Saturnino [Sa26] gives a counterexample construction;
> Star Fleet Math [SF26] supplies a complete Lean proof, including the sparse finite Ramsey
> input. The closure condition permits deletion of both vertices and edges.
>
> See the [formal Lean proof and statement bridge](https://github.com/AItoBit/formal-conjectures/blob/3b1d20570f88d7d0d7ad4271db811c2b22f7501f/proofs/erdos638/Bridge638.lean).

```lean
theorem erdos_638.variants.subgraph_closed.{u} :
    ¬ ∀ S : (n : ℕ) → Set (SimpleGraph (Fin n)), SubgraphClosed S → FiniteRamseyRich S →
      ∀ C : Type u, Infinite C → ∃ (V : Type (u + 1)) (G : SimpleGraph V),
        FiniteSubgraphsIn S G ∧ ArrowsTriangle G C
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/638.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/638.lean#L95).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/638.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/638.lean)
- [erdosproblems.com/638](https://www.erdosproblems.com/638)
