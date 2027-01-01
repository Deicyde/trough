---
declaration: theorem
origin: cited
lean: KobonTriangleProblem.kobon_triangle_problem
statement: formalized
---

# The Kobon triangle problem

> The *Kobon triangle problem*, posed by Kobon Fujimura, asks for the largest number $N(k)$ of
> non-overlapping triangles formed by an arrangement of $k$ lines in the plane.
>
> A triangle of an arrangement is a bounded triangular region whose three sides lie on three lines
> of the arrangement and whose interior is not crossed by any other line of the arrangement.
>
> Tamura proved $N(k) \leq \lfloor k(k-2)/3 \rfloor$ for $k \ge 3$. Clément and Bader proposed
> that this bound cannot be reached when $k \equiv 0, 2 \pmod 6$, but their argument has a gap for
> arrangements with multiple intersection points, so this improvement is still regarded as
> conjectural for unrestricted arrangements. The exact value of $N(k)$ is known for
> $k \leq 13$ and for several larger values, but is open in general.
>
> *References:*
> - [Wikipedia: Kobon triangle problem](https://en.wikipedia.org/wiki/Kobon_triangle_problem)
> - [Wikipedia: List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics)
> - [OEIS A006066](https://oeis.org/A006066)
> - N. Bartholdi, J. Blanc, S. Loisel, *On simple arrangements of lines and pseudo-lines in
>   $\mathbb{P}^2$ and $\mathbb{R}^2$ with the maximum number of triangles*, Contemp. Math. 453
>   (2008), 105–116.

*Quoted from [FormalConjectures/Wikipedia/KobonTriangleProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/KobonTriangleProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements and 10 API statements, counted here but not shown.

## `KobonTriangleProblem.kobon_triangle_problem`

Open: stated without proof.

> **The Kobon triangle problem.** What is the largest number $N(k)$ of non-overlapping triangles
> whose sides lie on an arrangement of $k$ lines in the plane?

```lean
theorem kobon_triangle_problem (k : ℕ) : kobonNumber k = kobon_triangle_problem.answer k
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [51 Geometry](../../by-subject/part-02/51-geometry/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/KobonTriangleProblem.lean, line 115](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/KobonTriangleProblem.lean#L115).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/KobonTriangleProblem.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/KobonTriangleProblem.lean)
- [Wikipedia: Kobon triangle problem](https://en.wikipedia.org/wiki/Kobon_triangle_problem)
