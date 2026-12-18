---
declaration: theorem
origin: cited
lean: GeodeticGraph.strongly_regular_geodetic_infinite, GeodeticGraph.strongly_regular_geodetic_not_moore
statement: formalized
---

# Strongly regular geodetic graphs

> A graph is geodetic if any two vertices are joined by a unique shortest path. A non-complete
> strongly regular graph is geodetic exactly when any two non-adjacent vertices have exactly one
> common neighbour, that is, when $\mu = 1$.
>
> The known strongly regular geodetic graphs are the $5$-cycle, the Petersen graph and the
> Hoffman–Singleton graph. These are Moore graphs of diameter $2$. It is not known whether there
> are infinitely many strongly regular geodetic graphs, or whether any of them is not a Moore graph
> [BB88].
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Geodetic_graph)
> - [BB88] Blokhuis, A. and Brouwer, A. E., *Geodetic graphs of diameter two*.
>   Geom. Dedicata 25 (1988), 527-533.
> - [DF01] Deutsch, J. and Fisher, P. H., *On strongly regular graphs with $\mu = 1$*.
>   European J. Combin. 22 (2001), 303-306.

*Quoted from [FormalConjectures/Wikipedia/GeodeticGraph.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/GeodeticGraph.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 1 test statement, counted here but not shown.

## `GeodeticGraph.strongly_regular_geodetic_infinite`

Open: stated without proof.

> Are there infinitely many strongly regular geodetic graphs? We ask whether infinitely many
> numbers $n$ are the order of a strongly regular geodetic graph.

```lean
theorem strongly_regular_geodetic_infinite :
    {n : ℕ | ∃ (G : SimpleGraph (Fin n)) (_ : DecidableRel G.Adj),
      IsStronglyRegularGeodetic G}.Infinite
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/GeodeticGraph.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/GeodeticGraph.lean#L71).

## `GeodeticGraph.strongly_regular_geodetic_not_moore`

Open: stated without proof.

> Is there a strongly regular geodetic graph that is not a Moore graph? A strongly regular geodetic
> graph is a Moore graph exactly when it has no triangle, so we ask for one with a triangle.

```lean
theorem strongly_regular_geodetic_not_moore :
    ∃ (n : ℕ) (G : SimpleGraph (Fin n)) (_ : DecidableRel G.Adj),
      IsStronglyRegularGeodetic G ∧ ¬ G.CliqueFree 3
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/GeodeticGraph.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/GeodeticGraph.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/GeodeticGraph.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/GeodeticGraph.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Geodetic_graph)
