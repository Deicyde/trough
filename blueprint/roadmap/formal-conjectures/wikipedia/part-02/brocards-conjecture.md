---
declaration: theorem
origin: cited
lean: Brocard.brocard_conjecture, Brocard.brocard_conjecture.large_n
statement: formalized
---

# Brocard's Conjecture

> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Brocard%27s_conjecture)
> - [Luan Alberto Ferreira, *Real exponential sums over primes and prime gaps*](https://arxiv.org/abs/2307.08725)

*Quoted from [FormalConjectures/Wikipedia/BrocardConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Wikipedia/BrocardConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Brocard.brocard_conjecture`

Open: stated without proof.

> **Brocard's Conjecture**
> For every `n ≥ 2`, between the squares of the `n`-th and `(n+1)`-th primes,
> there are at least four prime numbers.

```lean
theorem brocard_conjecture (n : ℕ) (hn : 1 ≤ n) :
    letI prev := n.nth Nat.Prime;
    letI next := (n+1).nth Nat.Prime;
    4 ≤ ((Ioo (prev^2) (next^2)).filter Nat.Prime).card
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/BrocardConjecture.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Wikipedia/BrocardConjecture.lean#L40).

## `Brocard.brocard_conjecture.large_n`

Open: stated without proof.

> Brocard's conjecture holds for all sufficiently large $n$: between the squares of the $n$-th and
> $(n + 1)$-th primes, there are at least four prime numbers.
>
> Ferreira claimed this in arXiv:2307.08725v4, but Proposition 2.18 fails at $\lambda = 1/2$, so
> the asymptotic statement remains open.

```lean
theorem brocard_conjecture.large_n : ∀ᶠ n in atTop,
    letI prev := n.nth Nat.Prime;
    letI next := (n+1).nth Nat.Prime;
    4 ≤ ((Ioo (prev^2) (next^2)).filter Nat.Prime).card
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/BrocardConjecture.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Wikipedia/BrocardConjecture.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/BrocardConjecture.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Wikipedia/BrocardConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Brocard%27s_conjecture)
