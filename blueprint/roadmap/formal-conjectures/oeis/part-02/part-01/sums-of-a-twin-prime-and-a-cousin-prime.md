---
declaration: theorem
origin: cited
lean: OeisA401368.twin_cousin_sum
statement: formalized
---

# Sums of a twin prime and a cousin prime

> The sequence counts ordered pairs $(p,q)$ of primes with $p+q=2n$ such that $p$ has a
> prime at distance $2$ and $q$ has a prime at distance $4$. Either neighbor may be on
> either side. For instance, $6=3+3$ uses $5$ and $7$ as the two neighbors.
>
> *References:*
> - [A401368](https://oeis.org/A401368)
> - [A001097](https://oeis.org/A001097)
> - [A023200](https://oeis.org/A023200)
> - [A046132](https://oeis.org/A046132)

*Quoted from [FormalConjectures/OEIS/401368.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/401368.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 10 test statements and 1 API statement, counted here but not shown.

## `OeisA401368.twin_cousin_sum`

Open: stated without proof.

> "Conjecture: a(n) > 0 for all n > 2, i.e., every even number greater than 4 is the sum
> of a twin prime and a cousin prime."

```lean
theorem twin_cousin_sum (n : ℕ) (hn : 2 < n) : 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/401368.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/401368.lean#L105).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/401368.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/401368.lean)
- [A401368](https://oeis.org/A401368)
