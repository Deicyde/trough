---
declaration: theorem
origin: cited
lean: Mathoverflow320470.mathoverflow_320470, Mathoverflow320470.mathoverflow_320470.variants.part_ii, Mathoverflow320470.mathoverflow_320470.variants.part_iii, Mathoverflow320470.mathoverflow_320470.variants.part_iv, Mathoverflow320470.mathoverflow_320470.variants.part_v
statement: formalized
---

# Mathoverflow 320470: Square values of normalized determinants of Legendre symbols

> For an odd prime $p$ and integers $c,d$, let
> $[c,d]_p=\det\left[\left(\frac{i^2+cij+dj^2}{p}\right)\right]_{0\le i,j\le p-1}$.
> Zhi-Wei Sun conjectured that certain normalizations of these determinants are squares.
> This file formalizes his Conjecture 2. His Conjecture 1, and its extension to Jacobi symbols,
> was proved by She and Sun and is not included.
>
> *References:*
> - [mathoverflow/320470](https://mathoverflow.net/questions/320470).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [She and Sun, Determinants involving binary forms](https://arxiv.org/abs/2407.04642).

*Quoted from [FormalConjectures/Mathoverflow/320470.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/320470.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 5 open.

## `Mathoverflow320470.mathoverflow_320470`

Open: stated without proof.

> Conjecture 2(i): if $p\equiv 5\pmod 8$ is prime and $p=x^2+y^2$ with $4\mid x-1$, then
> $[3,2]_p/((p-1)^2x)$ is a square.

```lean
theorem mathoverflow_320470 :
    ∀ p : ℕ, p.Prime → p % 8 = 5 → ∀ x y : ℤ,
      (p : ℤ) = x ^ 2 + y ^ 2 → 4 ∣ x - 1 →
      ∃ a : ℕ, D 3 2 p = ((p : ℤ) - 1) ^ 2 * x * (a : ℤ) ^ 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/320470.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/320470.lean#L50).

## `Mathoverflow320470.mathoverflow_320470.variants.part_ii`

Open: stated without proof.

> Conjecture 2(ii): if $p\equiv 3\pmod 8$ is prime and $p=x^2+2y^2$ with $4\mid x-1$, then
> there is $a\in\mathbb N$ such that
> $[4,2]_p=-[8,8]_p=(-1)^{(p-3)/8}2^{p-3}(p-1)^2a^2x$.

```lean
theorem mathoverflow_320470.variants.part_ii :
    ∀ p : ℕ, p.Prime → p % 8 = 3 → ∀ x y : ℤ,
      (p : ℤ) = x ^ 2 + 2 * y ^ 2 → 4 ∣ x - 1 →
      ∃ a : ℕ, D 4 2 p = -D 8 8 p ∧
        D 4 2 p = (-1) ^ ((p - 3) / 8) * 2 ^ (p - 3) * ((p : ℤ) - 1) ^ 2 * (a : ℤ) ^ 2 * x
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/320470.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/320470.lean#L60).

## `Mathoverflow320470.mathoverflow_320470.variants.part_iii`

Open: stated without proof.

> Conjecture 2(iii): if $p\equiv 7\pmod{12}$ is prime and $p=x^2+3y^2$ with $3\mid x-1$,
> then $[3,3]_p/(2^{(p-7)/2}(p-1)^2x)$ is a square.

```lean
theorem mathoverflow_320470.variants.part_iii :
    ∀ p : ℕ, p.Prime → p % 12 = 7 → ∀ x y : ℤ,
      (p : ℤ) = x ^ 2 + 3 * y ^ 2 → 3 ∣ x - 1 →
      ∃ a : ℕ,
        D 3 3 p = 2 ^ ((p - 7) / 2) * ((p : ℤ) - 1) ^ 2 * x * (a : ℤ) ^ 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/320470.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/320470.lean#L70).

## `Mathoverflow320470.mathoverflow_320470.variants.part_iv`

Open: stated without proof.

> Conjecture 2(iv): if $p\equiv 11,15,23\pmod{28}$ is prime and $p=x^2+7y^2$ with
> $\left(\frac{x}{7}\right)=1$, then $-[21,112]_p/((p-1)^2x)$ is a square.

```lean
theorem mathoverflow_320470.variants.part_iv :
    ∀ p : ℕ, p.Prime → (p % 28 = 11 ∨ p % 28 = 15 ∨ p % 28 = 23) → ∀ x y : ℤ,
      (p : ℤ) = x ^ 2 + 7 * y ^ 2 → jacobiSym x 7 = 1 →
      ∃ a : ℕ, -D 21 112 p = ((p : ℤ) - 1) ^ 2 * x * (a : ℤ) ^ 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/320470.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/320470.lean#L80).

## `Mathoverflow320470.mathoverflow_320470.variants.part_v`

Open: stated without proof.

> Conjecture 2(v): if $p$ is an odd prime with $p\equiv 1,2,4\pmod 7$ and $p=x^2+7y^2$ with
> $\left(\frac{x}{7}\right)=1$, then $(-1)^{(p-1)/2}[42,-7]_p/(8(p-1)x)$ is a square.

```lean
theorem mathoverflow_320470.variants.part_v :
    ∀ p : ℕ, p.Prime → p ≠ 2 → (p % 7 = 1 ∨ p % 7 = 2 ∨ p % 7 = 4) → ∀ x y : ℤ,
      (p : ℤ) = x ^ 2 + 7 * y ^ 2 → jacobiSym x 7 = 1 →
      ∃ a : ℕ, (-1) ^ ((p - 1) / 2) * D 42 (-7) p =
        8 * ((p : ℤ) - 1) * x * (a : ℤ) ^ 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/320470.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/320470.lean#L89).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/320470.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/320470.lean)
- [mathoverflow/320470](https://mathoverflow.net/questions/320470)
