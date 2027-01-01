---
declaration: theorem
origin: cited
lean: Arxiv.«2502.11929».primeDivisorsOfOrbit_injective
statement: formalized
---

# Prime numbers and dynamics of the polynomial $x^2 - 1$

> For $n \ge 2$, let $P(n)$ be the set of all prime divisors of the integers in the sequence
> $n, n^2 - 1, (n^2 - 1)^2 - 1, \dots$. Penkov and Stoll ask whether $P(n)$ determines $n$
> uniquely among integers that are not of the form $m^2 - 1$ with $m \ge 2$. The question comes from
> the structure theory of infinite-dimensional Lie algebras. They show that the sets $P(n)$ separate
> all such admissible seeds up to $2^{29}$ (Theorem 3.3, with the restricted meaning of separation in
> Definition 3.1). The restriction on the seeds matters: for instance $P(2) = P(3)$, since
> $3 = 2^2 - 1$ and each prime dividing the initial term recurs two steps later.
>
> *Reference:* [arxiv/2502.11929](https://arxiv.org/abs/2502.11929)
> **Prime numbers and dynamics of the polynomial $x^2-1$**
> by *Ivan Penkov, Michael Stoll*

*Quoted from [FormalConjectures/Arxiv/2502.11929/PrimeDivisorsOrbitX2Minus1.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2502.11929/PrimeDivisorsOrbitX2Minus1.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2502.11929».primeDivisorsOfOrbit_injective`

Open: stated without proof.

> Question 1.1 of Penkov and Stoll: is it true that for all $n, m \ge 2$ that are not of the form
> $a^2 - 1$ with $a \ge 2$, $P(n) = P(m)$ implies $n = m$? A negative answer would negate the whole
> universal statement.

```lean
theorem primeDivisorsOfOrbit_injective :
    ∀ n m : ℕ, 2 ≤ n → 2 ≤ m → (¬ ∃ a : ℕ, 2 ≤ a ∧ n = a ^ 2 - 1) →
      (¬ ∃ a : ℕ, 2 ≤ a ∧ m = a ^ 2 - 1) →
      primeDivisorsOfOrbit n = primeDivisorsOfOrbit m → n = m
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Arxiv/2502.11929/PrimeDivisorsOrbitX2Minus1.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2502.11929/PrimeDivisorsOrbitX2Minus1.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2502.11929/PrimeDivisorsOrbitX2Minus1.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2502.11929/PrimeDivisorsOrbitX2Minus1.lean)
- [arxiv/2502.11929](https://arxiv.org/abs/2502.11929)
