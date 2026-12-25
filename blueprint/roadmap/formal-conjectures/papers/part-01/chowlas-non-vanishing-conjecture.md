---
declaration: theorem
origin: cited
lean: ChowlaNonvanishingConjecture.chowla_nonvanishing_conjecture
statement: formalized
---

# Chowla's non-vanishing conjecture

> Chowla conjectured that $L(1/2, \chi) \ne 0$ for every primitive quadratic Dirichlet character
> $\chi$. A Dirichlet character is quadratic when $\chi^2 = 1$, equivalently when it takes only the
> values $0$, $1$, and $-1$.
>
> Soundararajan proved that $L(1/2, \chi_{8d}) \ne 0$ for at least $7/8$ of the odd square-free
> positive integers $d$. Function-field analogues over $\mathbb{F}_q(T)$ have been proved in a
> statistical form. The original conjecture over $\mathbb{Q}$ remains open.
>
> *References:*
> - [Ch65] S. Chowla, *The Riemann Hypothesis and Hilbert's Tenth Problem*, Gordon and Breach,
>   New York, 1965.
> - [So00] K. Soundararajan, *Nonvanishing of quadratic Dirichlet $L$-functions at $s = 1/2$*,
>   Ann. of Math. **152** (2000), 447–488.
> - [KPS26] P. Koymans, C. Pagano, and M. Shusterman, *Chowla's non-vanishing conjecture over
>   $\mathbb{F}_q(T)$*, arXiv:2609.11855, 2026.
> - [Sh26] Jiahe Shen, *Chowla's nonvanishing conjecture over global function fields of odd
>   characteristic*, arXiv:2612.34089, 2026.

*Quoted from [FormalConjectures/Paper/ChowlaNonvanishingConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/ChowlaNonvanishingConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `ChowlaNonvanishingConjecture.chowla_nonvanishing_conjecture`

Open: stated without proof.

> Chowla's non-vanishing conjecture. If `χ` is a primitive quadratic Dirichlet character, then
> `L(1/2, χ) ≠ 0`.

```lean
theorem chowla_nonvanishing_conjecture :
    ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N),
      χ.IsPrimitive → χ ^ 2 = 1 → χ.LFunction (1 / 2) ≠ 0
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/ChowlaNonvanishingConjecture.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/ChowlaNonvanishingConjecture.lean#L85).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/ChowlaNonvanishingConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/ChowlaNonvanishingConjecture.lean)
