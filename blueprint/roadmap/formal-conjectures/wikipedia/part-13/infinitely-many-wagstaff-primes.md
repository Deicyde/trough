---
declaration: theorem
origin: cited
lean: WagstaffPrime.infinitely_many_wagstaff_primes
statement: formalized
---

# Infinitely many Wagstaff primes

> A Wagstaff prime is a prime of the form $(2^p + 1) / 3$ where $p$ is an odd prime. Wagstaff primes
> appear in the New Mersenne conjecture, which is stated in `Wikipedia/Mersenne.lean`. The
> Wikipedia article says that Wagstaff primes have applications in cryptography.
>
> The Wikipedia article on Wagstaff primes states a more general conjecture: for a base $b \ge 2$
> that does not admit an algebraic factorization, infinitely many odd primes $n$ make
> $(b^n + 1)/(b + 1)$ prime. For $b = 2$ this is the infinitude of Wagstaff primes. Wikipedia's list of unsolved problems in
> mathematics poses "Are there infinitely many Wagstaff primes?" as open.
>
> *References:*
> - [Wikipedia: Wagstaff prime](https://en.wikipedia.org/wiki/Wagstaff_prime)
> - [Wikipedia: List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics#Prime_numbers)

*Quoted from [FormalConjectures/Wikipedia/WagstaffPrime.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/WagstaffPrime.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `WagstaffPrime.infinitely_many_wagstaff_primes`

Open: stated without proof.

> Are there infinitely many odd primes $p$ such that $(2^p + 1) / 3$ is prime?

```lean
theorem infinitely_many_wagstaff_primes :
    {p : ℕ | p.Prime ∧ Odd p ∧ ((2 ^ p + 1) / 3).Prime}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/WagstaffPrime.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/WagstaffPrime.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/WagstaffPrime.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/WagstaffPrime.lean)
- [Wikipedia: Wagstaff prime](https://en.wikipedia.org/wiki/Wagstaff_prime)
