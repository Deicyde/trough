---
declaration: theorem
origin: cited
lean: ThrackleConjecture.conway_thrackle
statement: formalized
---

# Conway's thrackle conjecture

> *References:*
> - [Wikipedia: Thrackle](https://en.wikipedia.org/wiki/Thrackle)
> - D. R. Woodall, *Thrackles and deadlock*, in *Combinatorial Mathematics and its Applications*
>   (ed. D. J. A. Welsh), Academic Press, 1971, 335–347.
> - L. Lovász, J. Pach, M. Szegedy,
>   [*On Conway's thrackle conjecture*](https://cims.nyu.edu/~pach/publications/thrackle.pdf),
>   Discrete Comput. Geom. 18 (1997), 369–376.
>
> A *thrackle* is a drawing of a graph in the plane in which every pair of edges meets exactly once,
> either at a common endpoint or at a proper crossing. Conway conjectured that a thrackle has at
> most as many edges as vertices.
>
> Every cycle other than the $4$-cycle can be drawn as a thrackle, so the bound would be sharp. The
> conjecture is known for linear thrackles (edges drawn as straight segments) and for $x$-monotone
> drawings, and every thrackle on $n$ vertices is known to have $O(n)$ edges, but the conjecture is
> open in general.
>
> In this file edges are drawn as *polygonal arcs* (polygonal chains), the piecewise linear form of
> Jordan arcs. Restricting to polygonal arcs does not change which graphs are thrackleable:
> [Filković, §2.1](https://arxiv.org/pdf/2612.01414#page=4) reduces drawings by Jordan arcs to polygonal
> drawings, and redraws them so that each crossing lies in the interior of a segment of each edge.

*Quoted from [FormalConjectures/Wikipedia/ThrackleConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ThrackleConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `ThrackleConjecture.conway_thrackle`

Open: stated without proof.

> **Conway's thrackle conjecture.** Every finite thrackle has at most as many edges as vertices.

```lean
theorem conway_thrackle {V : Type} [Fintype V] (G : SimpleGraph V) (hG : Thrackleable G) :
    G.edgeSet.ncard ≤ Fintype.card V
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/ThrackleConjecture.lean, line 137](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ThrackleConjecture.lean#L137).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/ThrackleConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ThrackleConjecture.lean)
- [Wikipedia: Thrackle](https://en.wikipedia.org/wiki/Thrackle)
