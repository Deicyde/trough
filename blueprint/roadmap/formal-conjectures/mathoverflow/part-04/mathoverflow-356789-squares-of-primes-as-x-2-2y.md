---
declaration: theorem
origin: cited
lean: Mathoverflow356789.mathoverflow_356789
statement: formalized
---

# Mathoverflow 356789: Squares of primes as $x^2+2y^2+3\cdot 2^z$

> Zhi-Wei Sun asked whether for every prime $p$ one can write $p^2=x^2+2y^2+3\cdot 2^z$
> with nonnegative integers $x,y,z$. The analogous statement for all integers $n>1$ in place
> of $p$ fails for the composite number $5884015571$.
>
> *References:*
> - [mathoverflow/356789](https://mathoverflow.net/questions/356789).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A301471](https://oeis.org/A301471).
> - [OEIS A301472](https://oeis.org/A301472).

*Quoted from [FormalConjectures/Mathoverflow/356789.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/356789.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow356789.mathoverflow_356789`

Open: stated without proof.

> For every prime $p$, are there nonnegative integers $x,y,z$ such that
> $p^2=x^2+2y^2+3\cdot 2^z$?

```lean
theorem mathoverflow_356789 :
    ∀ p : ℕ, p.Prime → ∃ x y z : ℕ, p ^ 2 = x ^ 2 + 2 * y ^ 2 + 3 * 2 ^ z
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/356789.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/356789.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/356789.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/356789.lean)
- [mathoverflow/356789](https://mathoverflow.net/questions/356789)
