---
declaration: theorem
origin: cited
lean: Erdos167.erdos_167, Erdos167.erdos_167.variants.three_mul, Erdos167.erdos_167.variants.K4
statement: formalized
---

# Erdős Problem 167

> *References:*
> - [erdosproblems.com/167](https://www.erdosproblems.com/167)
> - [Er88] Erdős, P., *Problems and results in combinatorial analysis and graph theory*.
>   Discrete Math. (1988), 81-92.
> - [Ha99] Haxell, P. E., *Packing and covering triangles in graphs*. Discrete Math. (1999),
>   251-254.
> - [KaPa22] Kahn, J. and Park, J., *Tuza's conjecture for random graphs*. Random Structures
>   Algorithms (2022).

*Quoted from [FormalConjectures/ErdosProblems/167.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/167.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/167](https://www.erdosproblems.com/167).

The file states 3 research or textbook statements: 1 open and 2 textbook results.

## `Erdos167.erdos_167`

Open: stated without proof.

> If $G$ is a graph with at most $k$ edge disjoint triangles then can $G$ be made triangle-free
> after removing at most $2k$ edges?
>
> A problem of Tuza.

```lean
theorem erdos_167 : ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) (k : ℕ),
      (∀ T, IsTrianglePacking G T → T.card ≤ k) → CanBeMadeTriangleFree G (2 * k)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/167.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/167.lean#L48).

## `Erdos167.erdos_167.variants.three_mul`

Textbook result, proved here.

> It is trivial that $G$ can be made triangle-free after removing at most $3k$ edges: delete all
> edges of a maximal family of edge-disjoint triangles.

```lean
theorem erdos_167.variants.three_mul [Fintype V] (G : SimpleGraph V) (k : ℕ)
    (hk : ∀ T, IsTrianglePacking G T → T.card ≤ k) : CanBeMadeTriangleFree G (3 * k)
```

Category `textbook`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/167.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/167.lean#L57).

## `Erdos167.erdos_167.variants.K4`

Textbook result, proved here.

> The example of $K_4$ shows that $2k$ would be best possible: $K_4$ has at most one edge
> disjoint triangle, but cannot be made triangle-free by removing one edge.

```lean
theorem erdos_167.variants.K4 :
    (∀ T, IsTrianglePacking (⊤ : SimpleGraph (Fin 4)) T → T.card ≤ 1) ∧
      ¬ CanBeMadeTriangleFree (⊤ : SimpleGraph (Fin 4)) 1
```

Category `textbook`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/167.lean, line 106](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/167.lean#L106).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/167.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/167.lean)
- [erdosproblems.com/167](https://www.erdosproblems.com/167)
