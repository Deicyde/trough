---
declaration: theorem
origin: cited
lean: Arxiv.«2005.02797».vu_permanent, Arxiv.«2005.02797».vu_permanent.variants.exponential, Arxiv.«2005.02797».vu_permanent.variants.zero_probability_iff
statement: formalized
---

# The zero permanent of a random sign matrix

> * V. H. Vu, *Recent progress in combinatorial random matrix theory*,
>   [Conjecture 6.12](https://arxiv.org/pdf/2005.02797#page=11).
> * Z. Hunter, M. Kwan and L. Sauermann, *Exponential anticoncentration of the permanent*,
>   [Theorem 1.1 and §1.4](https://arxiv.org/html/2509.22577#S1).
> * I. M. Wanless, *Permanents of matrices of signed ones*,
>   [Theorem 1](https://users.monash.edu.au/~iwanless/papers/wangconjLAMA.pdf#page=6),
>   gives Teichert's characterization of the orders admitting a zero permanent.

*Quoted from [FormalConjectures/Arxiv/2005.02797/ZeroPermanent.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2005.02797/ZeroPermanent.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 1 test statement and 5 API statements, counted here but not shown.

## `Arxiv.«2005.02797».vu_permanent`

Open: stated without proof.

> Vu's Conjecture 6.12. The probability that a random sign matrix has zero permanent
> eventually decays faster than every exponential $e^{-cn}$, $c>0$.

```lean
theorem vu_permanent : ∀ c : ℝ, 0 < c → ∀ᶠ n : ℕ in atTop,
    (permanentProbability n 0 : ℝ) ≤ Real.exp (-c * n)
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Arxiv/2005.02797/ZeroPermanent.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2005.02797/ZeroPermanent.lean#L50).

## `Arxiv.«2005.02797».vu_permanent.variants.exponential`

Solved: stated here without proof.

> Hunter, Kwan and Sauermann's exponential bound holds with one absolute rate for every
> matrix order and every possible value of the permanent.

```lean
theorem vu_permanent.variants.exponential : ∃ c : ℝ, 0 < c ∧ ∀ n : ℕ, 0 < n → ∀ x : ℤ,
    (permanentProbability n x : ℝ) ≤ Real.exp (-c * n)
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Arxiv/2005.02797/ZeroPermanent.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2005.02797/ZeroPermanent.lean#L57).

## `Arxiv.«2005.02797».vu_permanent.variants.zero_probability_iff`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000004](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000004).

> Teichert's characterization. The zero-permanent probability vanishes exactly when
> $n+1$ is a power of two.

```lean
theorem vu_permanent.variants.zero_probability_iff {n : ℕ} (hn : 0 < n) :
    permanentProbability n 0 = 0 ↔ ∃ k : ℕ, n + 1 = 2 ^ k
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Arxiv/2005.02797/ZeroPermanent.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2005.02797/ZeroPermanent.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2005.02797/ZeroPermanent.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2005.02797/ZeroPermanent.lean)
