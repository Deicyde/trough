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

*Quoted from [FormalConjectures/Wikipedia/GoldbachConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/GoldbachConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 2 open and 1 solved. It also has 3 test statements, counted here but not shown.

## `GoldbachConjecture.goldbach`

Open: stated without proof.

> Every even integer greater than $2$ can be written as the sum of two primes.

```lean
theorem goldbach :
    ∀ n : ℕ, 2 < n → Even n → ∃ p q, Prime p ∧ Prime q ∧ n = p + q
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/GoldbachConjecture.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/GoldbachConjecture.lean#L40).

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

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/GoldbachConjecture.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/GoldbachConjecture.lean#L56).

## `TernaryGoldbachConjecture.ternaryGoldbach`

Solved: stated here without proof.

> Can every odd integer greater than 5 be written as the sum of three primes?
> (A prime may be used more than once.)
>
> NB. While Harald Helfgott's solution is not published in a peer-reviewed journal yet,
> his results seem generally accepted. See his [paper](https://arxiv.org/abs/1312.7748).

```lean
theorem ternaryGoldbach (n : ℕ) (hn : 5 < n) (hn_odd : Odd n) :
    ∃ p q r, Nat.Prime p ∧ Nat.Prime q ∧ Nat.Prime r ∧ n = p + q + r
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/GoldbachConjecture.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/GoldbachConjecture.lean#L77).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/GoldbachConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/GoldbachConjecture.lean)
- [Landau Problems Wikipedia Page](https://en.wikipedia.org/wiki/Landau%27s_problems#Twin_prime_conjecture)
