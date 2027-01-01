---
declaration: theorem
origin: cited
lean: OeisA6450.superprime_firoozbakht
statement: formalized
---

# Prime-indexed primes

> Writing $p_n$ for the $n$-th prime with $p_1 = 2$, the prime-indexed primes form the
> sequence $a(n) = p_{p_n}$. Sun's analogue of Firoozbakht's conjecture concerns the
> successive roots $\sqrt[n]{a(n)}$.
>
> *References:*
> - [A006450](https://oeis.org/A006450)

*Quoted from [FormalConjectures/OEIS/6450.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/6450.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements, counted here but not shown.

## `OeisA6450.superprime_firoozbakht`

Open: stated without proof.

> "I conjecture that the sequence a(n)^(1/n) (n = 1,2,3,...) is strictly decreasing."
> – Zhi-Wei Sun, August 17, 2015, [A006450](https://oeis.org/A006450).
>
> For $n \ge 1$, raising both roots to the power $n(n+1)$ gives the equivalent inequality
> $a(n+1)^n < a(n)^{n+1}$.

```lean
theorem superprime_firoozbakht (n : ℕ) (hn : 1 ≤ n) :
    a (n + 1) ^ n < a n ^ (n + 1)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/6450.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/6450.lean#L75).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/6450.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/6450.lean)
- [A006450](https://oeis.org/A006450)
