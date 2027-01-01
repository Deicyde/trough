---
declaration: theorem
origin: cited
lean: GoldbachConjecture.goldbach, GoldbachConjecture.extended_goldbach, TernaryGoldbachConjecture.ternaryGoldbach
statement: formalized
---

# Goldbach's conjecture

> *References:*
> - [Landau Problems Wikipedia Page](https://en.wikipedia.org/wiki/Landau%27s_problems#Twin_prime_conjecture)
> - [Goldbach's Conjecture Wikipedia Page](https://en.wikipedia.org/wiki/Goldbach%27s_conjecture)
> - [HaLi23] Hardy, G. H. and Littlewood, J. E. (1923). *Some problems of 'Partitio numerorum'; III:
>   On the expression of a number as a sum of primes*. Acta Mathematica, 44, 1–70.

*Quoted from [FormalConjectures/Wikipedia/GoldbachConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GoldbachConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 2 open and 1 solved. It also has 3 test statements, counted here but not shown.

## `GoldbachConjecture.goldbach`

Open: stated without proof.

> Every even integer greater than $2$ can be written as the sum of two primes.

```lean
theorem goldbach :
    ∀ n : ℕ, 2 < n → Even n → ∃ p q, Prime p ∧ Prime q ∧ n = p + q
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/GoldbachConjecture.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GoldbachConjecture.lean#L40).

## `GoldbachConjecture.extended_goldbach`

Open: stated without proof.

> **Extended Goldbach conjecture** (Hardy–Littlewood Conjecture A [HaLi23]): as $m \to \infty$,
> the number $N_2(2m)$ of ordered representations of $2m$ as a sum of two primes $p + q = 2m$
> satisfies
>
> $$
>   N_2(2m) \sim 2 C_2 \left(\prod_{\substack{p \mid 2m \\ p \ge 3}} \frac{p - 1}{p - 2}\right)
>     \frac{2m}{(\log (2m))^2},
> $$
>
> where $p$ ranges over odd prime divisors of $2m$ and
> $C_2 = \prod_{p \ge 3} \left(1 - \frac{1}{(p - 1)^2}\right)$ is the twin prime constant.

```lean
theorem extended_goldbach :
    let C₂ : ℝ := ∏' p : { p : ℕ // p.Prime ∧ 3 ≤ p }, (1 - 1 / ((p : ℝ) - 1) ^ 2)
    (fun m : ℕ =>
      (((Finset.Icc 2 (2 * m - 2)).filter fun p => p.Prime ∧ (2 * m - p).Prime).card : ℝ))
      ~[atTop] fun m : ℕ =>
        2 * C₂ * (∏ p ∈ (2 * m).primeFactors.filter (3 ≤ ·), ((p : ℝ) - 1) / ((p : ℝ) - 2)) *
          (2 * (m : ℝ)) / Real.log (2 * (m : ℝ)) ^ 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/GoldbachConjecture.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GoldbachConjecture.lean#L56).

## `TernaryGoldbachConjecture.ternaryGoldbach`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000074&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000074&version=1).

> Every odd integer greater than $5$ can be written as the sum of three primes,
> with repetitions allowed.
>
> [Harald Helfgott](https://arxiv.org/abs/1312.7748) proved the theorem.
> Elliot Glazer formalized it in Lean using a different argument.

```lean
theorem ternaryGoldbach (n : ℕ) (hn : 5 < n) (hn_odd : Odd n) :
    ∃ p q r, Nat.Prime p ∧ Nat.Prime q ∧ Nat.Prime r ∧ n = p + q + r
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/GoldbachConjecture.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GoldbachConjecture.lean#L78).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/GoldbachConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GoldbachConjecture.lean)
- [Landau Problems Wikipedia Page](https://en.wikipedia.org/wiki/Landau%27s_problems#Twin_prime_conjecture)
