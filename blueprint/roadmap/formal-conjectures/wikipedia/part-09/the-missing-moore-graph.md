---
declaration: theorem
origin: cited
lean: MooreGraph.moore_graph_degree_57, MooreGraph.moore_graph_degree_57.variants.hoffman_singleton, MooreGraph.moore_graph_degree_57.variants.card
statement: formalized
---

# The missing Moore graph

> A Moore graph of diameter $2$ is a $d$-regular graph with diameter $2$ and girth $5$. Such a graph
> has exactly $d^2 + 1$ vertices. Hoffman and Singleton proved that $d \in \{2, 3, 7, 57\}$ [HS60].
> The $5$-cycle, the Petersen graph and the Hoffman–Singleton graph are the Moore graphs of degree
> $2$, $3$ and $7$. It is unknown whether a Moore graph of degree $57$ exists. It would have
> $3250$ vertices.
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Moore_graph)
> - [HS60] Hoffman, A. J. and Singleton, R. R., *On Moore graphs with diameters 2 and 3*.
>   IBM J. Res. Develop. 4 (1960), 497-504.
> - [Da19] Dalfó, C., *A survey on the missing Moore graph*. Linear Algebra Appl. 569 (2019), 1-14.

*Quoted from [FormalConjectures/Wikipedia/MooreGraph.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MooreGraph.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved.

## `MooreGraph.moore_graph_degree_57`

Open: stated without proof.

> Does there exist a Moore graph of degree $57$, that is, a $57$-regular graph with diameter $2$
> and girth $5$? Such a graph has $57^2 + 1 = 3250$ vertices.

```lean
theorem moore_graph_degree_57 :
    ∃ (G : SimpleGraph (Fin 3250)) (_ : DecidableRel G.Adj),
      G.IsRegularOfDegree 57 ∧ G.diam = 2 ∧ G.girth = 5
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/MooreGraph.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MooreGraph.lean#L47).

## `MooreGraph.moore_graph_degree_57.variants.hoffman_singleton`

Solved: stated here without proof.

> Hoffman–Singleton theorem: if a $d$-regular graph has diameter $2$ and girth $5$, then
> $d \in \{2, 3, 7, 57\}$ [HS60].

```lean
theorem moore_graph_degree_57.variants.hoffman_singleton {V : Type*} [Fintype V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (d : ℕ) (hd : G.IsRegularOfDegree d)
    (hdiam : G.diam = 2) (hgirth : G.girth = 5) : d ∈ ({2, 3, 7, 57} : Finset ℕ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/MooreGraph.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MooreGraph.lean#L57).

## `MooreGraph.moore_graph_degree_57.variants.card`

Proved here.

> A $d$-regular graph with diameter $2$ and girth $5$ has exactly $d^2 + 1$ vertices [HS60].

```lean
theorem moore_graph_degree_57.variants.card {V : Type*} [Fintype V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (d : ℕ) (hd : G.IsRegularOfDegree d)
    (hdiam : G.diam = 2) (hgirth : G.girth = 5) : Fintype.card V = d ^ 2 + 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/MooreGraph.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MooreGraph.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/MooreGraph.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MooreGraph.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Moore_graph)
