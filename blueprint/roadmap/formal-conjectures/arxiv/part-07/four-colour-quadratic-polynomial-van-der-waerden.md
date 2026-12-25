---
declaration: theorem
origin: cited
lean: Arxiv.«2611.14913».optimal_coefficient
statement: formalized
---

# Four colour quadratic polynomial van der Waerden numbers

> For a polynomial $P$ with $P(0) = 0$, the number $W(P; r)$ is the least $N$ such that every
> $r$-colouring of $\{1, \dots, N\}$ has two distinct integers of the same colour whose difference
> is a value of $P$ at an integer.
>
> Kumthekar, Gasarch, Regli and Whitehouse show that the least constant $C_4$ with
> $W(ex^2 + fx; 4) \le C_4(|e| + |f|) + 1$ for all nonzero $ex^2 + fx$ satisfies
> $57 \le C_4 \le 64$, and ask for its value. The lower bound comes from $W(x^2; 4) = 58$.
>
> *References:*
> - [arxiv/2611.14913](https://arxiv.org/abs/2611.14913)
>   **Exact Values and Bounds for Four Color Quadratic Polynomial van der Waerden Numbers**
>   by *Ishan Kumthekar, William Gasarch, William Regli and Ian Whitehouse*

*Quoted from [FormalConjectures/Arxiv/2611.14913/PolynomialVanDerWaerden.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2611.14913/PolynomialVanDerWaerden.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `Arxiv.«2611.14913».optimal_coefficient`

Open: stated without proof.

> What is the least $C_4$ such that $W(ex^2 + fx; 4) \le C_4(|e| + |f|) + 1$ for every
> nonzero polynomial $ex^2 + fx$?

```lean
theorem optimal_coefficient :
    IsLeast {C : ℝ | IsLinearCoefficient C} optimal_coefficient.answer
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2611.14913/PolynomialVanDerWaerden.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2611.14913/PolynomialVanDerWaerden.lean#L85).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2611.14913/PolynomialVanDerWaerden.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2611.14913/PolynomialVanDerWaerden.lean)
- [arxiv/2611.14913](https://arxiv.org/abs/2611.14913)
