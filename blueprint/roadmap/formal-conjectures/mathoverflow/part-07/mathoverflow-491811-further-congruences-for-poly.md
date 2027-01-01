---
declaration: theorem
origin: cited
lean: Mathoverflow491811.mathoverflow_491811, Mathoverflow491811.mathoverflow_491811.variants.weighted_neg_one, Mathoverflow491811.mathoverflow_491811.variants.two, Mathoverflow491811.mathoverflow_491811.variants.neg_four
statement: formalized
---

# Mathoverflow 491811: Further congruences for polynomials generalizing Apéry numbers

> Zhi-Wei Sun introduced the polynomials
> $a_n(x)=\sum_{i,j=0}^n\binom ni^2\binom nj^2\binom{i+j}ix^{i+j}$ and conjectured congruences
> for sums involving $a_n(-1)$, $a_n(2)$ and $a_n(-4)$.
>
> *References:*
> - [mathoverflow/491811](https://mathoverflow.net/questions/491811).
> - [arXiv:2505.02767](https://arxiv.org/abs/2505.02767), Conjecture 4.2.
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).

*Quoted from [FormalConjectures/Mathoverflow/491811.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/491811.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 4 open.

## `Mathoverflow491811.mathoverflow_491811`

Open: stated without proof.

> Conjecture 1. Let $p>3$ be a prime and $S=\sum_{k=0}^{p-1}a_k(-1)/(-3)^k$.
> Modulo $p^2$, $S\equiv4x^2-2p$ if $p=x^2+y^2$ with $3\nmid x$ and $3\mid y$;
> $S\equiv4xy$ if $p=x^2+y^2$ with $x\equiv y\not\equiv0\pmod3$; and
> $S\equiv0$ if $p\equiv3\pmod4$.

```lean
theorem mathoverflow_491811 :
    ∀ p : ℕ, p.Prime → 3 < p →
      (∀ x y : ℤ, (p : ℤ) = x ^ 2 + y ^ 2 → ¬ (3 : ℤ) ∣ x → (3 : ℤ) ∣ y →
        Cong p 2 (S (-1) (-3) p) (4 * x ^ 2 - 2 * p)) ∧
      (∀ x y : ℤ, (p : ℤ) = x ^ 2 + y ^ 2 → Int.ModEq 3 x y → ¬ (3 : ℤ) ∣ y →
        Cong p 2 (S (-1) (-3) p) (4 * x * y)) ∧
      (p % 4 = 3 → Cong p 2 (S (-1) (-3) p) 0)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/491811.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/491811.lean#L61).

## `Mathoverflow491811.mathoverflow_491811.variants.weighted_neg_one`

Open: stated without proof.

> For every prime $p>3$,
> $\sum_{k=0}^{p-1}(28k+17)a_k(-1)/(-3)^k\equiv p\left(11+6\left(\frac p3\right)\right)\pmod{p^2}$.
> Moreover, if $p\equiv1\pmod3$, then for every positive integer $n$,
> $\frac1{(pn)^2}\left(W(pn)-pW(n)\right)\in\mathbb Z_p$, where
> $W(m)=\sum_{k=0}^{m-1}(28k+17)a_k(-1)/(-3)^k$.

```lean
theorem mathoverflow_491811.variants.weighted_neg_one :
    ∀ p : ℕ, p.Prime → 3 < p →
      Cong p 2 (W 28 17 (-1) (-3) p) (p * (11 + 6 * jacobiSym p 3)) ∧
      (p % 3 = 1 → ∀ n : ℕ, 0 < n →
        padicNorm p ((W 28 17 (-1) (-3) (p * n) - p * W 28 17 (-1) (-3) n) /
          ((p : ℚ) * n) ^ 2) ≤ 1)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/491811.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/491811.lean#L76).

## `Mathoverflow491811.mathoverflow_491811.variants.two`

Open: stated without proof.

> Conjecture 2. Let $p>3$ be a prime and $S=\sum_{k=0}^{p-1}a_k(2)/9^k$.
> Modulo $p^2$, the value of $S$ is determined by the Legendre symbols
> $\left(\frac{-1}p\right)$, $\left(\frac p3\right)$ and $\left(\frac p7\right)$ and by
> representations of $p$ or $2p$ by $x^2+21y^2$ or $3x^2+7y^2$.
> Moreover, for every positive integer $n$,
> $\frac1{(pn)^2}\left(W(pn)-pW(n)\right)\in\mathbb Z_p$, where
> $W(m)=\sum_{k=0}^{m-1}(7k+3)a_k(2)/9^k$.

```lean
theorem mathoverflow_491811.variants.two :
    ∀ p : ℕ, p.Prime → 3 < p →
      (∀ x y : ℤ, jacobiSym (-1) p = 1 → jacobiSym p 3 = 1 → jacobiSym p 7 = 1 →
        (p : ℤ) = x ^ 2 + 21 * y ^ 2 →
        Cong p 2 (S 2 9 p) (4 * x ^ 2 - 2 * p)) ∧
      (∀ x y : ℤ, jacobiSym p 7 = 1 → jacobiSym (-1) p = -1 → jacobiSym p 3 = -1 →
        2 * (p : ℤ) = x ^ 2 + 21 * y ^ 2 →
        Cong p 2 (S 2 9 p) (2 * x ^ 2 - 2 * p)) ∧
      (∀ x y : ℤ, jacobiSym p 3 = 1 → jacobiSym (-1) p = -1 → jacobiSym p 7 = -1 →
        (p : ℤ) = 3 * x ^ 2 + 7 * y ^ 2 →
        Cong p 2 (S 2 9 p) (12 * x ^ 2 - 2 * p)) ∧
      (∀ x y : ℤ, jacobiSym (-1) p = 1 → jacobiSym p 3 = -1 → jacobiSym p 7 = -1 →
        2 * (p : ℤ) = 3 * x ^ 2 + 7 * y ^ 2 →
        Cong p 2 (S 2 9 p) (6 * x ^ 2 - 2 * p)) ∧
      (jacobiSym (-21) p = -1 → Cong p 2 (S 2 9 p) 0) ∧
      (∀ n : ℕ, 0 < n →
        padicNorm p ((W 7 3 2 9 (p * n) - p * W 7 3 2 9 n) / ((p : ℚ) * n) ^ 2) ≤ 1)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/491811.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/491811.lean#L92).

## `Mathoverflow491811.mathoverflow_491811.variants.neg_four`

Open: stated without proof.

> Conjecture 3. Let $p>3$ be a prime and $S=\sum_{k=0}^{p-1}a_k(-4)/9^k$.
> Modulo $p^2$, the value of $S$ is determined by the Legendre symbols
> $\left(\frac{-1}p\right)$, $\left(\frac p3\right)$ and $\left(\frac p{11}\right)$ and by
> representations of $p$ or $2p$ by $x^2+33y^2$ or $3x^2+11y^2$.
> Moreover, if $p\ne11$, then for every positive integer $n$,
> $\frac1{(pn)^2}\left(W(pn)-p\left(\frac{33}p\right)W(n)\right)\in\mathbb Z_p$, where
> $W(m)=\sum_{k=0}^{m-1}(8k+5)a_k(-4)/9^k$.

```lean
theorem mathoverflow_491811.variants.neg_four :
    ∀ p : ℕ, p.Prime → 3 < p →
      (∀ x y : ℤ, jacobiSym (-1) p = 1 → jacobiSym p 3 = 1 → jacobiSym p 11 = 1 →
        (p : ℤ) = x ^ 2 + 33 * y ^ 2 →
        Cong p 2 (S (-4) 9 p) (4 * x ^ 2 - 2 * p)) ∧
      (∀ x y : ℤ, jacobiSym (-1) p = 1 → jacobiSym p 3 = -1 → jacobiSym p 11 = -1 →
        2 * (p : ℤ) = x ^ 2 + 33 * y ^ 2 →
        Cong p 2 (S (-4) 9 p) (2 * x ^ 2 - 2 * p)) ∧
      (∀ x y : ℤ, jacobiSym p 11 = 1 → jacobiSym (-1) p = -1 → jacobiSym p 3 = -1 →
        (p : ℤ) = 3 * x ^ 2 + 11 * y ^ 2 →
        Cong p 2 (S (-4) 9 p) (12 * x ^ 2 - 2 * p)) ∧
      (∀ x y : ℤ, jacobiSym p 3 = 1 → jacobiSym (-1) p = -1 → jacobiSym p 11 = -1 →
        2 * (p : ℤ) = 3 * x ^ 2 + 11 * y ^ 2 →
        Cong p 2 (S (-4) 9 p) (6 * x ^ 2 - 2 * p)) ∧
      (jacobiSym (-33) p = -1 → Cong p 2 (S (-4) 9 p) 0) ∧
      (p ≠ 11 → ∀ n : ℕ, 0 < n →
        padicNorm p ((W 8 5 (-4) 9 (p * n) - p * jacobiSym 33 p * W 8 5 (-4) 9 n) /
          ((p : ℚ) * n) ^ 2) ≤ 1)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/491811.lean, line 119](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/491811.lean#L119).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/491811.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/491811.lean)
- [mathoverflow/491811](https://mathoverflow.net/questions/491811)
