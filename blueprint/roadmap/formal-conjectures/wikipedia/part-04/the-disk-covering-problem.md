---
declaration: theorem
origin: cited
lean: DiskCoveringProblem.disk_covering_problem
statement: formalized
---

# The disk covering problem

> The *disk covering problem* asks for the smallest radius $r(n)$ such that $n$ disks of radius
> $r(n)$ can be arranged so as to cover the closed unit disk.
>
> The exact value of $r(n)$ is known for a few small $n$, for example $r(1) = r(2) = 1$,
> $r(3) = \sqrt 3 / 2$, $r(4) = \sqrt 2 / 2$ and $r(7) = 1/2$, but is open in general.
>
> *References:*
> - [Wikipedia: Disk covering problem](https://en.wikipedia.org/wiki/Disk_covering_problem)
> - [Wikipedia: List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics)
> - R. Kershner, *The number of circles covering a set*, American Journal of Mathematics 61
>   (1939), 665–671.
> - E. Friedman, *Circles Covering Circles*, https://erich-friedman.github.io/packing/circovcir/

*Quoted from [FormalConjectures/Wikipedia/DiskCoveringProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DiskCoveringProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements and 8 API statements, counted here but not shown.

## `DiskCoveringProblem.disk_covering_problem`

Open: stated without proof.

> **The disk covering problem.** What is the smallest radius $r(n)$ such that $n$ disks of radius
> $r(n)$ can cover the closed unit disk?

```lean
theorem disk_covering_problem (n : ℕ) (hn : 1 ≤ n) :
    diskCoveringRadius n = disk_covering_problem.answer n
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/DiskCoveringProblem.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DiskCoveringProblem.lean#L63).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/DiskCoveringProblem.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/DiskCoveringProblem.lean)
- [Wikipedia: Disk covering problem](https://en.wikipedia.org/wiki/Disk_covering_problem)
