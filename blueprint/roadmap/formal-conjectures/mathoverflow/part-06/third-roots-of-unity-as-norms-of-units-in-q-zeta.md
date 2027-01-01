---
declaration: theorem
origin: cited
lean: Mathoverflow469155.proportion_zetaIsUnitNorm
statement: formalized
---

# Third roots of unity as norms of units in $\mathbb{Q}(\zeta_3, \sqrt[3]{\ell})$

> *Reference:* [mathoverflow/469155](https://mathoverflow.net/questions/469155)
> asked by user [*kdt*](https://mathoverflow.net/users/116598/kdt)
>
> Let $K = \mathbb{Q}(\zeta_3)$, let $\ell \equiv 1 \pmod 9$ be a prime and let
> $L = \mathbb{Q}(\sqrt[3]{\ell}, \zeta_3)$. Then $\zeta_3$ is a norm from $L$ to $K$. The question
> asks for which proportion of the primes $\ell \equiv 1 \pmod 9$ the root $\zeta_3$ is the norm of a
> unit of $L$, i.e. $\zeta_3 \in N_{L/K}(E_L)$.
>
> Conventions:
> * $L$ is the splitting field of $X^3 - \ell$ over `CyclotomicField 3 ℚ`.
> * Since $N(u^{-1}) = N(u)^{-1}$, $\zeta_3 \in N_{L/K}(E_L)$ iff some unit of $L$ has norm a
>   primitive cube root of unity; this form does not depend on a choice of $\zeta_3$.
> * A unit of the ring of integers of $L$ is a nonzero $u \in L$ with $u$ and $u^{-1}$ integral
>   over $\mathbb{Z}$.
> * The proportion is the limit of the ratio of the counting functions of primes $\ell \le x$.

*Quoted from [FormalConjectures/Mathoverflow/469155.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/469155.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow469155.proportion_zetaIsUnitNorm`

Open: stated without proof.

> For what proportion of the primes $\ell \equiv 1 \pmod 9$ is $\zeta_3$ the norm
> $N_{L/K}(u)$ of a unit $u$ of $L = \mathbb{Q}(\sqrt[3]{\ell}, \zeta_3)$, where
> $K = \mathbb{Q}(\zeta_3)$?

```lean
theorem proportion_zetaIsUnitNorm :
    Tendsto
      (fun x : ℕ => (countPrimes ZetaIsUnitNorm x : ℝ) / (countPrimes (fun _ => True) x : ℝ))
      atTop (𝓝 proportion_zetaIsUnitNorm.answer)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/469155.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/469155.lean#L77).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/469155.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/469155.lean)
- [mathoverflow/469155](https://mathoverflow.net/questions/469155)
