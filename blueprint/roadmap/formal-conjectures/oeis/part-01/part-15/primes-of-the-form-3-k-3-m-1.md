---
declaration: theorem
origin: cited
lean: OeisA234346.infinite_primes_of_form
statement: formalized
---

# Primes of the form $3^k + 3^m - 1$

> The sequence lists primes of this form for positive exponents $k$ and $m$.
>
> *References:*
> - [A234346](https://oeis.org/A234346)

*Quoted from [FormalConjectures/OEIS/234346.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/234346.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `OeisA234346.infinite_primes_of_form`

Open: stated without proof.

> "Conjecture: For any integer $a > 1$, there are infinitely many primes of the form
> $a^k + a^m - 1$, where $k$ and $m$ are positive integers." — Zhi-Wei Sun, [A234346].

```lean
theorem infinite_primes_of_form (a : ℕ) (ha : 1 < a) :
    {p | IsPrimeOfForm a p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/234346.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/234346.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/234346.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/234346.lean)
- [A234346](https://oeis.org/A234346)
