---
declaration: theorem
origin: cited
lean: Mathoverflow501545.mathoverflow_501545, Mathoverflow501545.mathoverflow_501545.variants.composite
statement: formalized
---

# Mathoverflow 501545

> For a positive integer $n$, let $s(n)$ be the smallest positive integer $m$ such that
> $(p_1-1)^2,\dots,(p_n-1)^2$ are pairwise incongruent modulo $m$, where $p_k$ is the $k$-th
> prime. Zhi-Wei Sun conjectures that $s(n)=p_{n+1}$ for every $n>2$ other than $4$ and $9$.
>
> *References:*
> - [mathoverflow/501545](https://mathoverflow.net/questions/501545), asked by user
>   [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [A387959](https://oeis.org/A387959)
> - [A387947](https://oeis.org/A387947)

*Quoted from [FormalConjectures/Mathoverflow/501545.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501545.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow501545.mathoverflow_501545`

Open: stated without proof.

> For every $n>2$ with $n\ne 4$ and $n\ne 9$, the separating modulus $s(n)$ equals
> $p_{n+1}$.

```lean
theorem mathoverflow_501545 :
    ∀ n : ℕ, 2 < n → n ≠ 4 → n ≠ 9 → s n = Nat.nth Nat.Prime n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/501545.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501545.lean#L48).

## `Mathoverflow501545.mathoverflow_501545.variants.composite`

Open: stated without proof.

> Sun's equivalent Conjecture B: for every composite $m>5$ other than $9$ and $25$, there
> are distinct primes $p,q\lt m$ such that $(p-1)^2\equiv(q-1)^2\pmod m$.

```lean
theorem mathoverflow_501545.variants.composite :
    ∀ m : ℕ, 5 < m → ¬ m.Prime → m ≠ 9 → m ≠ 25 →
      ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p ≠ q ∧ p < m ∧ q < m ∧
        (p - 1) ^ 2 ≡ (q - 1) ^ 2 [MOD m]
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/501545.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501545.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/501545.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/501545.lean)
- [mathoverflow/501545](https://mathoverflow.net/questions/501545)
