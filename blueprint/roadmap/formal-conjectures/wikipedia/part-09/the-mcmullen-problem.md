---
declaration: theorem
origin: cited
lean: McMullenProblem.mcmullen_problem, McMullenProblem.mcmullen_conjecture
statement: formalized
---

# The McMullen problem

> The *McMullen problem*, communicated by Peter McMullen to David Larman, asks: what is the largest
> number $\nu(d)$ such that any $\nu(d)$ points in general position in $\mathbb{R}^d$ can be mapped
> into convex position by a projective transformation?
>
> Larman (1972) proved $2d + 1 \leq \nu(d) \leq (d + 1)^2$. The upper bound was improved by
> Las Vergnas (1986) to $\nu(d) \leq (d + 1)(d + 2) / 2$ and by Ramírez Alfonsín (2001) to
> $\nu(d) \leq 2d + \lceil (d + 1) / 2 \rceil$. It is conjectured that $\nu(d) = 2d + 1$, which is
> known for $d = 2, 3, 4$.
>
> A *projective transformation* of $\mathbb{R}^d$ is given in homogeneous coordinates by an
> invertible $(d + 1) \times (d + 1)$ matrix $M$: the point $x$ is sent to the point whose
> homogeneous coordinates are $M (x, 1)$, provided the last coordinate of $M (x, 1)$ is nonzero.
>
> *References:*
> - [Wikipedia: McMullen problem](https://en.wikipedia.org/wiki/McMullen_problem)
> - [Wikipedia: List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics)
> - [La72] D. G. Larman, *On sets projectively equivalent to the vertices of a convex polytope*,
>   Bull. London Math. Soc. 4 (1972), 6–12.
> - [RA01] J. L. Ramírez Alfonsín, *Lawrence oriented matroids and a problem of McMullen on
>   projective equivalences of polytopes*, European J. Combin. 22 (2001), 723–731.
> - [FLS01] D. Forge, M. Las Vergnas and P. Schuchert, *10 points in dimension 4 not projectively
>   equivalent to the vertices of a convex polytope*, European J. Combin. 22 (2001), 705–708.

*Quoted from [FormalConjectures/Wikipedia/McMullenProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/McMullenProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 12 test statements and 5 API statements, counted here but not shown.

## `McMullenProblem.mcmullen_problem`

Open: stated without proof.

> **The McMullen problem.** Determine the largest number $\nu(d)$ such that any $\nu(d)$ points in
> general position in $\mathbb{R}^d$ can be mapped into convex position by a projective
> transformation.

```lean
theorem mcmullen_problem (d : ℕ) (hd : 2 ≤ d) : nu d = mcmullen_problem.answer d
```

Category `research open`; AMS [51 Geometry](../../by-subject/part-02/51-geometry/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/McMullenProblem.lean, line 107](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/McMullenProblem.lean#L107).

## `McMullenProblem.mcmullen_conjecture`

Open: stated without proof.

> **McMullen's conjecture.** $\nu(d) = 2d + 1$ for every $d \geq 2$. This is known for
> $d = 2, 3, 4$ [La72, FLS01].

```lean
theorem mcmullen_conjecture (d : ℕ) (hd : 2 ≤ d) : nu d = 2 * d + 1
```

Category `research open`; AMS [51 Geometry](../../by-subject/part-02/51-geometry/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/McMullenProblem.lean, line 115](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/McMullenProblem.lean#L115).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/McMullenProblem.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/McMullenProblem.lean)
- [Wikipedia: McMullen problem](https://en.wikipedia.org/wiki/McMullen_problem)
