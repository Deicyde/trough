---
declaration: theorem
origin: cited
lean: Mathoverflow280123.mathoverflow_280123
statement: formalized
---

# Mathoverflow 280123: Sums of positive integers giving weighted quadratic primes

> For coprime positive integers $m$ and $n$, it is conjectured that there is a threshold beyond
> which a positive integer $k$ can be written as $k=a+b$ with $a,b>0$ and $ma^2+nb^2$ an odd
> prime if and only if $\gcd(k,m+n)=1$. The case $m=n=1$ is related to the question recorded for
> OEIS A036468 about odd sums $a+b$ with $a^2+b^2$ prime.
>
> *References:*
> - [mathoverflow/280123](https://mathoverflow.net/questions/280123).
> - Asked by [*Lehs*](https://mathoverflow.net/users/57255/lehs).

*Quoted from [FormalConjectures/Mathoverflow/280123.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/280123.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow280123.mathoverflow_280123`

Open: stated without proof.

> For all coprime positive integers $m$ and $n$, there exists $N$ such that above $N$ the
> sums $a+b$ of positive integers with $ma^2+nb^2$ an odd prime are exactly the integers coprime
> to $m+n$. If such an $N$ exists, a least one exists by well-ordering.

```lean
theorem mathoverflow_280123 :
    ∀ m n : ℕ, 0 < m → 0 < n → Nat.Coprime m n →
      ∃ N : ℕ,
        {k : ℕ | N < k ∧ ∃ a b : ℕ, 0 < a ∧ 0 < b ∧ a + b = k ∧
          (m * a ^ 2 + n * b ^ 2).Prime ∧ 2 < m * a ^ 2 + n * b ^ 2} =
        {k : ℕ | N < k ∧ Nat.Coprime k (m + n)}
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/280123.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/280123.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/280123.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/280123.lean)
- [mathoverflow/280123](https://mathoverflow.net/questions/280123)
