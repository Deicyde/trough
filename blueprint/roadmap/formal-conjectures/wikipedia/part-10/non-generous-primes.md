---
declaration: theorem
origin: cited
lean: NonGenerousPrime.exists_other_nonGenerousPrime
statement: formalized
---

# Non-generous primes

> The *least positive primitive root* modulo $m$ is the smallest positive integer $g$ that is a
> primitive root modulo $m$. If $g$ is a primitive root modulo $p^2$, then $g$ is also a primitive
> root modulo $p$, so the least positive primitive root modulo $p^2$ is at least the least positive
> primitive root modulo $p$. A prime $p$ is called *non-generous* if the two are different, i.e. if
> the least positive primitive root modulo $p$ fails to be a primitive root modulo $p^2$.
>
> Only three non-generous primes are known: $2$, $40487$ and $6692367337$ (Paszkiewicz, 2009).
> It is not known whether there are any others.
>
> *References:*
> - [Wikipedia, List of prime numbers: Non-generous primes](https://en.wikipedia.org/wiki/List_of_prime_numbers#Non-generous_primes)
> - [OEIS A055578](https://oeis.org/A055578)
> - A. Paszkiewicz, *A new prime $p$ for which the least primitive root (mod $p$) and the least
>   primitive root (mod $p^2$) are not equal*, Math. Comp. 78 (2009), 1193–1195.

*Quoted from [FormalConjectures/Wikipedia/NonGenerousPrime.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/NonGenerousPrime.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 12 test statements, counted here but not shown.

## `NonGenerousPrime.exists_other_nonGenerousPrime`

Open: stated without proof.

> **Non-generous primes.** Only three non-generous primes are known: $2$, $40487$ and
> $6692367337$. Are there any others?

```lean
theorem exists_other_nonGenerousPrime :
    ∃ p : ℕ, IsNonGenerousPrime p ∧ p ∉ ({2, 40487, 6692367337} : Set ℕ)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/NonGenerousPrime.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/NonGenerousPrime.lean#L112).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/NonGenerousPrime.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/NonGenerousPrime.lean)
- [Wikipedia, List of prime numbers: Non-generous primes](https://en.wikipedia.org/wiki/List_of_prime_numbers#Non-generous_primes)
