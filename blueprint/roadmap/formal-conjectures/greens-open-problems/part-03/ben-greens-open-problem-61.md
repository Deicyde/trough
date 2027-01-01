---
declaration: theorem
origin: cited
lean: Green61.green_61, Green61.green_61.variants.integers
statement: formalized
---

# Ben Green's Open Problem 61

> *Reference:* [Ben Green's Open Problem 61](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#section.8)
>
> This problem was originally considered by Erdős and Newman.
> [MathOverflow 473086](https://mathoverflow.net/questions/473086), asked by
> [*Curious*](https://mathoverflow.net/users/529553/curious), asks the same question for sets of
> integers, allowing negative elements.

*Quoted from [FormalConjectures/GreensOpenProblems/61.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/61.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Green61.green_61`

Open: stated without proof.

> Suppose that $A + A$ contains the first $n$ squares. Is $|A| \geq n^{1 - o(1)}$?
>
> It is known that necessarily $|A| \geq n^{2/3 - o(1)}$, whilst in the other direction there do
> exist such $A$ with $|A| \ll_C n / \log^C n$ for any $C$.

```lean
theorem green_61 :
    ∃ f : ℕ → ℝ, Tendsto f atTop (𝓝 0) ∧
      ∀ n : ℕ, n ≥ 1 → ∀ (A : Finset ℕ),
        (Finset.Icc 1 n).image (· ^ 2) ⊆ A + A →
          (n : ℝ) ^ (1 - f n) ≤ A.card
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/61.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/61.lean#L45).

## `Green61.green_61.variants.integers`

Open: stated without proof.

> [MathOverflow 473086](https://mathoverflow.net/questions/473086):
> is it true that for every $\varepsilon > 0$, for all sufficiently large $n$, every finite
> set $A$ of integers such that $A + A$ contains $1^2, \ldots, n^2$ has more than
> $n^{1-\varepsilon}$ elements?

```lean
theorem green_61.variants.integers :
    ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
      ∀ A : Finset ℤ,
        (∀ k : ℕ, 1 ≤ k → k ≤ n → (k : ℤ) ^ 2 ∈ A + A) →
          (n : ℝ) ^ (1 - ε) < (A.card : ℝ)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/61.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/61.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/61.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/61.lean)
- [Ben Green's Open Problem 61](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#section.8)
