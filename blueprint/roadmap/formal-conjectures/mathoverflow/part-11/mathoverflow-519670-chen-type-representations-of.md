---
declaration: theorem
origin: cited
lean: Mathoverflow519670.mathoverflow_519670, Mathoverflow519670.mathoverflow_519670.variants.weak
statement: formalized
---

# Mathoverflow 519670: Chen-type representations of primorials with large semiprime factors

> Let $p_n$ be the $n$-th prime, with $p_1=2$, and let $P_n=p_n\#$ be the product of the primes
> up to $p_n$. The source considers a primorial analogue of Chen's theorem.
> The weak form asserts that for every $n\ge 4$ there are primes $p,q,r$ with $q,r>p_n$ and
> $P_n=p+qr$. The strong form asserts that for every $n\ge 4$ there are primes $q,r>p_n$ with
> $1\lt P_n-qr\lt p_{n+1}^2$. The strong form implies the weak form.
>
> *References:*
> - [mathoverflow/519670](https://mathoverflow.net/questions/519670).
> - Asked by [*Luan Neves*](https://mathoverflow.net/users/606129/luan-neves).

*Quoted from [FormalConjectures/Mathoverflow/519670.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519670.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow519670.mathoverflow_519670`

Open: stated without proof.

> For every $n\ge 4$, there exist primes $q,r>p_n$ such that
> $1\lt P_n-qr\lt p_{n+1}^2$.

```lean
theorem mathoverflow_519670 :
    ∀ n : ℕ, 4 ≤ n → ∃ q r : ℕ, q.Prime ∧ r.Prime ∧ p n < q ∧ p n < r ∧
      q * r + 1 < primorial (p n) ∧ primorial (p n) - q * r < p (n + 1) ^ 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519670.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519670.lean#L44).

## `Mathoverflow519670.mathoverflow_519670.variants.weak`

Open: stated without proof.

> For every $n\ge 4$, there exist primes $t,q,r$ with $q,r>p_n$ such that
> $P_n=t+qr$.

```lean
theorem mathoverflow_519670.variants.weak :
    ∀ n : ℕ, 4 ≤ n → ∃ t q r : ℕ, t.Prime ∧ q.Prime ∧ r.Prime ∧
      p n < q ∧ p n < r ∧
      primorial (p n) = t + q * r
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/519670.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519670.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519670.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519670.lean)
- [mathoverflow/519670](https://mathoverflow.net/questions/519670)
