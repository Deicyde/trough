---
declaration: theorem
origin: cited
lean: Arxiv.«2501.03754».partition_not_perfect_power, Arxiv.«2501.03754».finite_partition_near_perfect_power
statement: formalized
---

# Do perfect powers repel partition numbers?

> Let $p(n)$ be the number of partitions of $n$. Sun conjectured that $p(n)$ is never a perfect power
> for $n > 1$. Merca, Ono and Tsai confirm this in many cases using work of Bennett and Siksek on
> Diophantine equations, and conjecture that perfect powers repel the partition numbers in the
> following sense: if $\Delta_k(n)$ is the distance from $p(n)$ to the nearest $k$-th power, then for
> each $k > 1$ and $d \ge 0$ only finitely many $n$ satisfy $\Delta_k(n) \le d$.
>
> *Reference:* [arxiv/2501.03754](https://arxiv.org/abs/2501.03754)
> **Do perfect powers repel partition numbers?**
> by *Mircea Merca, Ken Ono, Wei-Lun Tsai*

*Quoted from [FormalConjectures/Arxiv/2501.03754/PerfectPowersRepelPartitionNumbers.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2501.03754/PerfectPowersRepelPartitionNumbers.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2501.03754».partition_not_perfect_power`

Open: stated without proof.

> Conjecture of Sun: if $n > 1$, then $p(n)$ is not a $k$-th power of an integer for any
> $k > 1$.

```lean
theorem partition_not_perfect_power (n : ℕ) (hn : 1 < n) (k : ℕ) (hk : 1 < k) :
    ¬ ∃ m : ℕ, Nat.card (Nat.Partition n) = m ^ k
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2501.03754/PerfectPowersRepelPartitionNumbers.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2501.03754/PerfectPowersRepelPartitionNumbers.lean#L47).

## `Arxiv.«2501.03754».finite_partition_near_perfect_power`

Open: stated without proof.

> Conjecture 1 of Merca–Ono–Tsai: if $k > 1$ and $d \ge 0$, then there are only finitely many $n$
> for which $p(n)$ lies within $d$ of a $k$-th power.

```lean
theorem finite_partition_near_perfect_power (k : ℕ) (hk : 1 < k) (d : ℕ) :
    {n : ℕ | distToPower k n ≤ d}.Finite
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2501.03754/PerfectPowersRepelPartitionNumbers.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2501.03754/PerfectPowersRepelPartitionNumbers.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2501.03754/PerfectPowersRepelPartitionNumbers.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2501.03754/PerfectPowersRepelPartitionNumbers.lean)
- [arxiv/2501.03754](https://arxiv.org/abs/2501.03754)
