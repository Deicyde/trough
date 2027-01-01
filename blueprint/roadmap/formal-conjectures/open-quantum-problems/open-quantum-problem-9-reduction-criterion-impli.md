---
declaration: theorem
origin: cited
lean: OpenQuantumProblem9.reduction_criterion_implies_majorization
statement: formalized
---

# Open Quantum Problem 9: Reduction criterion implies majorization?

> **Problem:** Let $\rho_{AB}$ be a bipartite density matrix on $\mathbb{C}^{d_A} \otimes
> \mathbb{C}^{d_B}$ with reduced states $\rho_A = \mathrm{tr}_B(\rho_{AB})$ and
> $\rho_B = \mathrm{tr}_A(\rho_{AB})$. Does the **reduction criterion**
>
> $$\rho_A \otimes I_B - \rho_{AB} \succeq 0 \quad \text{and} \quad I_A \otimes \rho_B - \rho_{AB} \succeq 0$$
>
> imply the **majorization criterion**
>
> $$\lambda(\rho_{AB}) \prec \lambda(\rho_A) \quad \text{and} \quad \lambda(\rho_{AB}) \prec \lambda(\rho_B)$$
>
> (where the shorter eigenvalue vectors are padded with zeros to length $d_A d_B$)?
>
> By the Hardy–Littlewood–Pólya theorem, majorization $p \prec q$ holds if and only if
> $p = D q$ for some doubly stochastic matrix $D$. Since this characterization is invariant
> under permutations of coordinates, it does not depend on the ordering of eigenvalues or
> on the placement of the zero-padding entries.
>
> Hiroshima [Hi03] solved this problem affirmatively: every bipartite density matrix
> satisfying the reduction criterion satisfies the majorization criterion.
>
> *References:*
> - Open Quantum Problems, Problem 9:
>   <https://oqp.iqoqi.oeaw.ac.at/reduction-criterion-implies-majorization>
> - Solved Quantum Problems list:
>   <https://oqp.iqoqi.oeaw.ac.at/solved-quantum-problems>
> - Formal Conjectures issue #3415:
>   <https://github.com/google-deepmind/formal-conjectures/issues/3415>
> - O. Krüger and R. F. Werner,
>   *Some Open Problems in Quantum Information Theory*,
>   [arXiv:quant-ph/0504166](https://arxiv.org/abs/quant-ph/0504166) (2005).
> - M. Horodecki and P. Horodecki,
>   *Reduction criterion of separability and limits for a class of distillation protocols*,
>   Phys. Rev. A 59, 4206 (1999),
>   [arXiv:quant-ph/9708015](https://arxiv.org/abs/quant-ph/9708015).
> - M. A. Nielsen and J. Kempe,
>   *Separable States Are More Disordered Globally than Locally*,
>   Phys. Rev. Lett. 86, 5184 (2001),
>   [arXiv:quant-ph/0011117](https://arxiv.org/abs/quant-ph/0011117).
> - [Hi03] T. Hiroshima,
>   *Majorization criterion for distillability of a bipartite quantum state*,
>   Phys. Rev. Lett. 91, 057902 (2003),
>   [arXiv:quant-ph/0303057](https://arxiv.org/abs/quant-ph/0303057).

*Quoted from [FormalConjectures/OpenQuantumProblems/9.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/9.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 4 test statements, counted here but not shown.

## `OpenQuantumProblem9.reduction_criterion_implies_majorization`

Solved: stated here without proof.

> **Open Quantum Problem 9 (Hiroshima [Hi03]).**
> Does every finite-dimensional bipartite density matrix $\rho_{AB}$ that satisfies the reduction
> criterion $\rho_A \otimes I_B - \rho_{AB} \succeq 0$ and $I_A \otimes \rho_B - \rho_{AB} \succeq 0$
> also satisfy the majorization criterion $\lambda(\rho_{AB}) \prec \lambda(\rho_A)$ and
> $\lambda(\rho_{AB}) \prec \lambda(\rho_B)$? Yes; proved by Hiroshima [Hi03].

```lean
theorem reduction_criterion_implies_majorization :
    ∀ {dA dB : ℕ} [NeZero dA] [NeZero dB]
      (ρ : Matrix (Fin dA × Fin dB) (Fin dA × Fin dB) ℂ),
      IsDensityMatrix ρ → SatisfiesReductionCriterion ρ →
      ∀ (hρ : ρ.IsHermitian), SatisfiesMajorizationCriterion ρ hρ
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/9.lean, line 145](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/9.lean#L145).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/9.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/9.lean)
- [https://oqp.iqoqi.oeaw.ac.at/reduction-criterion-implies-majorization](https://oqp.iqoqi.oeaw.ac.at/reduction-criterion-implies-majorization)
