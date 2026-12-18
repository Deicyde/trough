---
declaration: theorem
origin: cited
lean: Arxiv.«2404.02329».least_prime_upper, Arxiv.«2404.02329».least_prime_lower, Arxiv.«2404.02329».wagstaffRatio_limsup, Arxiv.«2404.02329».wagstaffRatio_liminf
statement: formalized
---

# Wagstaff's conjecture on the least prime in an arithmetic progression, refined

> For coprime `a` and `n`, let `P(n, a)` be the least prime congruent to `a` modulo `n`, and let
> `P(n)` be the maximum of `P(n, a)` over the residues `a` coprime to `n`. Wagstaff conjectured in
> 1979 that `P(n) ∼ φ(n) log n log φ(n)` for most `n`. Fiori refines this with numerical evidence up
> to `10^8`. The conjectures below are Conjecture 9 (explicit constants `3` and `0.5`) and the
> `limsup` and `liminf` statements from Conjectures 5 and 8.
>
> *Reference:* [The Least Prime in Arithmetic an Progression](https://arxiv.org/abs/2404.02329)
>
> **The Least Prime in Arithmetic an Progression**
> by *Andrew Fiori*

*Quoted from [FormalConjectures/Arxiv/2404.02329/LeastPrimeInAP.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2404.02329/LeastPrimeInAP.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 4 open.

## `Arxiv.«2404.02329».least_prime_upper`

Open: stated without proof.

> **Fiori's conjecture (upper bound)**: for all `n > 3`,
> `P(n) < 3 φ(n) log n log φ(n)`.

```lean
theorem least_prime_upper (n : ℕ) (hn : 3 < n) :
    (maxLeastPrime n : ℝ) < 3 * n.totient * Real.log n * Real.log n.totient
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2404.02329/LeastPrimeInAP.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2404.02329/LeastPrimeInAP.lean#L56).

## `Arxiv.«2404.02329».least_prime_lower`

Open: stated without proof.

> **Fiori's conjecture (lower bound)**: for all `n > 570`,
> `P(n) > 0.5 φ(n) log n log φ(n)`.

```lean
theorem least_prime_lower (n : ℕ) (hn : 570 < n) :
    (1 / 2 : ℝ) * n.totient * Real.log n * Real.log n.totient < maxLeastPrime n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2404.02329/LeastPrimeInAP.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2404.02329/LeastPrimeInAP.lean#L63).

## `Arxiv.«2404.02329».wagstaffRatio_limsup`

Open: stated without proof.

> **Fiori's conjecture (limsup)**: the ratio `P(n) / (φ(n) log n log φ(n))` has `limsup`
> equal to `2`.

```lean
theorem wagstaffRatio_limsup :
    Filter.limsup wagstaffRatio Filter.atTop = 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2404.02329/LeastPrimeInAP.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2404.02329/LeastPrimeInAP.lean#L70).

## `Arxiv.«2404.02329».wagstaffRatio_liminf`

Open: stated without proof.

> **Fiori's conjecture (liminf)**: the ratio `P(n) / (φ(n) log n log φ(n))` has `liminf`
> equal to `1`.

```lean
theorem wagstaffRatio_liminf :
    Filter.liminf wagstaffRatio Filter.atTop = 1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2404.02329/LeastPrimeInAP.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2404.02329/LeastPrimeInAP.lean#L77).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2404.02329/LeastPrimeInAP.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2404.02329/LeastPrimeInAP.lean)
- [The Least Prime in Arithmetic an Progression](https://arxiv.org/abs/2404.02329)
