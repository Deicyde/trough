---
declaration: theorem
origin: cited
lean: OeisA159829.conjecture1, OeisA159829.conjecture2
statement: formalized
---

# Smallest $m$ such that $n^3 + m^3 + 1$ is prime

> $a(n)$ is the smallest natural number $m \ge 1$ such that $n^3 + m^3 + 1$ is prime.
>
> *References:*
> - [A159829](https://oeis.org/A159829)

*Quoted from [FormalConjectures/OEIS/159829.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/159829.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 4 test statements, counted here but not shown.

## `OeisA159829.conjecture1`

Proved here.

> "Exponent $k>2$: Are there infinitely many primes of the forms $n^k+m^k$ and $n^k+m^k+1^k$?"
> - _Ulrich Krug_, 2009
>
> For the first form, the answer is no. For $k = 3$, the only possible prime is $2$.
> See [Kenta Kitamura's proof for all odd $k \ge 3$](https://github.com/KitaKen1/oeis-a159829-conjecture1-counterexample/blob/6632e626baa7f28ad14045aa7408a84178ec128d/lean/A159829Conjecture1FC.lean#L15-L61).

```lean
theorem conjecture1 :
    ¬ ∀ (k : ℕ), 3 ≤ k →
      Set.Infinite {p : ℕ | ∃ n m : ℕ, 1 ≤ n ∧ 1 ≤ m ∧ p.Prime ∧
        p = n ^ k + m ^ k}
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/159829.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/159829.lean#L96).

## `OeisA159829.conjecture2`

Open: stated without proof.

> For the second form, are there infinitely many primes $n^k+m^k+1$ with $n,m \ge 1$
> for every $k \ge 3$?
> - _Ulrich Krug_, 2009

```lean
theorem conjecture2 :
    ∀ k : ℕ, 3 ≤ k →
      Set.Infinite {p : ℕ | ∃ n m : ℕ, 1 ≤ n ∧ 1 ≤ m ∧ p.Prime ∧
        p = n ^ k + m ^ k + 1}
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/159829.lean, line 121](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/159829.lean#L121).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/159829.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/159829.lean)
- [A159829](https://oeis.org/A159829)
