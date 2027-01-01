---
declaration: theorem
origin: cited
lean: Mathoverflow376777.mathoverflow_376777, Mathoverflow376777.mathoverflow_376777.variants.ratio
statement: formalized
---

# Mathoverflow 376777: Distinctness of products and ratios of totients and divisor sums

> Let $\varphi$ be Euler's totient function and let $\sigma(n)=\sum_{d\mid n}d$.
> Are the numbers $\varphi(n^2)\sigma(n^2)$, for positive integers $n$, pairwise distinct?
> A second question asks the same for the rational numbers $\sigma(n^2)/\varphi(n^2)$.
> Zhi-Wei Sun conjectured that both answers are affirmative and verified both up to $10^7$.
>
> *References:*
> - [mathoverflow/376777](https://mathoverflow.net/questions/376777).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).

*Quoted from [FormalConjectures/Mathoverflow/376777.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/376777.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow376777.mathoverflow_376777`

Open: stated without proof.

> Are the values $\varphi(n^2)\sigma(n^2)$ pairwise distinct for positive integers $n$?

```lean
theorem mathoverflow_376777 :
    ∀ m n : ℕ, 0 < m → 0 < n →
      (m ^ 2).totient * ArithmeticFunction.sigma 1 (m ^ 2) =
        (n ^ 2).totient * ArithmeticFunction.sigma 1 (n ^ 2) →
      m = n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/376777.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/376777.lean#L39).

## `Mathoverflow376777.mathoverflow_376777.variants.ratio`

Open: stated without proof.

> Are the rational values $\sigma(n^2)/\varphi(n^2)$ pairwise distinct for positive
> integers $n$?

```lean
theorem mathoverflow_376777.variants.ratio :
    ∀ m n : ℕ, 0 < m → 0 < n →
      (ArithmeticFunction.sigma 1 (m ^ 2) : ℚ) / ((m ^ 2).totient : ℚ) =
        (ArithmeticFunction.sigma 1 (n ^ 2) : ℚ) / ((n ^ 2).totient : ℚ) →
      m = n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/376777.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/376777.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/376777.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/376777.lean)
- [mathoverflow/376777](https://mathoverflow.net/questions/376777)
