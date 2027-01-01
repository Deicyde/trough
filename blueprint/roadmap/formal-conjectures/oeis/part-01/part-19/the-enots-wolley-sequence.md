---
declaration: theorem
origin: cited
lean: OeisA336957.twice_prime_inversions
statement: formalized
---

# The Enots Wolley sequence

> This is the lexicographically earliest infinite sequence of distinct positive integers in which
> each term after the first two shares a prime factor with the preceding term and is coprime to
> the term two places back. It begins with $1,2,6,15,35,14$. We study the order of terms of
> the form $2p$ for odd primes $p$.
>
> *References:*
> - [A336957](https://oeis.org/A336957)
> - [Official initial terms](https://oeis.org/A336957/b336957.txt)
> - [A337275](https://oeis.org/A337275) and [A338074](https://oeis.org/A338074)

*Quoted from [FormalConjectures/OEIS/336957.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/336957.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements and 2 API statements, counted here but not shown.

## `OeisA336957.twice_prime_inversions`

Open: stated without proof.

> N. J. A. Sloane's order conjecture in [A336957](https://oeis.org/A336957), October 21, 2020.
>
> "The differences between the two sequences are caused by the fact that although normally if p
> and q are odd primes with p < q, then 2p precedes 2q, this is not true for the following primes:
> (7,5), (31,29), and (109, 113, 107), which appear in the order shown. We conjecture that these
> are the only exceptions."

```lean
theorem twice_prime_inversions (p q : ℕ) (hp : p.Prime) (hq : q.Prime)
    (hop : Odd p) (hoq : Odd q) (hpq : p < q) :
    (∃ i j : ℕ, 0 < i ∧ i < j ∧ a i = 2 * q ∧ a j = 2 * p) ↔ (p, q) ∈ exceptions
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/336957.lean, line 168](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/336957.lean#L168).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/336957.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/336957.lean)
- [A336957](https://oeis.org/A336957)
