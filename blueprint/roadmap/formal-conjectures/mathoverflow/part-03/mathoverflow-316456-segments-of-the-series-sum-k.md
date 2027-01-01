---
declaration: theorem
origin: cited
lean: Mathoverflow316456.mathoverflow_316456
statement: formalized
---

# Mathoverflow 316456: Segments of the series $\sum_k 1/(p_k-1)$

> Let $p_k$ be the $k$-th prime. Zhi-Wei Sun asked whether the contiguous segments
>
> $$\sum_{k=m}^{n}\frac{1}{p_k-1}\qquad (1\le m\le n)$$
>
> are pairwise distinct. He verified this for $1\le m\le n\le 2500$. Erdős and Niven proved
> the analogous statement for the harmonic series.
>
> *References:*
> - [mathoverflow/316456](https://mathoverflow.net/questions/316456).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A261993](https://oeis.org/A261993).

*Quoted from [FormalConjectures/Mathoverflow/316456.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/316456.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow316456.mathoverflow_316456`

Open: stated without proof.

> Are the sums $\sum_{k=m}^{n}1/(p_k-1)$ over nonempty contiguous ranges of primes
> pairwise distinct? Here `Nat.nth Nat.Prime` is indexed from zero.

```lean
theorem mathoverflow_316456 :
    ∀ m n s t : ℕ, m ≤ n → s ≤ t →
      (∑ k ∈ Finset.Icc m n, (1 : ℚ) / ((Nat.nth Nat.Prime k : ℚ) - 1)) =
        (∑ k ∈ Finset.Icc s t, (1 : ℚ) / ((Nat.nth Nat.Prime k : ℚ) - 1)) →
      m = s ∧ n = t
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/316456.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/316456.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/316456.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/316456.lean)
- [mathoverflow/316456](https://mathoverflow.net/questions/316456)
