---
declaration: theorem
origin: cited
lean: OeisA2385.palindromic_primes_with_palindromic_prime_indices
statement: formalized
---

# Palindromic primes

> The sequence lists primes whose decimal digits read the same in both directions.
>
> *References:*
> - [A002385](https://oeis.org/A002385)

*Quoted from [FormalConjectures/OEIS/2385.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/2385.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 12 test statements, counted here but not shown.

## `OeisA2385.palindromic_primes_with_palindromic_prime_indices`

Open: stated without proof.

> "Conjecture: The only primes with palindromic prime indices that are palindromic primes
> themselves are 3, 5 and 11."
> - Ivan N. Ianakiev, Oct 10 2014
>
> For a prime $p$, the count of all primes at most $p$ gives its one-based index.

```lean
theorem palindromic_primes_with_palindromic_prime_indices (p : ℕ) :
    A p ∧ A (Nat.primeCounting p) ↔ p = 3 ∨ p = 5 ∨ p = 11
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/2385.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/2385.lean#L91).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/2385.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/2385.lean)
- [A002385](https://oeis.org/A002385)
