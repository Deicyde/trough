---
declaration: theorem
origin: cited
lean: GonekConjecture.gonek_conjecture
statement: formalized
---

# Gonek's conjecture on the negative second moment of $\zeta'(\rho)$

> Let $\zeta(s)$ denote the Riemann zeta function. Assuming the Riemann Hypothesis and that all
> non-trivial zeros $\rho = \tfrac{1}{2} + i\gamma$ of $\zeta(s)$ are simple, S. M. Gonek (1989)
> conjectured that the discrete negative second moment of the derivative $\zeta'(\rho)$ satisfies
>
> $$
>   \sum_{0 < \gamma \le T} \frac{1}{|\zeta'(\rho)|^2} \sim \frac{3}{\pi^3} T
>   \qquad (T \to \infty).
> $$
>
> The same asymptotic constant $3/\pi^3$ was later recovered independently from random matrix theory
> by Hughes, Keating, and O'Connell (2000). Assuming the Riemann Hypothesis and simplicity of zeros,
> Milinovich and Ng (2011) proved the lower bound
> $\sum_{0 < \gamma \le T} |\zeta'(\rho)|^{-2} \ge (\tfrac{3}{2\pi^3} - o(1)) T$, which is half
> of Gonek's conjectured constant; the full asymptotic remains open.
>
> *References:*
> - S. M. Gonek, *On negative moments of the Riemann zeta-function*, Mathematika **36** (1989),
>   71–88.
> - C. P. Hughes, J. P. Keating, and N. O'Connell, *Random matrix theory and the derivative of the
>   Riemann zeta function*, Proc. R. Soc. Lond. A **456** (2000), 2611–2627.
> - M. B. Milinovich and N. Ng, *A note on a conjecture of Gonek*, Funct. Approx. Comment. Math.
>   **46** (2012), 177–187, [arXiv:1106.1160](https://arxiv.org/abs/1106.1160).

*Quoted from [FormalConjectures/Paper/GonekConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/GonekConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements and 3 API statements, counted here but not shown.

## `GonekConjecture.gonek_conjecture`

Open: stated without proof.

> **Gonek's conjecture** (1989): Assuming the Riemann Hypothesis and that all non-trivial zeros
> of $\zeta(s)$ are simple,
>
> $$
>   \sum_{0 < \gamma \le T} \frac{1}{|\zeta'(1/2 + i\gamma)|^2} \sim \frac{3}{\pi^3} T
>   \qquad (T \to \infty).
> $$

```lean
theorem gonek_conjecture (hRH : RiemannHypothesis) (hSimple : SimpleZetaZeros) :
    gonekSum ~[atTop] fun T ↦ (3 / π ^ 3) * T
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [30 Functions of a complex variable](../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/Paper/GonekConjecture.lean, line 123](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/GonekConjecture.lean#L123).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/GonekConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/GonekConjecture.lean)
- [arXiv:1106.1160](https://arxiv.org/abs/1106.1160)
