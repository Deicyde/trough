---
declaration: theorem
origin: cited
lean: EulerEquations.euler_existence_and_smoothness_R3, EulerEquations.euler_existence_and_smoothness_periodic, EulerEquations.euler_existence_and_smoothness_R2, EulerEquations.euler_existence_and_smoothness_periodic_2D
statement: formalized
---

# Global Regularity of Smooth Solutions to the 3D Incompressible Euler Equations

> This file formalizes the global regularity problem for smooth solutions to the incompressible
> Euler equations in three spatial dimensions:
>
> $$\frac{\partial u}{\partial t} + (u \cdot \nabla) u + \nabla p = 0, \qquad \nabla \cdot u = 0,
> \qquad u(x, 0) = u_0(x).$$
>
> While the definitions are formulated in arbitrary spatial dimension $n$, the central 3D
> problem asks whether every smooth, divergence-free initial velocity field $u_0$ (either
> rapidly decaying with finite kinetic energy on $\mathbb{R}^3$, or 1-periodic on the 3-torus
> $\mathbb{R}^3 / \mathbb{Z}^3$) admits a global smooth solution $(u, p)$ on $[0, \infty)$.
> In two spatial dimensions, the absence of vortex stretching ensures global regularity for
> smooth data (Wolibner 1933, Hölder 1933).
>
> On $\mathbb{R}^3$, OpenAI (September 2026) disproved global smooth finite-energy existence by
> constructing compactly supported, smooth, divergence-free initial data whose unforced 3D Euler
> solution develops a finite-time singularity, with a Lean 4 formalization in
> `openai/NavierStokesAndEuler` (`ComparatorChallenges/Euler.lean`, proof in
> `Euler/Solution.lean`). On the 3-torus
> $\mathbb{R}^3 / \mathbb{Z}^3$, Alpöge, Buckmaster, and Coiculescu (November 2026,
> `arXiv:2611.26772`) claim finite-time blowup for smooth periodic initial data; the periodic
> statement is kept `research open` here pending peer review.
>
> ## References
> - [Wikipedia, List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics#Analysis)
>   and [Formal Conjectures issue #3483](https://github.com/google-deepmind/formal-conjectures/issues/3483)
> - [Wikipedia, Euler equations (fluid dynamics)](https://en.wikipedia.org/wiki/Euler_equations_%28fluid_dynamics%29)
> - [OpenAI (2026), *Finite time blowup for the Euler equation*](https://cdn.openai.com/pdf/315b36cd-ec98-4023-8342-93345194ece1/euler.pdf)
>   and pinned Lean 4 formalization
>   ([`ComparatorChallenges/Euler.lean`](https://github.com/openai/NavierStokesAndEuler/blob/f9e8bc5b38b6e212696e8a30e3e91517af887bbd/ComparatorChallenges/Euler.lean),
>   [`Euler/Solution.lean`](https://github.com/openai/NavierStokesAndEuler/blob/f9e8bc5b38b6e212696e8a30e3e91517af887bbd/Euler/Solution.lean))
> - [Alpöge, Buckmaster, and Coiculescu (2026), *Finite-Time Singularity Formation for the Three-Dimensional Euler Equations*](https://arxiv.org/abs/2611.26772)
> - [Wolibner (1933), *Un théorème sur l'existence du mouvement plan d'un fluide parfait, homogène, incompressible, pendant un temps infiniment long*](https://doi.org/10.1007/BF01474610)
> - [Hölder (1933), *Über die unbeschränkte Fortsetzbarkeit einer stetigen ebenen Bewegung in einer unbegrenzten inkompressiblen Flüssigkeit*](https://doi.org/10.1007/BF01474611)
> - [Beale, Kato, and Majda (1984), *Remarks on the breakdown of smooth solutions for the 3-D Euler equations*](https://doi.org/10.1007/BF01212349)
> - [Majda and Bertozzi (2002), *Vorticity and Incompressible Flow*](https://doi.org/10.1017/CBO9780511613203)
>
> ## Main Theorems
>
> - `euler_existence_and_smoothness_R3`: Disproof of global existence and smoothness on $\mathbb{R}^3$ (solved)
> - `euler_existence_and_smoothness_periodic`: Global existence and smoothness on $\mathbb{R}^3/\mathbb{Z}^3$ (open)
> - `euler_existence_and_smoothness_R2`: Global existence and smoothness on $\mathbb{R}^2$ (solved)
> - `euler_existence_and_smoothness_periodic_2D`: Global existence and smoothness on $\mathbb{R}^2/\mathbb{Z}^2$ (solved)
>
> ## Variable conventions
>
> Matching `FormalConjectures.Millennium.NavierStokes`, we denote the initial velocity by
> `u₀ : ℝ^n → ℝ^n`, the solution velocity by `u : ℝ^n → ℝ → ℝ^n`, and the scalar pressure by
> `p : ℝ^n → ℝ → ℝ`, using the curried argument order `u x t` and `p x t` with position before
> time. Because the equations are posed on the closed time half-line $t \ge 0$, the time
> derivative is encoded using `derivWithin` relative to `Set.Ici 0`.

*Quoted from [FormalConjectures/Wikipedia/EulerEquations.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerEquations.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 3 test statements and 10 API statements, counted here but not shown.

## `EulerEquations.euler_existence_and_smoothness_R3`

Solved: stated here without proof.

> Does every smooth, rapidly-decaying, divergence-free initial velocity field
> $u_0 : \mathbb{R}^3 \to \mathbb{R}^3$ admit a global smooth finite-energy solution
> $(u, p)$ to the 3D incompressible Euler equations on $\mathbb{R}^3 \times [0, \infty)$?
>
> Answer: no. OpenAI (September 2026) constructed compactly supported, smooth, divergence-free
> initial data on $\mathbb{R}^3$ with no global smooth finite-energy solution, with a Lean 4 proof
> of `Euler.euler_breakdown_R3` in
> [`Euler/Solution.lean`](https://github.com/openai/NavierStokesAndEuler/blob/f9e8bc5b38b6e212696e8a30e3e91517af887bbd/Euler/Solution.lean)
> (challenge statement in
> [`ComparatorChallenges/Euler.lean`](https://github.com/openai/NavierStokesAndEuler/blob/f9e8bc5b38b6e212696e8a30e3e91517af887bbd/ComparatorChallenges/Euler.lean),
> accompanying [the Euler paper](https://cdn.openai.com/pdf/315b36cd-ec98-4023-8342-93345194ece1/euler.pdf)).

```lean
theorem euler_existence_and_smoothness_R3 :
    ¬ ∀ u₀ : ℝ³ → ℝ³, InitialVelocityConditionDecay u₀ →
      ∃ u p, EulerExistenceAndSmoothnessRn u₀ u p
```

Category `research solved`; AMS [35 Partial differential equations](../../by-subject/part-02/35-partial-differential-equations/README.md), [76 Fluid mechanics](../../by-subject/part-03/76-fluid-mechanics/README.md). Declared in [FormalConjectures/Wikipedia/EulerEquations.lean, line 353](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerEquations.lean#L353).

## `EulerEquations.euler_existence_and_smoothness_periodic`

Open: stated without proof.

> Does every smooth, 1-periodic, divergence-free initial velocity field
> $u_0 : \mathbb{R}^3 \to \mathbb{R}^3$ admit a global smooth 1-periodic solution
> $(u, p)$ to the 3D incompressible Euler equations on
> $(\mathbb{R}^3 / \mathbb{Z}^3) \times [0, \infty)$?
>
> Alpöge, Buckmaster, and Coiculescu (November 2026,
> [arXiv:2611.26772](https://arxiv.org/abs/2611.26772)) claim finite-time singularity formation
> for unforced smooth periodic 3D Euler initial data; this statement is kept `research open`
> pending peer review.

```lean
theorem euler_existence_and_smoothness_periodic :
    ∀ u₀ : ℝ³ → ℝ³, InitialVelocityConditionPeriodic u₀ →
      ∃ u p, EulerExistenceAndSmoothnessPeriodic u₀ u p
```

Category `research open`; AMS [35 Partial differential equations](../../by-subject/part-02/35-partial-differential-equations/README.md), [76 Fluid mechanics](../../by-subject/part-03/76-fluid-mechanics/README.md). Declared in [FormalConjectures/Wikipedia/EulerEquations.lean, line 368](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerEquations.lean#L368).

## `EulerEquations.euler_existence_and_smoothness_R2`

Solved: stated here without proof.

> Global existence and smoothness for the 2D incompressible Euler equations on $\mathbb{R}^2$.
>
> Unlike the 3D case, vortex stretching is absent in two spatial dimensions and vorticity is
> conserved along particle trajectories. Global existence for 2D incompressible Euler flows was
> first proved by Wolibner (1933) on bounded domains and Hölder (1933) on $\mathbb{R}^2$; see
> Majda and Bertozzi (2002) for the modern $C^\infty$ theory.

```lean
theorem euler_existence_and_smoothness_R2 :
    ∀ u₀ : ℝ² → ℝ², InitialVelocityConditionDecay u₀ →
      ∃ u p, EulerExistenceAndSmoothnessRn u₀ u p
```

Category `research solved`; AMS [35 Partial differential equations](../../by-subject/part-02/35-partial-differential-equations/README.md), [76 Fluid mechanics](../../by-subject/part-03/76-fluid-mechanics/README.md). Declared in [FormalConjectures/Wikipedia/EulerEquations.lean, line 380](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerEquations.lean#L380).

## `EulerEquations.euler_existence_and_smoothness_periodic_2D`

Solved: stated here without proof.

> Global existence and smoothness for the 2D incompressible Euler equations on the 2-torus
> $\mathbb{R}^2 / \mathbb{Z}^2$.
>
> As on $\mathbb{R}^2$, the absence of vortex stretching ensures global smooth 1-periodic
> solutions for all smooth 1-periodic divergence-free initial data (Wolibner 1933, Hölder 1933;
> see also Majda and Bertozzi 2002).

```lean
theorem euler_existence_and_smoothness_periodic_2D :
    ∀ u₀ : ℝ² → ℝ², InitialVelocityConditionPeriodic u₀ →
      ∃ u p, EulerExistenceAndSmoothnessPeriodic u₀ u p
```

Category `research solved`; AMS [35 Partial differential equations](../../by-subject/part-02/35-partial-differential-equations/README.md), [76 Fluid mechanics](../../by-subject/part-03/76-fluid-mechanics/README.md). Declared in [FormalConjectures/Wikipedia/EulerEquations.lean, line 392](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerEquations.lean#L392).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/EulerEquations.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerEquations.lean)
- [Wikipedia, List of unsolved problems in mathematics](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_mathematics#Analysis)
