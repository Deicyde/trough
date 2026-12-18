---
declaration: theorem
origin: cited
lean: OeisA224748.kamenetsky_conjecture
statement: formalized
---

# Prime values of $p_n + q - 1$ for smaller primes $q$

> Let $p_n$ be the $n$th prime, with $p_1 = 2$. The sequence counts the primes of the form
> $p_n + q - 1$ as $q$ ranges over the primes strictly below $p_n$.
>
> *References:*
> - [A224748](https://oeis.org/A224748)
> - [A000040](https://oeis.org/A000040)

*Quoted from [FormalConjectures/OEIS/224748.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/224748.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 7 test statements and 1 API statement, counted here but not shown.

## `OeisA224748.kamenetsky_conjecture`

Open: stated without proof.

> "Conjecture: a(n)>0 for all n>2." — Dmitry Kamenetsky

```lean
theorem kamenetsky_conjecture (n : ℕ) (hn : 2 < n) : 0 < a n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/224748.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/224748.lean#L93).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/224748.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/224748.lean)
- [A224748](https://oeis.org/A224748)
