---
declaration: theorem
origin: cited
lean: OeisA5385.safe_prime_between
statement: formalized
---

# Safe primes

> A safe prime is a prime $p$ for which $(p-1)/2$ is also prime. The sequence lists these
> primes in increasing order.
>
> *References:*
> - [A005385](https://oeis.org/A005385)

*Quoted from [FormalConjectures/OEIS/5385.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/5385.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 11 test statements, counted here but not shown.

## `OeisA5385.safe_prime_between`

Open: stated without proof.

> "Conjecture: there is a strengthening of the Bertrand postulate for n >= 24: the interval
> (n, 2*n) contains a safe prime."
> - Vladimir Shevelev, Jul 06 2015

```lean
theorem safe_prime_between : ∀ n : ℕ, 24 ≤ n → ∃ p, n < p ∧ p < 2 * n ∧ A p
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/5385.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/5385.lean#L80).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/5385.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/5385.lean)
- [A005385](https://oeis.org/A005385)
