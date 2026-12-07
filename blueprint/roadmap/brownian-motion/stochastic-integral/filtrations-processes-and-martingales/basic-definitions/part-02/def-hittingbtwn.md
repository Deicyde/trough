---
declaration: definition
origin: cited
mathlib: true
mathlib_declaration: MeasureTheory.hittingBtwn
---

# hittingBtwn

For $X : T \to \Omega \to E$ a stochastic process, $B$ a subset of $E$ and $t_0, t_1 \in T$, the hitting time of $X$ in $B$ between $t_0$ and $t_1$ is the random variable $\Omega \to T\cup\{\infty\}$ defined by

$$
\begin{aligned}
\tau_{B, t_0, t_1}(\omega) = \inf\{t \in T \mid t_0 \le t \le t_1, \: X_t(\omega) \in B\} \: ,
\end{aligned}
$$

in which the infimum is infinite if the set is empty.

## Depends on

Its statement uses no other node of the blueprint.

## Lean

Formalized as [`MeasureTheory.hittingBtwn`](https://RemyDegenne.github.io/brownian-motion/docs/find/#doc/MeasureTheory.hittingBtwn).

## Sources

- [Brownian motion blueprint: chapters/filtration_martingale.tex, line 303](https://github.com/RemyDegenne/brownian-motion/blob/8fd8dc52830cdd07cf9cc8eadd533e284425fa6f/blueprint/src/chapters/filtration_martingale.tex#L303)
