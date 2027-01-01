---
declaration: theorem
origin: cited
lean: Mathoverflow516513.mathoverflow_516513, Mathoverflow516513.mathoverflow_516513.variants.strong
statement: formalized
---

# Mathoverflow 516513

> An odd primitive abundant number is an odd abundant number none of whose proper divisors is
> abundant. Is it true that for every such $n$, the number $\frac{n+1}{2}$ is a sum of distinct
> positive divisors of $n$? The source also proposes a stronger conjecture: for every
> $\varepsilon > 0$ and all sufficiently large such $n$, every positive integer $k$ with
> $\varepsilon n < k \le (1 - \varepsilon) n$ is a sum of distinct positive divisors of $n$.
>
> *References:*
> - [mathoverflow/516513](https://mathoverflow.net/questions/516513), asked by user
>   [*G. Melfi*](https://mathoverflow.net/users/117920/g-melfi).

*Quoted from [FormalConjectures/Mathoverflow/516513.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516513.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow516513.mathoverflow_516513`

Open: stated without proof.

> For every odd primitive abundant number $n$, is $\frac{n+1}{2}$ a sum of distinct positive
> divisors of $n$?

```lean
theorem mathoverflow_516513 :
    ∀ n : ℕ, IsOddPrimitiveAbundant n → IsSumOfDistinctDivisors n ((n + 1) / 2)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/516513.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516513.lean#L49).

## `Mathoverflow516513.mathoverflow_516513.variants.strong`

Open: stated without proof.

> For every $\varepsilon > 0$, every sufficiently large odd primitive abundant number $n$
> represents every positive integer $k$ with $\varepsilon n < k \le (1 - \varepsilon) n$ as a sum
> of distinct positive divisors.

```lean
theorem mathoverflow_516513.variants.strong :
    ∀ ε : ℝ, 0 < ε → ∃ M : ℕ, ∀ n : ℕ, M < n → IsOddPrimitiveAbundant n →
      ∀ k : ℕ, 0 < k → ε * n < k → (k : ℝ) ≤ (1 - ε) * n →
        IsSumOfDistinctDivisors n k
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/516513.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516513.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/516513.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516513.lean)
- [mathoverflow/516513](https://mathoverflow.net/questions/516513)
