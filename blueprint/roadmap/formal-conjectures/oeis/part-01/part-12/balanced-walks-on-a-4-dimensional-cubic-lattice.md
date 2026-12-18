---
declaration: theorem
origin: cited
lean: OeisA212334.conjecture_1, OeisA212334.conjecture_2
statement: formalized
---

# Balanced walks on a 4-dimensional cubic lattice with neighbor steps

> The sequence $a(n)$ counts the words over a $4$-ary alphabet (either empty or starting with the
> first letter) in which each letter occurs $n$ times and adjacent letters are equal or adjacent in
> the alphabet. Equivalently,
>
> $$a(n) = \sum_{k=0}^{n-1} \binom{n}{k} \binom{n-1}{k} \binom{n+k-1}{k}^2$$
>
> for $n \ge 1$ and $a(0) = 1$.
>
> *References:*
> - [A212334](https://oeis.org/A212334)

*Quoted from [FormalConjectures/OEIS/212334.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/212334.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved. It also has 5 test statements, counted here but not shown.

## `OeisA212334.conjecture_1`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000050](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000050).

> "It appears that for primes $p \ge 5$, $a(p) \equiv 1 \pmod{p^5}$."
> - _Peter Bala_, Dec 12 2021
>
> Proved by Tanner Clary, with AI assistance, by separating the $k = 0$ term and applying the
> square-difference identity
> $(k!)^4 \binom{n}{k}\binom{n-1}{k}\binom{n+k-1}{k}^2 = n^3 (n - k) \prod_{j=1}^{k-1} (n^2 - j^2)^2$
> for $1 \le k < n$, together with harmonic-sum cancellations in $\mathbb{Z}/p^5\mathbb{Z}$.

```lean
theorem conjecture_1 (p : ℕ) (hp : p.Prime) (hp5 : 5 ≤ p) :
    a p % (p ^ 5) = 1
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/212334.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/212334.lean#L72).

## `OeisA212334.conjecture_2`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000050](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000050).

> "Conjecture: for $r \ge 2$, and all primes $p \ge 5$,
> $a(p^r) \equiv a(p^{r-1}) \pmod{p^{3r+3}}$."
> - _Peter Bala_, Oct 13 2022
>
> Proved by Tanner Clary, with AI assistance, by cancelling powers of $p$ over $\mathbb{Z}$ for
> indices $p \nmid k$ and telescoping $p$-divisible indices across $p$-adic valuation slices.

```lean
theorem conjecture_2 (p r : ℕ) (hp : p.Prime) (hp5 : 5 ≤ p) (hr2 : 2 ≤ r) :
    a (p ^ r) % (p ^ (3 * r + 3)) = a (p ^ (r - 1)) % (p ^ (3 * r + 3))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/212334.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/212334.lean#L86).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/212334.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/212334.lean)
- [A212334](https://oeis.org/A212334)
