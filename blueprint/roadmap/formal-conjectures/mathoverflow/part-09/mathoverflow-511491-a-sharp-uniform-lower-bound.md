---
declaration: theorem
origin: cited
lean: Mathoverflow511491.mathoverflow_511491
statement: formalized
---

# Mathoverflow 511491: A sharp uniform lower bound for the nth composite number

> Let $A_n$ be the $n$th composite number, with $A_1 = 4$, and let $c_i$ be the coefficients of
> its asymptotic expansion
>
> $$A_n = n \left(1 + \sum_{i=1}^k \frac{c_i}{\log^i n}\right) + o\left(\frac{n}{\log^k n}\right).$$
>
> For $k \ge 2$, define
>
> $$S_k(n,m) = \sum_{i=2}^k \frac{1}{\log^i n} \sum_{j=1}^{i-1}
>   c_{i-j} \binom{i-1}{j} \log^j m.$$
>
> The conjecture is that for every $k \ge 3$ and all integers $2 \le m \le n$,
>
> $$A_{\lfloor n/m \rfloor} - \frac{A_n}{m} \ge \frac{n}{m} S_k(n,m) - S_k(2,2) + 1.$$
>
> Equality holds at $(n,m) = (2,2)$.
>
> *References:*
> - [mathoverflow/511491](https://mathoverflow.net/questions/511491).
> - Asked by [*John C*](https://mathoverflow.net/users/577809/john-c).

*Quoted from [FormalConjectures/Mathoverflow/511491.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511491.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow511491.mathoverflow_511491`

Open: stated without proof.

> For every $k \ge 3$ and all integers $2 \le m \le n$, the difference
> $A_{\lfloor n/m \rfloor} - A_n/m$ satisfies the lower bound normalized at $(2,2)$.

```lean
theorem mathoverflow_511491 :
    ∀ c : ℕ → ℝ, IsAsymptoticCoefficients c →
      ∀ k : ℕ, 3 ≤ k → ∀ n m : ℕ, 2 ≤ m → m ≤ n →
        (A (n / m) : ℝ) - (A n : ℝ) / (m : ℝ) ≥
          (n : ℝ) / (m : ℝ) * S c k n m - S c k 2 2 + 1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/511491.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511491.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/511491.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511491.lean)
- [mathoverflow/511491](https://mathoverflow.net/questions/511491)
