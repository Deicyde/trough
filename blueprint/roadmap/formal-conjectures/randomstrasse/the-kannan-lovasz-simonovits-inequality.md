---
declaration: theorem
origin: cited
lean: KannanLovaszSimonovits.kannan_lovasz_simonovits
statement: formalized
---

# The Kannan--Lovász--Simonovits inequality

> This file states the Poincaré formulation of Problem 30 for isotropic log-concave
> probability densities, using the locally Lipschitz $L^2$ test class of
> Bizeul–Klartag–Lehec, Theorem 1.1.
> The squared-gradient energy is an extended nonnegative integral and may be infinite.
>
> *References:*
> - [Randomstrasse 101, Problem 30](https://randomstrasse101.math.ethz.ch/posts/KLSConjecture/).
> - [BKL26] Pierre Bizeul, Boaz Klartag and Joseph Lehec,
>   *Presenting a proof of the Kannan-Lovász-Simonovits conjecture*,
>   [arXiv:2610.05474v1](https://arxiv.org/abs/2610.05474v1), Theorem 1.1.
> - The ordinary density and isotropy definitions are adapted from
>   [OpenAI's KLS model](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Analysis/KLS/Model.lean)
>   (Apache-2.0).

*Quoted from [FormalConjectures/Randomstrasse/KLS.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Randomstrasse/KLS.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 5 test statements, counted here but not shown.

## `KannanLovaszSimonovits.kannan_lovasz_simonovits`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000014&version=2](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000014&version=2).

> The Kannan--Lovász--Simonovits inequality: one $C > 0$ bounds the Poincaré inequality
> for every isotropic log-concave probability density on $\mathbb{R}^n$, every $n \geq 1$,
> and every locally Lipschitz $L^2$ function.

```lean
theorem kannan_lovasz_simonovits :
    ∃ C : ℝ, 0 < C ∧ ∀ n : ℕ, 1 ≤ n →
      ∀ ρ : Space n → ℝ, IsLogConcaveDensity ρ → IsIsotropic (densityMeasure ρ) →
        PoincareBound (densityMeasure ρ) C
```

Category `research solved`; AMS [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [52 Convex and discrete geometry](../by-subject/part-02/52-convex-and-discrete-geometry/README.md), [60 Probability theory and stochastic processes](../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Randomstrasse/KLS.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Randomstrasse/KLS.lean#L92).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Randomstrasse/KLS.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Randomstrasse/KLS.lean)
- [Randomstrasse 101, Problem 30](https://randomstrasse101.math.ethz.ch/posts/KLSConjecture/)
