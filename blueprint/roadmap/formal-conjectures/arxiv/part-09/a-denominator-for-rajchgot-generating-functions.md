---
declaration: theorem
origin: cited
lean: Arxiv.«2612.29788».polynomial_numerator
statement: formalized
---

# A denominator for Rajchgot generating functions

> William T. Dugan, Gayee Park and Jesse Selover,
> *A note on enumerating permutations by their Rajchgot index*.
>
> *References:*
> - [arXiv:2612.29788v1, Conjecture 5.11](https://arxiv.org/pdf/2612.29788v1#page=17)

*Quoted from [FormalConjectures/Arxiv/2612.29788/RajchgotSeries.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.29788/RajchgotSeries.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Arxiv.«2612.29788».polynomial_numerator`

Open: stated without proof.

> Conjecture 5.11. For $i,j \ge 0$, let $V_{i,j}(x) = \sum_{n \ge 1} v_{i,j}(n)x^n$,
> where $v_{i,j}(n)$ counts permutations $w \in S_n$ with
> $\operatorname{raj}(w)-\operatorname{inv}(w)=i$ and $\operatorname{raj}(w)-\operatorname{maj}(w)=j$.
> Then $(2x-1)^{i+1}(x-1)^j V_{i,j}(x)$ is a polynomial with integer coefficients.

```lean
theorem polynomial_numerator (i j : ℕ) :
    let V : PowerSeries ℤ := PowerSeries.mk fun n ↦ if n = 0 then 0 else
      ({w : Equiv.Perm (Fin n) | raj w = (stats w).1 + i ∧
        raj w = (stats w).2 + j}.ncard : ℤ)
    ∃ h : Polynomial ℤ, V * (2 * PowerSeries.X - 1) ^ (i + 1) *
      (PowerSeries.X - 1) ^ j = (h : PowerSeries ℤ)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2612.29788/RajchgotSeries.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.29788/RajchgotSeries.lean#L58).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.29788/RajchgotSeries.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.29788/RajchgotSeries.lean)
- [arXiv:2612.29788v1, Conjecture 5.11](https://arxiv.org/pdf/2612.29788v1#page=17)
