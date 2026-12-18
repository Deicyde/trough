---
declaration: theorem
origin: cited
lean: OpenQuantumProblem4.catalytic_majorization_positive, OpenQuantumProblem4.catalytic_majorization, OpenQuantumProblem4.catalytic_majorization.variants.approximate, OpenQuantumProblem4.catalytic_majorization.variants.approximate_majorizing
statement: formalized
---

# Open Quantum Problem 4: Catalytic majorization

> **Problem:** Give an efficient criterion deciding when a bipartite pure state transformation
> that is impossible under LOCC becomes possible in the presence of a *catalyst* state that is
> returned unchanged.
>
> By Nielsen's theorem, LOCC convertibility between bipartite pure states is governed by
> majorization of their vectors of Schmidt eigenvalues. Allowing a catalyst corresponds to
> **catalytic majorization** (also called **trumping**): given finite probability vectors $p$ and $q$,
> there exists a finite probability vector $r$ such that
>
> $$p \otimes r \prec q \otimes r.$$
>
> By the Hardy–Littlewood–Pólya theorem, majorization $p \prec q$ holds if and only if $p = D q$
> for some doubly stochastic matrix $D$. Using Mathlib's `doublyStochastic`, we formalize
> majorization and catalytic majorization directly in terms of doubly stochastic matrices.
>
> The problem was solved independently by Turgut (2007) and Klimesh (2007), who characterized
> catalytic majorization by an explicit one-parameter family of additive strictly Schur-convex
> functions $f_r$ ($r \in \mathbb{R}$) closely related to the Rényi entropies and the Burg entropy.
>
> *References:*
> - Open Quantum Problems, Problem 4:
>   <https://oqp.iqoqi.oeaw.ac.at/catalytic-majorization>
> - Solved Quantum Problems list:
>   <https://oqp.iqoqi.oeaw.ac.at/solved-quantum-problems>
> - Formal Conjectures issue #3404:
>   <https://github.com/google-deepmind/formal-conjectures/issues/3404>
> - O. Krüger and R. F. Werner,
>   *Some Open Problems in Quantum Information Theory*,
>   [arXiv:quant-ph/0504166](https://arxiv.org/abs/quant-ph/0504166) (2005).
> - M. A. Nielsen,
>   *Conditions for a class of entanglement transformations*,
>   Phys. Rev. Lett. 83, 436–439 (1999),
>   [arXiv:quant-ph/9811053](https://arxiv.org/abs/quant-ph/9811053).
> - D. Jonathan and M. B. Plenio,
>   *Entanglement-assisted local manipulation of pure quantum states*,
>   Phys. Rev. Lett. 83, 3566–3569 (1999),
>   [arXiv:quant-ph/9905071](https://arxiv.org/abs/quant-ph/9905071).
> - S. Turgut,
>   *Catalytic transformations for bipartite pure states*,
>   J. Phys. A: Math. Theor. 40, 12185–12212 (2007),
>   [arXiv:0707.0444](https://arxiv.org/abs/0707.0444).
> - M. Klimesh,
>   *Inequalities that Collectively Completely Characterize the Catalytic Majorization Relation*,
>   [arXiv:0709.3680](https://arxiv.org/abs/0709.3680) (2007).
> - F. G. S. L. Brandão, M. Horodecki, N. H. Y. Ng, J. Oppenheim, and S. Wehner,
>   *The second laws of quantum thermodynamics*,
>   Proc. Natl. Acad. Sci. USA 112, 3275–3279 (2015),
>   [arXiv:1305.5278](https://arxiv.org/abs/1305.5278).

*Quoted from [FormalConjectures/OpenQuantumProblems/4.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/4.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 4 solved. It also has 2 test statements and 8 API statements, counted here but not shown.

## `OpenQuantumProblem4.catalytic_majorization_positive`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000038](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000038).

> **Open Quantum Problem #4 (Catalytic majorization — strictly positive case):**
> Let $p, q \in \mathbb{R}^d$ be strictly positive probability vectors that are not permutations of
> each other. Then $p$ is catalytically majorized by $q$ (i.e. there exists a finite probability
> vector $r$ with $p \otimes r \prec q \otimes r$) if and only if $f_r(p) < f_r(q)$ for every
> $r \in \mathbb{R}$, where $f_r$ is Klimesh's one-parameter family of Rényi/Burg functionals.
>
> Proved independently by Turgut ([arXiv:0707.0444](https://arxiv.org/abs/0707.0444)) and
> Klimesh ([arXiv:0709.3680](https://arxiv.org/abs/0709.3680), Theorem 2).

```lean
theorem catalytic_majorization_positive {d : ℕ} {p q : Fin d → ℝ}
    (hp : IsProbabilityVector p) (hq : IsProbabilityVector q)
    (hp_pos : ∀ i, 0 < p i) (hq_pos : ∀ i, 0 < q i)
    (hneq : ¬ IsPermEquivalent p q) :
    CatalyticallyMajorized p q ↔ ∀ r : ℝ, klimeshFn r p < klimeshFn r q
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/4.lean, line 240](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/4.lean#L240).

## `OpenQuantumProblem4.catalytic_majorization`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000038](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000038).

> **Open Quantum Problem #4 (Catalytic majorization — full Klimesh Theorem 2):**
> Let $p, q \in \mathbb{R}^d$ be probability vectors that do not both contain a zero entry and are
> not permutations of each other. Then $p$ is catalytically majorized by $q$ if and only if
> $f_r(p) < f_r(q)$ in $\overline{\mathbb{R}}$ for every $r \in \mathbb{R}$.
>
> Proved by Klimesh ([arXiv:0709.3680](https://arxiv.org/abs/0709.3680), Theorem 2) and
> Turgut ([arXiv:0707.0444](https://arxiv.org/abs/0707.0444)).

```lean
theorem catalytic_majorization {d : ℕ} {p q : Fin d → ℝ}
    (hp : IsProbabilityVector p) (hq : IsProbabilityVector q)
    (hzero : ¬ ((∃ i, p i = 0) ∧ (∃ i, q i = 0)))
    (hneq : ¬ IsPermEquivalent p q) :
    CatalyticallyMajorized p q ↔ ∀ r : ℝ, klimeshFnEReal r p < klimeshFnEReal r q
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/4.lean, line 258](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/4.lean#L258).

## `OpenQuantumProblem4.catalytic_majorization.variants.approximate`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000038](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000038).

> **Approximate catalytic majorization (Brandão et al., 2015, Appendix B, Proposition 5):**
> For arbitrary probability vectors $p, q \in \mathbb{R}^d$ (allowing zero entries in either or both
> vectors), $p$ can be approximated arbitrarily closely in $\ell^1$ by probability vectors $p'$ that
> are catalytically majorized by $q$ (that is, $q \otimes r \succ p' \otimes r$ in the doubly
> stochastic direction) if and only if $f_r(p) \le f_r(q)$ in $\overline{\mathbb{R}}$ for every
> $r \in \mathbb{R}$.
>
> Proved by Brandão, Horodecki, Ng, Oppenheim, and Wehner
> ([arXiv:1305.5278](https://arxiv.org/abs/1305.5278), Appendix B, Proposition 5).

```lean
theorem catalytic_majorization.variants.approximate {d : ℕ} {p q : Fin d → ℝ}
    (hp : IsProbabilityVector p) (hq : IsProbabilityVector q) :
    (∀ ε : ℝ, 0 < ε → ∃ p' : Fin d → ℝ, IsProbabilityVector p' ∧
      (∑ i, |p' i - p i|) < ε ∧ CatalyticallyMajorized p' q) ↔
      ∀ r : ℝ, klimeshFnEReal r p ≤ klimeshFnEReal r q
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/4.lean, line 278](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/4.lean#L278).

## `OpenQuantumProblem4.catalytic_majorization.variants.approximate_majorizing`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000038](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000038).

> **Approximate catalytic majorization (approximating the majorizing vector):**
> Let $p, q \in \mathbb{R}^d$ be probability vectors that do not both contain a zero entry.
> Then $p$ is catalytically majorized by arbitrarily close $\ell^1$-approximations $q'$ of $q$
> if and only if $f_r(p) \le f_r(q)$ in $\overline{\mathbb{R}}$ for every $r \in \mathbb{R}$.
>
> The hypothesis that $p$ and $q$ do not both contain a zero entry excludes the case where both
> vectors share the same positive number of zero entries, where $f_r(p) = f_r(q) = \infty$ for all
> $r \le 0$ even if the positive-support subvectors fail $f_r(p_0) \le f_r(q_0)$ for some $r < 0$.

```lean
theorem catalytic_majorization.variants.approximate_majorizing {d : ℕ} {p q : Fin d → ℝ}
    (hp : IsProbabilityVector p) (hq : IsProbabilityVector q)
    (hzero : ¬ ((∃ i, p i = 0) ∧ (∃ i, q i = 0))) :
    (∀ ε : ℝ, 0 < ε → ∃ q' : Fin d → ℝ, IsProbabilityVector q' ∧
      (∑ i, |q' i - q i|) < ε ∧ CatalyticallyMajorized p q') ↔
      ∀ r : ℝ, klimeshFnEReal r p ≤ klimeshFnEReal r q
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/4.lean, line 297](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/4.lean#L297).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/4.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/4.lean)
- [https://oqp.iqoqi.oeaw.ac.at/catalytic-majorization](https://oqp.iqoqi.oeaw.ac.at/catalytic-majorization)
