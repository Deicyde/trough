---
declaration: theorem
origin: cited
lean: OpaqueSet.opaque_square_problem
statement: formalized
---

# The opaque set problem

> An *opaque set* (or *barrier*) for a set $K$ in the plane is a set $S$ that meets every straight
> line meeting $K$; equivalently, $S$ blocks all lines of sight across $K$. The problem, posed by
> Bagemihl in 1959, asks for the shortest opaque set for a given shape, where length is measured by
> one-dimensional Hausdorff measure.
>
> The boundary of a bounded convex set is always an opaque set, so the shortest length is at most the
> perimeter, and it is always at least half the perimeter. For the closed unit square, the boundary
> has length $4$, three sides have length $3$, the Steiner tree of the corners has length
> $1 + \sqrt{3} \approx 2.732$, and the best known opaque set has length
> $\sqrt{2} + \tfrac12\sqrt{6} \approx 2.639$. It is not known whether this is optimal.
>
> *References:*
> - [Wikipedia: Opaque set](https://en.wikipedia.org/wiki/Opaque_set)
> - [Wikipedia: List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics)

*Quoted from [FormalConjectures/Wikipedia/OpaqueSet.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OpaqueSet.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 8 test statements and 7 API statements, counted here but not shown.

## `OpaqueSet.opaque_square_problem`

Open: stated without proof.

> **The opaque set problem for the unit square.** What is the length of the shortest opaque set
> (barrier) for the closed unit square? The best known opaque set has length
> $\sqrt{2} + \tfrac12\sqrt{6} \approx 2.639$, but it is not known whether this is optimal.

```lean
theorem opaque_square_problem : opaqueSquareConstant = opaque_square_problem.answer
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/OpaqueSet.lean, line 176](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OpaqueSet.lean#L176).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/OpaqueSet.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OpaqueSet.lean)
- [Wikipedia: Opaque set](https://en.wikipedia.org/wiki/Opaque_set)
