---
declaration: theorem
origin: cited
lean: Arxiv.«2603.29973».series_one, Arxiv.«2603.29973».series_two, Arxiv.«2603.29973».series_three, Arxiv.«2603.29973».integrality_one, Arxiv.«2603.29973».integrality_two
statement: formalized
---

# Series for $1 / \pi$ with generalized central trinomial coefficients

> The generalized central trinomial coefficient $T_n(b, c)$ is the coefficient of $x^n$ in
> $(x^2 + b \cdot x + c)^n$. Sun conjectures three series for $1 / \pi$ of a new type that involve
> $\binom{2k}{k} \cdot T_k(b, c) \cdot T_{2k}(b', c')$, together with integrality statements for the
> partial sums of the first two.
>
> *Reference:* [arxiv/2603.29973](https://arxiv.org/abs/2603.29973)
> **Various conjectural series identities**
> by *Zhi-Wei Sun*

*Quoted from [FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 5 open.

## `Arxiv.«2603.29973».series_one`

Open: stated without proof.

> The first series of Conjecture 2.1.

```lean
theorem series_one : HasSum
    (fun k : ℕ => (24 * k + 5 : ℝ) / ((76 : ℝ) ^ 2) ^ k *
      (((Nat.centralBinom k : ℤ) * T k 1 (-12) * T (2 * k) 8 (-3) : ℤ) : ℝ))
    (√(38 * (120 + 73 * √3)) / (6 * π))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [33 Special functions](../../by-subject/part-02/33-special-functions/README.md). Declared in [FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean#L48).

## `Arxiv.«2603.29973».series_two`

Open: stated without proof.

> The second series of Conjecture 2.1.

```lean
theorem series_two : HasSum
    (fun k : ℕ => (585 * k + 136 : ℝ) / (-(85 : ℝ) ^ 2) ^ k *
      (((Nat.centralBinom k : ℤ) * T k 8 (-9) * T (2 * k) 7 (-9) : ℤ) : ℝ))
    (85 * √255 / (6 * π))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [33 Special functions](../../by-subject/part-02/33-special-functions/README.md). Declared in [FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean#L56).

## `Arxiv.«2603.29973».series_three`

Open: stated without proof.

> The third series of Conjecture 2.1.

```lean
theorem series_three : HasSum
    (fun k : ℕ => (16 * k + 3 : ℝ) / (-(202 : ℝ) ^ 2) ^ k *
      (((Nat.centralBinom k : ℤ) * T k 19 (-20) * T (2 * k) 9 (-5) : ℤ) : ℝ))
    (43 * √101 / (75 * π))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [33 Special functions](../../by-subject/part-02/33-special-functions/README.md). Declared in [FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean#L64).

## `Arxiv.«2603.29973».integrality_one`

Open: stated without proof.

> Part of Conjecture 2.2 (i): for $n > 1$ the partial sum of the first series, divided by
> $n \cdot \binom{2n}{n}$, is a positive integer. The first $n$ terms are scaled by $76^{2 (n - 1)}$
> before the binomial normalization.

```lean
theorem integrality_one (n : ℕ) (hn : 1 < n) : ∃ z : ℤ, 0 < z ∧
    ∑ k ∈ Finset.range n, (24 * k + 5 : ℤ) * 76 ^ (2 * (n - 1 - k)) *
      ((Nat.centralBinom k : ℤ) * T k 1 (-12) * T (2 * k) 8 (-3)) =
    (n * Nat.centralBinom n : ℤ) * z
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean#L74).

## `Arxiv.«2603.29973».integrality_two`

Open: stated without proof.

> Part of Conjecture 2.3 (i): for $n > 0$ the alternating partial sum of the second series,
> divided by $2 \cdot n \cdot \binom{2n}{n}$, is a positive integer. The first $n$ terms are scaled by
> $85^{2 (n - 1)}$ before the binomial normalization.

```lean
theorem integrality_two (n : ℕ) (hn : 0 < n) : ∃ z : ℤ, 0 < z ∧
    ∑ k ∈ Finset.range n, (-1 : ℤ) ^ k * (585 * k + 136) * 85 ^ (2 * (n - 1 - k)) *
      ((Nat.centralBinom k : ℤ) * T k 8 (-9) * T (2 * k) 7 (-9)) =
    (2 * n * Nat.centralBinom n : ℤ) * z
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean#L84).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.29973/TrinomialSeries.lean)
- [arxiv/2603.29973](https://arxiv.org/abs/2603.29973)
