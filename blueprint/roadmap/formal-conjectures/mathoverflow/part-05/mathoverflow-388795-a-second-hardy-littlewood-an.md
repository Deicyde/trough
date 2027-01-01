---
declaration: theorem
origin: cited
lean: Mathoverflow388795.mathoverflow_388795
statement: formalized
---

# Mathoverflow 388795: A second Hardy-Littlewood analogue for primes of the form $(n^2-n+4)/2$

> Let $f(n) = (n^2-n+4)/2$ for positive integers $n$. For positive integers $a < b$, let
> $C(a,b)$ be the number of primes of the form $f(n)$ lying between $f(a)$ and $f(b)$, inclusive.
> This file asks whether $C(a,b) < C(1,b-a+1)+1$ for all such $a$ and $b$.
>
> *References:*
> - [mathoverflow/388795](https://mathoverflow.net/questions/388795).
> - [OEIS A055472](https://oeis.org/A055472).
> - Asked by [*mick*](https://mathoverflow.net/users/80790/mick).

*Quoted from [FormalConjectures/Mathoverflow/388795.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/388795.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow388795.mathoverflow_388795`

Open: stated without proof.

> Is $C(a,b) < C(1,b-a+1)+1$ for all positive integers $a < b$?

```lean
theorem mathoverflow_388795 :
    ∀ a b : ℕ, 0 < a → a < b → C a b < C 1 (b - a + 1) + 1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/388795.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/388795.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/388795.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/388795.lean)
- [mathoverflow/388795](https://mathoverflow.net/questions/388795)
