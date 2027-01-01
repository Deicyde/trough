---
declaration: theorem
origin: cited
lean: Mathoverflow315341.mathoverflow_315341, Mathoverflow315341.mathoverflow_315341.variants.sum_of_squares
statement: formalized
---

# Mathoverflow 315341: Permutations producing primes from quadratic expressions

> Zhi-Wei Sun conjectured that for every positive integer $n$ there is a permutation $\pi$ of
> $\{1,\ldots,n\}$ such that $k^2+k\pi(k)+\pi(k)^2$ is prime for all $k$, and that for every
> positive integer $n\ne 7$ there is a permutation such that $k^2+\pi(k)^2$ is prime for all $k$.
> The third part of the source, on the number of such permutations being a square, was explained
> in the comments and is not included.
>
> *References:*
> - [mathoverflow/315341](https://mathoverflow.net/questions/315341).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [Z.-W. Sun, On permutations and related topics](https://arxiv.org/abs/1811.10503).
> - [OEIS A321610](https://oeis.org/A321610).

*Quoted from [FormalConjectures/Mathoverflow/315341.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/315341.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow315341.mathoverflow_315341`

Open: stated without proof.

> For every positive integer $n$, there is a permutation $\pi$ of $\{1,\ldots,n\}$ such that
> $k^2+k\pi(k)+\pi(k)^2$ is prime for every $k\in\{1,\ldots,n\}$.

```lean
theorem mathoverflow_315341 :
    ∀ n : ℕ, 0 < n → ∃ π : Equiv.Perm (Fin n), ∀ k : Fin n,
      Nat.Prime (((k : ℕ) + 1) ^ 2 + ((k : ℕ) + 1) * ((π k : ℕ) + 1) +
        ((π k : ℕ) + 1) ^ 2)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/315341.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/315341.lean#L44).

## `Mathoverflow315341.mathoverflow_315341.variants.sum_of_squares`

Open: stated without proof.

> For every positive integer $n\ne 7$, there is a permutation $\pi$ of $\{1,\ldots,n\}$ such
> that $k^2+\pi(k)^2$ is prime for every $k\in\{1,\ldots,n\}$.

```lean
theorem mathoverflow_315341.variants.sum_of_squares :
    ∀ n : ℕ, 0 < n → n ≠ 7 → ∃ π : Equiv.Perm (Fin n), ∀ k : Fin n,
      (((k : ℕ) + 1) ^ 2 + ((π k : ℕ) + 1) ^ 2).Prime
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/315341.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/315341.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/315341.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/315341.lean)
- [mathoverflow/315341](https://mathoverflow.net/questions/315341)
