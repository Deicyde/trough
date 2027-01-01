---
declaration: theorem
origin: cited
lean: Mathoverflow491655.mathoverflow_491655, Mathoverflow491655.mathoverflow_491655.variants.weighted
statement: formalized
---

# Mathoverflow 491655: Congruences for polynomials generalizing Apéry numbers

> Zhi-Wei Sun introduced the polynomials
> $a_n(x)=\sum_{i,j=0}^n\binom ni^2\binom nj^2\binom{i+j}ix^{i+j}$ and conjectured congruences
> for sums of $a_n(2)$ over $0\le n\lt p$.
>
> *References:*
> - [mathoverflow/491655](https://mathoverflow.net/questions/491655).
> - [arXiv:2505.02767](https://arxiv.org/abs/2505.02767), Conjecture 4.7.
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).

*Quoted from [FormalConjectures/Mathoverflow/491655.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/491655.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow491655.mathoverflow_491655`

Open: stated without proof.

> Let $p$ be an odd prime and $S=\sum_{n=0}^{p-1}a_n(2)$. Then, modulo $p^2$,
> $S\equiv4x^2-2p$ if $p\equiv1,9\pmod{20}$ and $p=x^2+5y^2$;
> $S\equiv2x^2-2p$ if $p\equiv3,7\pmod{20}$ and $2p=x^2+5y^2$; and
> $S\equiv0$ if $p\equiv11,13,17,19\pmod{20}$.

```lean
theorem mathoverflow_491655 :
    ∀ p : ℕ, p.Prime → p ≠ 2 →
      let S : ℤ := ∑ n ∈ Finset.range p, a n
      (∀ x y : ℤ, (p % 20 = 1 ∨ p % 20 = 9) → (p : ℤ) = x ^ 2 + 5 * y ^ 2 →
        Int.ModEq ((p : ℤ) ^ 2) S (4 * x ^ 2 - 2 * p)) ∧
      (∀ x y : ℤ, (p % 20 = 3 ∨ p % 20 = 7) → 2 * (p : ℤ) = x ^ 2 + 5 * y ^ 2 →
        Int.ModEq ((p : ℤ) ^ 2) S (2 * x ^ 2 - 2 * p)) ∧
      ((p % 20 = 11 ∨ p % 20 = 13 ∨ p % 20 = 17 ∨ p % 20 = 19) →
        Int.ModEq ((p : ℤ) ^ 2) S 0)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/491655.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/491655.lean#L48).

## `Mathoverflow491655.mathoverflow_491655.variants.weighted`

Open: stated without proof.

> If $p$ is an odd prime with $p\equiv1,3,7,9\pmod{20}$, then
> $\sum_{n=0}^{p-1}(8n+5)a_n(2)\equiv0\pmod p$.

```lean
theorem mathoverflow_491655.variants.weighted :
    ∀ p : ℕ, p.Prime → p ≠ 2 →
      (p % 20 = 1 ∨ p % 20 = 3 ∨ p % 20 = 7 ∨ p % 20 = 9) →
      Int.ModEq (p : ℤ) (∑ n ∈ Finset.range p, (8 * (n : ℤ) + 5) * a n) 0
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/491655.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/491655.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/491655.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/491655.lean)
- [mathoverflow/491655](https://mathoverflow.net/questions/491655)
