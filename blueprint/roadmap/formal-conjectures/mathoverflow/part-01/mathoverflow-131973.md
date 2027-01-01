---
declaration: theorem
origin: cited
lean: Mathoverflow131973.mathoverflow_131973
statement: formalized
---

# Mathoverflow 131973

> Is it true that a prime $p$ divides
>
> $$1^1 + 2^2 + 3^3 + \cdots + (p-1)^{p-1}$$
>
> if and only if $p \in \{17, 19\}$?
>
> The heuristic expectation is that there are infinitely many such primes, but $17$ and $19$ are
> the only known ones.
>
> *References:*
> - [mathoverflow/131973](https://mathoverflow.net/questions/131973), asked by user
>   [*Mihir Sheth*](https://mathoverflow.net/users/34414/mihir-sheth).

*Quoted from [FormalConjectures/Mathoverflow/131973.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/131973.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `Mathoverflow131973.mathoverflow_131973`

Open: stated without proof.

> Are $17$ and $19$ the only primes $p$ dividing $\sum_{k=1}^{p-1} k^k$?

```lean
theorem mathoverflow_131973 :
    ∀ p : ℕ, p.Prime →
      (p ∣ (∑ k ∈ Finset.Ico 1 p, k ^ k) ↔ p = 17 ∨ p = 19)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/131973.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/131973.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/131973.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/131973.lean)
- [mathoverflow/131973](https://mathoverflow.net/questions/131973)
