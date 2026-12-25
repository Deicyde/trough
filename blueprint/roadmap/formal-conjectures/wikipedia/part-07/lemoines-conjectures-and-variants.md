---
declaration: theorem
origin: cited
lean: Lemoine.lemoine_conjecture, Lemoine.lemoine_conjecture_extension, Lemoine.sun_prime_add_pronic_conjecture
statement: formalized
---

# Lemoine's conjectures and variants

> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/%C3%89mile_Lemoine#Lemoine's_conjecture_and_extensions)
> - [Ki85] Kiltinen, J. and Young P. (1985). Goldbach, Lemoine, and a Know/Don't Know Problem.
> - [Su08] Z.-W. Sun, *On sums of primes and triangular numbers*, J. Comb. Number Theory **1**
>   (2009), 65–76 (arXiv:0803.3737).

*Quoted from [FormalConjectures/Wikipedia/Lemoine.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/Lemoine.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open. It also has 2 test statements and 5 API statements, counted here but not shown.

## `Lemoine.lemoine_conjecture`

Open: stated without proof.

> For all odd integers $n ≥ 7$ there are prime numbers $p,q$ such that $n = p+2q$.

```lean
theorem lemoine_conjecture (n : ℕ) (hn : 6 < n) (odd : Odd n) :
    ∃ (p q : ℕ), p.Prime ∧ q.Prime ∧ p + 2 * q = n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/Lemoine.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/Lemoine.lean#L45).

## `Lemoine.lemoine_conjecture_extension`

Open: stated without proof.

> For all odd integers $n ≥ 9$ there are odd prime numbers $p,q,r,s$ and natural numbers $a,b$
> such that $p+2q = n$, $2+pq = 2^a+r$, $2p+q = 2^b+s$

```lean
theorem lemoine_conjecture_extension (n : ℕ) (hn : 8 < n) (odd : Odd n) :
    ∃ (p q r s a b : ℕ), OddPrime p ∧ OddPrime q ∧ OddPrime r ∧ OddPrime s ∧
    p + 2 * q = n ∧ 2 + p * q = 2 ^ a + r ∧ 2 * p + q = 2 ^ b + s
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/Lemoine.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/Lemoine.lean#L54).

## `Lemoine.sun_prime_add_pronic_conjecture`

Open: stated without proof.

> **Zhi-Wei Sun's prime-plus-pronic conjecture (2008):** Every odd integer $n > 3$ can be written
> as $p + m(m + 1)$ for some prime $p$ and some positive integer $m$ (equivalently, $p + 2 T_m$ where
> $T_m = m(m + 1)/2 > 0$ is a positive triangular number).

```lean
theorem sun_prime_add_pronic_conjecture (n : ℕ) (hn : 3 < n) (odd : Odd n) :
    ∃ p m : ℕ, p.Prime ∧ 0 < m ∧ p + m * (m + 1) = n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/Lemoine.lean, line 157](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/Lemoine.lean#L157).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/Lemoine.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/Lemoine.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/%C3%89mile_Lemoine#Lemoine's_conjecture_and_extensions)
