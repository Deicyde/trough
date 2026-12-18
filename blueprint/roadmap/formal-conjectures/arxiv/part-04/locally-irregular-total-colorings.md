---
declaration: theorem
origin: cited
lean: Arxiv.«2603.13178».tlir_le_two
statement: formalized
---

# Locally irregular total colorings

> Colour both the vertices and the edges of a graph $G$ with $k$ colours. A colour class $i$ gives a
> total subgraph: its edges, its full vertices (the vertices of colour $i$) and its empty vertices
> (the ends of its edges that have another colour). The *total degree* of a vertex in a class is the
> number of edges of that colour at the vertex, plus $1$ if the vertex itself has that colour. The
> colouring is locally irregular if in every class the two ends of every edge have different total
> degrees. Let $\mathrm{tlir}(G)$ be the least number of colours that suffice. Baudon, Bensmail,
> Przybyło and Woźniak conjectured in 2015 that $\mathrm{tlir}(G) \le 2$ for every graph. The paper
> proves this for cacti, subcubic graphs and split graphs.
>
> *Reference:* [arxiv/2603.13178](https://arxiv.org/abs/2603.13178)
> **Locally Irregular Total Colorings of Graphs**
> by *Anna Flaszczyńska, Aleksandra Gorzkowska, Igor Grzelec, Alfréd Onderko and Mariusz Woźniak*

*Quoted from [FormalConjectures/Arxiv/2603.13178/LocallyIrregularTotal.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.13178/LocallyIrregularTotal.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2603.13178».tlir_le_two`

Open: stated without proof.

> **Total Local Irregularity Conjecture**: every finite graph has a locally irregular total
> colouring with $2$ colours.

```lean
theorem tlir_le_two (G : SimpleGraph V) [DecidableRel G.Adj] :
    ∃ (cv : V → Fin 2) (ce : Sym2 V → Fin 2), IsLocallyIrregularTotalColoring G cv ce
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2603.13178/LocallyIrregularTotal.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.13178/LocallyIrregularTotal.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2603.13178/LocallyIrregularTotal.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.13178/LocallyIrregularTotal.lean)
- [arxiv/2603.13178](https://arxiv.org/abs/2603.13178)
