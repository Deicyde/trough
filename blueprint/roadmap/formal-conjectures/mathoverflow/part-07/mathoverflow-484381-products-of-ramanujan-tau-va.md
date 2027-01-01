---
declaration: theorem
origin: cited
lean: Mathoverflow484381.mathoverflow_484381
statement: formalized
---

# Mathoverflow 484381: Products of Ramanujan tau values as perfect powers

> Let $\tau$ be Ramanujan's tau function. Zhi-Wei Sun asked whether
> $|\tau(m)\tau(n)|$ can be a perfect power for distinct positive integers $m$ and $n$, where
> a perfect power is a number $k^e$ with integers $k,e\ge 2$. He conjectured that the answer is
> negative. Since $\tau(1)=1$, a negative answer also implies that no single value $|\tau(n)|$
> is a perfect power.
>
> *References:*
> - [mathoverflow/484381](https://mathoverflow.net/questions/484381).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A000594](https://oeis.org/A000594).

*Quoted from [FormalConjectures/Mathoverflow/484381.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484381.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow484381.mathoverflow_484381`

Open: stated without proof.

> Are there distinct positive integers $m,n$ such that $|\tau(m)\tau(n)|=k^e$ for some
> integers $k,e\ge 2$?

```lean
theorem mathoverflow_484381 :
    ∃ m n k e : ℕ, 0 < m ∧ 0 < n ∧ m ≠ n ∧ 2 ≤ k ∧ 2 ≤ e ∧
      (RamanujanTau.τ m * RamanujanTau.τ n).natAbs = k ^ e
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/484381.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484381.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/484381.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/484381.lean)
- [mathoverflow/484381](https://mathoverflow.net/questions/484381)
