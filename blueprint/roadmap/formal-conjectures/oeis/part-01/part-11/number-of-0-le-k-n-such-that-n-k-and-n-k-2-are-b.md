---
declaration: theorem
origin: cited
lean: OeisA185636.conjecture
statement: formalized
---

# Number of $0 \le k < n$ such that $n + k$ and $n + k^2$ are both prime

> The sequence $a(n)$ (for $n \ge 1$) counts the number of integers $k$ with $0 \le k < n$ such that
> $n + k$ and $n + k^2$ are both prime:
>
> $$a(n) = |\{0 \le k < n : n + k \text{ and } n + k^2 \text{ are both prime}\}|.$$
>
> *References:*
> - [A185636](https://oeis.org/A185636)
> - Z.-W. Sun, "Conjectures on representations involving primes", in: M. Nathanson (ed.),
>   Combinatorial and Additive Number Theory II: CANT, Springer Proc. in Math. & Stat.,
>   Vol. 220, Springer, New York, 2017, pp. 279-310,
>   [arXiv:1211.1588](https://arxiv.org/abs/1211.1588).
> - Z.-W. Sun, "Problems on combinatorial properties of primes",
>   [arXiv:1402.6641](https://arxiv.org/abs/1402.6641).

*Quoted from [FormalConjectures/OEIS/185636.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/185636.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 7 test statements and 1 API statement, counted here but not shown.

## `OeisA185636.conjecture`

Open: stated without proof.

> Conjecture: $a(n) > 0$ for all $n > 1$.
>
> Equivalently (by `forall_gt_one_pos_iff`), for each $n = 1, 2, 3, \ldots$ there is an integer $k$
> among $0, \ldots, n$ such that $n + k$ and $n + k^2$ are both prime (Zhi-Wei Sun's 2017
> USD 100 prize formulation).

```lean
theorem conjecture (n : ℕ) (hn : 1 < n) : 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/185636.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/185636.lean#L103).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/185636.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/185636.lean)
- [A185636](https://oeis.org/A185636)
