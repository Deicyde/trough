---
declaration: theorem
origin: cited
lean: Mathoverflow104598.mathoverflow_104598
statement: formalized
---

# Mathoverflow 104598

> Let $n$ be a natural number that is not prime, such that $n - 1$ is prime. Is $n$ the sum of two
> primes? This is the special case of Goldbach's conjecture for even numbers that are one more than
> an odd prime. The case $n = 3$ is excluded, since $3$ is not a sum of two primes.
>
> *References:*
> - [mathoverflow/104598](https://mathoverflow.net/questions/104598), asked by user
>   [*Tina*](https://mathoverflow.net/users/25674/tina).

*Quoted from [FormalConjectures/Mathoverflow/104598.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/104598.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow104598.mathoverflow_104598`

Open: stated without proof.

> Is every non-prime $n > 3$ for which $n - 1$ is prime a sum of two primes?

```lean
theorem mathoverflow_104598 :
    ∀ n : ℕ, 3 < n → ¬ n.Prime → (n - 1).Prime →
      ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p + q = n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/104598.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/104598.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/104598.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/104598.lean)
- [mathoverflow/104598](https://mathoverflow.net/questions/104598)
