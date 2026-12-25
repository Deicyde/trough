---
declaration: theorem
origin: cited
lean: OeisA371823.T_sub_two
statement: formalized
---

# Pattern counts in the rows of A371822

> A371822 is a triangle of permutations. Row $n$ is the lexicographically earliest permutation of
> $\{1, \dots, n\}$ that is obtained from row $n - 1$ by inserting $n$ and optionally shifting
> cyclically, and that maximizes the pattern density. Following the comments in A371822, the
> pattern density of a permutation is the total number of distinct classical patterns of all
> lengths that it contains. A371823 gives $T(n, k)$, the number of distinct patterns of length $k$
> in row $n$.
>
> The published rows deviate from this rule at row $3$ only. The four permutations of length $3$
> other than $[1, 2, 3]$ and $[3, 2, 1]$ all arise from $[1, 2]$ and all have the maximal pattern
> density $4$. The lexicographically earliest of them is $[1, 3, 2]$, but A371822 lists $[3, 1, 2]$,
> and all later rows are built from it. We therefore take row $3$ to be $[3, 1, 2]$ as published,
> and use the rule from row $4$ on. We checked by computer that this reproduces every published row
> of A371822 (rows $1$ to $14$) and every published term of A371823. The test theorems below
> check rows $1$ to $6$ in Lean.
>
> The conjecture recorded in A371823 is $T(n, n - 2) = \lceil n(n-1)/2 \rceil$ for $n > 6$.
> Since $n(n-1)$ is even, the ceiling equals $n(n-1)/2$.
>
> *References:*
> - [A371823](https://oeis.org/A371823)
> - [A371822](https://oeis.org/A371822)

*Quoted from [FormalConjectures/OEIS/371823.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/371823.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `OeisA371823.T_sub_two`

Open: stated without proof.

> The conjecture recorded in A371823: $T(n, n - 2) = \lceil n(n-1)/2 \rceil$ for $n > 6$.

```lean
theorem T_sub_two (n : ℕ) (hn : 6 < n) : T n (n - 2) = n * (n - 1) / 2
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/OEIS/371823.lean, line 113](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/371823.lean#L113).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/371823.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OEIS/371823.lean)
- [A371823](https://oeis.org/A371823)
