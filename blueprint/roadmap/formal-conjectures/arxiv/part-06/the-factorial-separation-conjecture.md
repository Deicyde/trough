---
declaration: theorem
origin: cited
lean: Arxiv.«2610.25661».factorial_separation
statement: formalized
---

# The factorial separation conjecture

> The paper proves the conjecture in several cases: when the exponent $k$ is divisible by $3$ (it
> then holds for $n \ge 6$), for even $k \ge 4$, when every prime factor of $m$ is at most $n + 2$,
> and for exponents divisible by $5$ in the range $8 \le n \le 1100$ and for all sufficiently
> large $n$.
>
> *Reference:* [arxiv/2610.25661](https://arxiv.org/abs/2610.25661)
> **The factorial separation conjecture**
> by *Valmir Krasniqi*

*Quoted from [FormalConjectures/Arxiv/2610.25661/FactorialSeparation.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2610.25661/FactorialSeparation.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2610.25661».factorial_separation`

Open: stated without proof.

> **Factorial Separation Conjecture** (Conjecture 1.1): for every $n \ge 8$ and all integers
> $m, k \ge 2$, the factorial $n!$ and the perfect power $m^k$ differ by more than $n$:
>
> $$|n! - m^k| > n.$$

```lean
theorem factorial_separation (n m k : ℕ) (hn : 8 ≤ n) (hm : 2 ≤ m) (hk : 2 ≤ k) :
    (n : ℤ) < |(n.factorial : ℤ) - (m : ℤ) ^ k|
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2610.25661/FactorialSeparation.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2610.25661/FactorialSeparation.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2610.25661/FactorialSeparation.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2610.25661/FactorialSeparation.lean)
- [arxiv/2610.25661](https://arxiv.org/abs/2610.25661)
