---
declaration: theorem
origin: cited
lean: RectilinearCrossingNumber.rectilinear_crossing_number
statement: formalized
---

# The rectilinear crossing number of the complete graph

> The *rectilinear crossing number* $\overline{\operatorname{cr}}(G)$ of a graph $G$ is the least
> number of crossings in a drawing of $G$ in the plane in which every edge is a straight line
> segment.
>
> For the complete graph $K_n$, a straight-line drawing is given by placing the $n$ vertices at
> $n$ points of the plane, no three on a line. A quadruple of vertices in convex position determines
> a convex quadrilateral whose diagonals form a single crossing pair of edges, so
> $\overline{\operatorname{cr}}(K_n)$ is the least number of convex quadrilaterals determined by
> $n$ points in the plane, no three on a line.
>
> The values are $0, 0, 0, 0, 1, 3, 9, 19, 36, 62, \dots$ for $n = 1, 2, 3, \dots$
> (OEIS A014540). They are known for $n \leq 27$ and $n = 30$, but no general formula is known, and
> the problem of determining $\overline{\operatorname{cr}}(K_n)$ is open. The rectilinear crossing
> number is closely related to Sylvester's four point problem: the probability that four random
> points in a convex region are in convex position.
>
> *References:*
> - [Wikipedia: Crossing number (graph theory)](https://en.wikipedia.org/wiki/Crossing_number_(graph_theory))
> - [OEIS A014540](https://oeis.org/A014540)
> - A. Brodsky, S. Durocher, E. Gethner, *The rectilinear crossing number of $K_{10}$ is 62*,
>   Electron. J. Combin. 8 (2001), R23.
> - B. M. Ábrego, S. Fernández-Merchant, J. Leaños, G. Salazar, *The maximum number of halving
>   lines and the rectilinear crossing number of $K_n$ for $n \leq 27$*, Electron. Notes Discrete
>   Math. 30 (2008), 261–266.
> - Symmetric configurations and exact values up to $n = 30$,
>   [doi:10.57717/cgt.v5i2.75](https://doi.org/10.57717/cgt.v5i2.75) (2026).

*Quoted from [FormalConjectures/Wikipedia/RectilinearCrossingNumber.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RectilinearCrossingNumber.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `RectilinearCrossingNumber.rectilinear_crossing_number`

Open: stated without proof.

> **The rectilinear crossing number of the complete graph.**
>
> What is the rectilinear crossing number $\overline{\operatorname{cr}}(K_n)$ of the complete graph
> on $n$ vertices, that is, the least number of crossings in a drawing of $K_n$ in which all edges
> are straight line segments? Equivalently, what is the least number of convex quadrilaterals
> determined by a set of $n$ points in the plane, no three on a line?

```lean
theorem rectilinear_crossing_number (n : ℕ) :
    rectilinearCrossingNumber n = rectilinear_crossing_number.answer n
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/RectilinearCrossingNumber.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RectilinearCrossingNumber.lean#L85).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/RectilinearCrossingNumber.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/RectilinearCrossingNumber.lean)
- [Wikipedia: Crossing number (graph theory)](https://en.wikipedia.org/wiki/Crossing_number_%28graph_theory%29)
