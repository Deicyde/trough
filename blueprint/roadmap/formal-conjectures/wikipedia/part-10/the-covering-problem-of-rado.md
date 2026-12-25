---
declaration: theorem
origin: cited
lean: RadoCoveringProblem.rado_covering_problem
statement: formalized
---

# The covering problem of Rado

> Tibor Radó observed in 1928 that from any covering of an interval by subintervals one can select
> pairwise disjoint intervals whose total length is at least half the length of the covered
> interval, and asked for the analogous statement in the plane.
>
> Consider finitely many axis-parallel squares in the plane whose union has area $1$. Let
> $m$ be the largest total area of a subcollection of pairwise disjoint squares. **The covering
> problem of Rado** asks for the infimum of $m$ over all such families.
>
> Radó proved that the infimum is at least $1/9$ and conjectured that it is $1/4$. For squares of
> equal size the value $1/4$ is indeed attained, but in 1973 Ajtai constructed squares of two
> sizes for which every pairwise disjoint subcollection has total area at most
> $1/4 - 1/1728$. The exact value of the infimum is unknown.
>
> *References:*
> - [Wikipedia: Covering problem of Rado](https://en.wikipedia.org/wiki/Covering_problem_of_Rado)
> - [Wikipedia: List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics)
> - [BDJ10] S. Bereg, A. Dumitrescu and M. Jiang, *On covering problems of Rado*, Algorithmica 57
>   (2010), 538–561.

*Quoted from [FormalConjectures/Wikipedia/RadoCoveringProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/RadoCoveringProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 7 test statements and 10 API statements, counted here but not shown.

## `RadoCoveringProblem.rado_covering_problem`

Open: stated without proof.

> **The covering problem of Rado** (Tibor Radó, 1928).
>
> If the union of finitely many axis-parallel squares in the plane has area $1$, what is the
> largest total area that a pairwise disjoint subcollection of the squares is guaranteed to have?
> Equivalently, what is the infimum, over all such families, of the largest total area of a
> pairwise disjoint subfamily? Radó showed that this constant is at least $1/9$ and conjectured
> $1/4$; Ajtai (1973) disproved the conjecture by exhibiting a family with ratio less than $1/4$.
> The exact value is unknown.

```lean
theorem rado_covering_problem : radoConstant = rado_covering_problem.answer
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Wikipedia/RadoCoveringProblem.lean, line 186](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/RadoCoveringProblem.lean#L186).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/RadoCoveringProblem.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/RadoCoveringProblem.lean)
- [Wikipedia: Covering problem of Rado](https://en.wikipedia.org/wiki/Covering_problem_of_Rado)
