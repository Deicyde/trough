---
declaration: theorem
origin: cited
lean: MapFolding.map_folding_count, MapFolding.square_map_folding_count_poly_time
statement: formalized
---

# The map folding enumeration problem

> A rectangular *map* is a sheet of paper divided into an $h \times w$ grid of cells by horizontal
> and vertical creases. Folding the map flat along all of its creases stacks the cells into a single
> pile. The *map folding enumeration problem* asks how many distinct flat foldings an
> $h \times w$ map has, where two foldings are distinct when they give different orders of the
> labeled cells in the pile.
>
> A folding is encoded by the order of the cells in the stack. Draw each crease segment (hinge)
> between two neighbouring cells as an arc joining the positions of the two cells in the stack.
> Horizontal hinges lie on one of two sides of the folded pile according to the parity of their
> column, and vertical hinges lie on one of two further sides according to the parity of their row.
> The order is a flat folding exactly when no two arcs on the same side have alternating endpoints.
>
> For a single row this is the stamp folding problem (OEIS A000136). For square maps the numbers are
> $1, 8, 1368, 300608, \dots$ (OEIS A001418). No simple closed formula is known, and it is open
> whether the number of foldings of an $n \times n$ map can be computed in time polynomial in $n$.
>
> *References:*
> - [Wikipedia: Map folding](https://en.wikipedia.org/wiki/Map_folding)
> - [MathWorld: Map Folding](https://mathworld.wolfram.com/MapFolding.html)
> - [OEIS A001418](https://oeis.org/A001418)
> - W. F. Lunnon, *Multi-dimensional map-folding*, Comput. J. 14 (1971), 75–80.
> - D. J. Smith, *Counting Foldings of a Square Map in Subexponential Time* (2026),
>   https://github.com/zamadatix/square-map-foldings
> - Issue https://github.com/google-deepmind/formal-conjectures/issues/2278

*Quoted from [FormalConjectures/Wikipedia/MapFolding.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MapFolding.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 5 test statements, counted here but not shown.

## `MapFolding.map_folding_count`

Open: stated without proof.

> **The map folding enumeration problem.** How many flat foldings does an $h \times w$ map have?

```lean
theorem map_folding_count (h w : ℕ) : mapFoldings h w = map_folding_count.answer h w
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/MapFolding.lean, line 99](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MapFolding.lean#L99).

## `MapFolding.square_map_folding_count_poly_time`

Open: stated without proof.

> **Complexity of counting square map foldings.** Can the number of flat foldings of an
> $n \times n$ map be computed in time polynomial in $n$?
>
> The input $n$ is given in unary, as a bitstring of length $n$. A subexponential algorithm is known,
> and the count reduces to a single #3SAT instance, but no polynomial-time algorithm is known.

```lean
theorem square_map_folding_count_poly_time :
    ComplexityTheory.IsPolyTime (fun l : List Bool => mapFoldings l.length l.length)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/MapFolding.lean, line 110](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MapFolding.lean#L110).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/MapFolding.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/MapFolding.lean)
- [Wikipedia: Map folding](https://en.wikipedia.org/wiki/Map_folding)
