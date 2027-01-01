---
declaration: theorem
origin: cited
lean: Mathoverflow332255.mathoverflow_332255
statement: formalized
---

# Mathoverflow 332255: Primes whose modular inverses are squares

> For a prime $p$ and $1\le k\lt p$, let $\overline{k}$ be the unique element of
> $\{1,\ldots,p-1\}$ with $k\overline{k}\equiv 1\pmod p$. Zhi-Wei Sun conjectured that for
> every prime $p>5$, some prime $q\lt p$ has an inverse $\overline{q}$ that is an integer square.
> For example, the inverse of $13$ modulo $23$ is $4^2$.
>
> *References:*
> - [mathoverflow/332255](https://mathoverflow.net/questions/332255).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A242425](https://oeis.org/A242425).
> - [OEIS A242441](https://oeis.org/A242441).

*Quoted from [FormalConjectures/Mathoverflow/332255.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/332255.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow332255.mathoverflow_332255`

Open: stated without proof.

> For every prime $p>5$, there is a prime $q\lt p$ whose least positive inverse modulo $p$
> is an integer square.

```lean
theorem mathoverflow_332255 :
    ∀ p : ℕ, p.Prime → 5 < p → ∃ q k : ℕ, q.Prime ∧ q < p ∧
      1 ≤ k ^ 2 ∧ k ^ 2 < p ∧ q * k ^ 2 ≡ 1 [MOD p]
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/332255.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/332255.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/332255.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/332255.lean)
- [mathoverflow/332255](https://mathoverflow.net/questions/332255)
