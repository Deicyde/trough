---
declaration: theorem
origin: cited
lean: Mathoverflow331984.mathoverflow_331984
statement: formalized
---

# Mathoverflow 331984: Bounded positive integers divisible by a shifted totient

> Let $\varphi$ be Euler's totient function. Zhi-Wei Sun asked whether for every integer $m>1$
> there is a positive integer $n\le m^2-m$ such that $\varphi(m+n)$ divides $n$.
>
> *References:*
> - [mathoverflow/331984](https://mathoverflow.net/questions/331984).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A248568](https://oeis.org/A248568).

*Quoted from [FormalConjectures/Mathoverflow/331984.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/331984.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow331984.mathoverflow_331984`

Open: stated without proof.

> Is it true that for every integer $m>1$ there exists a positive integer $n\le m^2-m$
> such that $\varphi(m+n)$ divides $n$?

```lean
theorem mathoverflow_331984 :
    ∀ m : ℕ, 1 < m → ∃ n : ℕ,
      0 < n ∧ n ≤ m ^ 2 - m ∧ Nat.totient (m + n) ∣ n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/331984.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/331984.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/331984.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/331984.lean)
- [mathoverflow/331984](https://mathoverflow.net/questions/331984)
