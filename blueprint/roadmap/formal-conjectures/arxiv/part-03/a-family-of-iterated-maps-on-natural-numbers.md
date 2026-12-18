---
declaration: theorem
origin: cited
lean: Arxiv.«2312.06629».loops_unbounded, Arxiv.«2312.06629».every_period_occurs
statement: formalized
---

# A family of iterated maps on natural numbers

> For `k ≥ 1`, Das defines `φ_k : ℕ \ {1} → ℕ \ {1}` by `φ_k x = x + k` when `x` is prime and
> `φ_k x =` the largest prime divisor of `x` when `x` is composite. Every orbit is eventually
> periodic, and for fixed `k` there are only finitely many loops. Numerical evidence leads to two open
> questions: the number of loops is unbounded in `k`, and every period `l ≥ 2` occurs for some prime
> starting point and some `k`.
>
> *Reference:* [A Family of Iterated Maps on Natural Numbers](https://arxiv.org/abs/2312.06629)
>
> **A Family of Iterated Maps on Natural Numbers**
> by *Angsuman Das*

*Quoted from [FormalConjectures/Arxiv/2312.06629/IteratedPrimeMaps.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2312.06629/IteratedPrimeMaps.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2312.06629».loops_unbounded`

Open: stated without proof.

> For every `m`, some `k` makes `φ_k` have more than `m` distinct loops.

```lean
theorem loops_unbounded :
    ∀ m : ℕ, ∃ k : ℕ, 0 < k ∧ (m : ℕ∞) < (loops k).encard
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2312.06629/IteratedPrimeMaps.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2312.06629/IteratedPrimeMaps.lean#L50).

## `Arxiv.«2312.06629».every_period_occurs`

Open: stated without proof.

> For every `l ≥ 2`, there are a prime `p` and `k ≥ 1` such that the orbit of `p` under `φ_k` is
> eventually periodic with period exactly `l`.

```lean
theorem every_period_occurs :
    ∀ l : ℕ, 2 ≤ l → ∃ p : ℕ, p.Prime ∧ ∃ k : ℕ, 0 < k ∧
      ∃ n : ℕ, Function.minimalPeriod (phi k) ((phi k)^[n] p) = l
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2312.06629/IteratedPrimeMaps.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2312.06629/IteratedPrimeMaps.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2312.06629/IteratedPrimeMaps.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2312.06629/IteratedPrimeMaps.lean)
- [A Family of Iterated Maps on Natural Numbers](https://arxiv.org/abs/2312.06629)
