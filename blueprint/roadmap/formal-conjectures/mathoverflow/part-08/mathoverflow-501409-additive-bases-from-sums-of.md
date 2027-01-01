---
declaration: theorem
origin: cited
lean: Mathoverflow501409.mathoverflow_501409, Mathoverflow501409.mathoverflow_501409.variants.asymptotic_basis
statement: formalized
---

# Mathoverflow 501409: Additive bases from sums of initial primes

> Let $S(n)$ be the sum of the first $n$ primes. Zhi-Wei Sun conjectured that every integer
> $n\ge5340$ can be written as $S(i)+S(j)+2S(k)$ with positive integers $i,j,k$. This would imply
> that the values of $S$ form an asymptotic basis of order four, which is asked separately.
>
> *References:*
> - [mathoverflow/501409](https://mathoverflow.net/questions/501409).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A007504](https://oeis.org/A007504).
> - [OEIS A387790](https://oeis.org/A387790).

*Quoted from [FormalConjectures/Mathoverflow/501409.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501409.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow501409.mathoverflow_501409`

Open: stated without proof.

> Every integer $n\ge5340$ is $S(i)+S(j)+2S(k)$ for some positive integers $i,j,k$.

```lean
theorem mathoverflow_501409 :
    ∀ n : ℕ, 5340 ≤ n →
      ∃ i j k : ℕ, 0 < i ∧ 0 < j ∧ 0 < k ∧ n = S i + S j + 2 * S k
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/501409.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501409.lean#L44).

## `Mathoverflow501409.mathoverflow_501409.variants.asymptotic_basis`

Open: stated without proof.

> Is the set $\{S(n):n\ge1\}$ an asymptotic basis of order four? Repetitions are allowed.

```lean
theorem mathoverflow_501409.variants.asymptotic_basis :
    ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
      ∃ i j k l : ℕ, 0 < i ∧ 0 < j ∧ 0 < k ∧ 0 < l ∧
        n = S i + S j + S k + S l
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/501409.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501409.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/501409.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501409.lean)
- [mathoverflow/501409](https://mathoverflow.net/questions/501409)
