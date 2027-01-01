---
declaration: theorem
origin: cited
lean: PrimeQuadruplets.prime_quadruplets
statement: formalized
---

# Prime Quadruplet Conjecture

> *Reference:* [Wikipedia: Prime quadruplet](https://en.wikipedia.org/wiki/Prime_quadruplet)
>
> A *prime quadruplet* is a set of four primes of the form $(p, p + 2, p + 6, p + 8)$. It is
> conjectured that there are infinitely many prime quadruplets. The first Hardy–Littlewood conjecture
> (`HardyLittlewood.first_hardy_littlewood_conjecture`) predicts that the number of prime quadruplets
> with $p \le n$ is asymptotically $C \int_2^n dt / (\log t)^4$ for an explicit constant $C > 0$.

*Quoted from [FormalConjectures/Wikipedia/PrimeQuadruplets.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PrimeQuadruplets.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `PrimeQuadruplets.prime_quadruplets`

Open: stated without proof.

> **Prime quadruplet conjecture.** There are infinitely many primes $p$ such that
> $p$, $p + 2$, $p + 6$ and $p + 8$ are all prime.

```lean
theorem prime_quadruplets : {p : ℕ | IsPrimeQuadruplet p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/PrimeQuadruplets.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PrimeQuadruplets.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/PrimeQuadruplets.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/PrimeQuadruplets.lean)
- [Wikipedia: Prime quadruplet](https://en.wikipedia.org/wiki/Prime_quadruplet)
