---
declaration: theorem
origin: cited
lean: chapter45.theorem_1
statement: formalized
proof: formalized
---

# ch45theorem1

Every family of at most $2^{d-1}$ $d$-sets is $2$-colorable, that is, $m(d) > 2^{d-1}$.

## Depends on

Its statement uses no other node of the blueprint.

## Proof

Choose a $2$-coloring uniformly at random. Each $d$-set is monochromatic with probability $2^{-(d-1)}$, and any two monochromatic events intersect at the all-zero coloring, so the union bound is strict and gives probability strictly less than $|\mathcal{F}| 2^{-(d-1)} \le 1$.

## Lean

Formalized as [`chapter45.theorem_1`](https://mo271.github.io/FormalBook/docs/find/#doc/chapter45.theorem_1).

## Sources

- [Formal Book blueprint: chapter/chapter45.tex, line 4](https://github.com/mo271/FormalBook/blob/4e276c1f93ff74fa6e35b9da2295be12c5ecd9c8/blueprint/src/chapter/chapter45.tex#L4)
