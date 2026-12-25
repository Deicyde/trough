---
declaration: theorem
origin: cited
lean: MillerRabinWitness.maxLeastWitness_order, MillerRabinWitness.maxLeastWitness_order.variants.lower, MillerRabinWitness.maxLeastWitness_order.variants.upper
statement: formalized
---

# The size of the least Miller--Rabin witness

> For an odd composite number $n$, write $n - 1 = 2^s d$ with $d$ odd. A positive integer $a$ is a
> *witness* for $n$ if $n \nmid a$ and neither $a^d \equiv 1 \pmod n$ nor
> $a^{2^i d} \equiv -1 \pmod n$ for some $0 \le i < s$. That is, $n$ is not a strong pseudoprime to
> the base $a$. Let $w(n)$ be the least witness for $n$.
>
> The Miller--Rabin test with the bases $2, 3, \ldots, B$ is a deterministic primality test for
> all $n$ below some bound exactly when $w(m) \le B$ for all odd composite $m$ below it. No finite
> set of bases works for all $n$.
>
> Alford, Granville and Pomerance show that $w(n)$ is unbounded. They argue heuristically that the
> maximal order of $w(n)$ is $c \log n \log\log n$ for some constant $c$. Equivalently, let $W(N)$ be
> the largest $w(m)$ over odd composite $m \le N$. Then $W(N) = \Theta(\log N \log \log N)$.
> This file formalizes that order-of-growth prediction. The final conjecture in Section 3 of
> [AGP94](https://math.dartmouth.edu/~carlp/PDF/reliable.pdf#page=12) gives a more precise upper
> bound with leading constant $1 / \log 4$.
> Under the Generalized Riemann Hypothesis one has $w(n) \ll (\log n)^2$ ([AGP94], equation (3));
> the statement below is much stronger.
>
> *References:*
> - [AGP94] W. R. Alford, A. Granville and C. Pomerance, *On the difficulty of finding reliable
>   witnesses*, Algorithmic Number Theory (ANTS-I), LNCS 877, Springer (1994), 1--16,
>   [PDF](http://www.math.dartmouth.edu/~carlp/PDF/reliable.pdf). The conjectured order of
>   magnitude is stated in the introduction and argued in Section 3.
> - [Wikipedia: Miller--Rabin primality test](https://en.wikipedia.org/wiki/Miller%E2%80%93Rabin_primality_test),
>   section "Testing against small sets of bases".

*Quoted from [FormalConjectures/Wikipedia/MillerRabinWitness.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/MillerRabinWitness.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open. It also has 3 test statements, counted here but not shown.

## `MillerRabinWitness.maxLeastWitness_order`

Open: stated without proof.

> **Maximal order of the least Miller--Rabin witness.**
> There are constants $0 < c_1 \le c_2$ such that for all large $N$, the largest least witness
> $W(N)$ over odd composite numbers $m \le N$ satisfies
> $c_1 \log N \log \log N \le W(N) \le c_2 \log N \log \log N$.

```lean
theorem maxLeastWitness_order :
    ∃ c₁ c₂ : ℝ, 0 < c₁ ∧ c₁ ≤ c₂ ∧ ∀ᶠ N : ℕ in atTop,
      c₁ * Real.log N * Real.log (Real.log N) ≤ (maxLeastWitness N : ℝ) ∧
      (maxLeastWitness N : ℝ) ≤ c₂ * Real.log N * Real.log (Real.log N)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/MillerRabinWitness.lean, line 98](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/MillerRabinWitness.lean#L98).

## `MillerRabinWitness.maxLeastWitness_order.variants.lower`

Open: stated without proof.

> Lower bound half of `maxLeastWitness_order`.

```lean
theorem maxLeastWitness_order.variants.lower :
    ∃ c : ℝ, 0 < c ∧ ∀ᶠ N : ℕ in atTop,
      c * Real.log N * Real.log (Real.log N) ≤ (maxLeastWitness N : ℝ)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/MillerRabinWitness.lean, line 106](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/MillerRabinWitness.lean#L106).

## `MillerRabinWitness.maxLeastWitness_order.variants.upper`

Open: stated without proof.

> Upper bound half of `maxLeastWitness_order`.

```lean
theorem maxLeastWitness_order.variants.upper :
    ∃ c : ℝ, 0 < c ∧ ∀ᶠ N : ℕ in atTop,
      (maxLeastWitness N : ℝ) ≤ c * Real.log N * Real.log (Real.log N)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/MillerRabinWitness.lean, line 113](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/MillerRabinWitness.lean#L113).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/MillerRabinWitness.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/MillerRabinWitness.lean)
- [PDF](http://www.math.dartmouth.edu/~carlp/PDF/reliable.pdf)
