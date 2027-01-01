---
declaration: theorem
origin: cited
lean: Mathoverflow484936.mathoverflow_484936
statement: formalized
---

# Mathoverflow 484936: Pythagorean triples among values of Ramanujan's tau function

> Zhi-Wei Sun conjectured that there are no positive integers $k,m,n$ such that
> $\tau(k)^2+\tau(m)^2=\tau(n)^2$, where $\tau$ is Ramanujan's tau function. This conjecture
> implies Lehmer's conjecture that $\tau$ never vanishes on positive integers.
>
> *References:*
> - [mathoverflow/484936](https://mathoverflow.net/questions/484936).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A000594](https://oeis.org/A000594).

*Quoted from [FormalConjectures/Mathoverflow/484936.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484936.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow484936.mathoverflow_484936`

Open: stated without proof.

> There are no positive integers $k,m,n$ with
> $\tau(k)^2+\tau(m)^2=\tau(n)^2$.

```lean
theorem mathoverflow_484936 :
    ∀ k m n : ℕ, 0 < k → 0 < m → 0 < n →
      RamanujanTau.τ k ^ 2 + RamanujanTau.τ m ^ 2 ≠ RamanujanTau.τ n ^ 2
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/484936.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484936.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/484936.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484936.lean)
- [mathoverflow/484936](https://mathoverflow.net/questions/484936)
