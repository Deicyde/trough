---
declaration: theorem
origin: cited
lean: Mathoverflow515701.mathoverflow_515701
statement: formalized
---

# Mathoverflow 515701: Dyadic averaging and the variance of rough integers

> For a natural number $y$, let $Q_y=\prod_{p\le y}p$ and
> $\delta_y=\prod_{p\le y}(1-1/p)$. Define
>
> $$F_{H,y}(m)=\sum_{n=1}^{H}\mathbf 1_{(m+n,Q_y)=1}-H\delta_y,\qquad
> M(H,y)=\frac1{Q_y}\sum_{m=0}^{Q_y-1}F_{H,y}(m)^2.$$
>
> The question asks whether averaging over the dyadic range $[X,2X)$ recovers the full-period
> variance for $y=\lfloor(\log X)^A\rfloor$ and $H=\lfloor X^\beta\rfloor$, when $A>1$ and
> $0\lt \beta<2/(A+1)$.
>
> *References:*
> - [mathoverflow/515701](https://mathoverflow.net/questions/515701).
> - Asked by [*Lauren Marton*](https://mathoverflow.net/users/600469/lauren-marton).

*Quoted from [FormalConjectures/Mathoverflow/515701.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515701.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow515701.mathoverflow_515701`

Open: stated without proof.

> Is the dyadic average of $F_{H,y}^2$ asymptotic to the full-period variance as
> $X\to\infty$, for every fixed $A>1$ and $0\lt \beta<2/(A+1)$, where
> $y=\lfloor(\log X)^A\rfloor$ and $H=\lfloor X^\beta\rfloor$?

```lean
theorem mathoverflow_515701 :
    ∀ A β : ℝ, 1 < A → 0 < β → β < 2 / (A + 1) →
      IsEquivalent atTop (dyadicAverage A β)
        (fun X : ℕ => M ⌊(X : ℝ) ^ β⌋₊ ⌊(Real.log X) ^ A⌋₊)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515701.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515701.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515701.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515701.lean)
- [mathoverflow/515701](https://mathoverflow.net/questions/515701)
