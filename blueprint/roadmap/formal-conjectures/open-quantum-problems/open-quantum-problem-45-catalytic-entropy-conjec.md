---
declaration: theorem
origin: cited
lean: OpenQuantumProblem45.catalytic_entropy, OpenQuantumProblem45.catalytic_entropy.variants.converse
statement: formalized
---

# Open Quantum Problem 45: Catalytic entropy conjecture

> **Problem:** Let $\rho$ and $\rho'$ be states on a finite-dimensional system $S$ with
> $H(\rho') > H(\rho)$ and $\operatorname{rank} \rho' \ge \operatorname{rank} \rho$, where $H$ is the
> von Neumann entropy. Prove or disprove that there exist a state $\sigma$ on a finite-dimensional
> system $C$ (the *catalyst*) and a unitary $U$ on $S \otimes C$ with
>
> $$\operatorname{tr}_C [U (\rho \otimes \sigma) U^\dagger] = \rho', \qquad
> \operatorname{tr}_S [U (\rho \otimes \sigma) U^\dagger] = \sigma.$$
>
> If such $\sigma$ and $U$ exist, the *catalytic transition* $\rho \to \rho'$ is possible.
>
> Boes, Eisert, Gallego, Müller and Wilming [BEGMW19] posed the conjecture. Wilming first proved an
> approximate version, where $\operatorname{tr}_C [U (\rho \otimes \sigma) U^\dagger]$ is only
> $\varepsilon$-close to $\rho'$ [Wi21]. He then proved the exact conjecture [Wi22].
>
> *References:*
> - Open Quantum Problems, Problem 45:
>   <https://oqp.iqoqi.oeaw.ac.at/catalytic-entropy-conjecture>
> - Formal Conjectures issue #3462:
>   <https://github.com/google-deepmind/formal-conjectures/issues/3462>
> - [BEGMW19] P. Boes, J. Eisert, R. Gallego, M. P. Müller and H. Wilming,
>   *Von Neumann entropy from unitarity*, Phys. Rev. Lett. 122, 210402 (2019),
>   [arXiv:1807.08773](https://arxiv.org/abs/1807.08773).
> - [Wi21] H. Wilming, *Entropy and reversible catalysis*, Phys. Rev. Lett. 127, 260402 (2021),
>   [arXiv:2012.05573](https://arxiv.org/abs/2012.05573).
> - [Wi22] H. Wilming, *Correlations in typicality and an affirmative solution to the exact catalytic
>   entropy conjecture*, Quantum 6, 858 (2022),
>   [arXiv:2205.08915](https://arxiv.org/abs/2205.08915).

*Quoted from [FormalConjectures/OpenQuantumProblems/45.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/45.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved. It also has 3 test statements, counted here but not shown.

## `OpenQuantumProblem45.catalytic_entropy`

Solved: stated here without proof.

> **Open Quantum Problem 45, catalytic entropy conjecture.** If $H(\rho') > H(\rho)$ and
> $\operatorname{rank} \rho' \ge \operatorname{rank} \rho$, then the catalytic transition
> $\rho \to \rho'$ is possible. This was proved by Wilming [Wi22].

```lean
theorem catalytic_entropy :
    ∀ (d : ℕ) (ρ ρ' : Matrix (Fin d) (Fin d) ℂ), IsDensityMatrix ρ → IsDensityMatrix ρ' →
      vonNeumannEntropy ρ < vonNeumannEntropy ρ' → ρ.rank ≤ ρ'.rank →
        IsCatalyticTransition ρ ρ'
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/45.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/45.lean#L112).

## `OpenQuantumProblem45.catalytic_entropy.variants.converse`

Solved: stated here without proof.

> The converse [Wi22, Conjecture 1]: if $\rho$ and $\rho'$ are not unitarily equivalent and the
> catalytic transition $\rho \to \rho'$ is possible, then $H(\rho') > H(\rho)$ and
> $\operatorname{rank} \rho' \ge \operatorname{rank} \rho$.

```lean
theorem catalytic_entropy.variants.converse :
    ∀ (d : ℕ) (ρ ρ' : Matrix (Fin d) (Fin d) ℂ), IsDensityMatrix ρ → IsDensityMatrix ρ' →
      (∀ V ∈ Matrix.unitaryGroup (Fin d) ℂ, V * ρ * star V ≠ ρ') →
        IsCatalyticTransition ρ ρ' →
          vonNeumannEntropy ρ < vonNeumannEntropy ρ' ∧ ρ.rank ≤ ρ'.rank
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/45.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/45.lean#L124).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/45.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/45.lean)
- [https://oqp.iqoqi.oeaw.ac.at/catalytic-entropy-conjecture](https://oqp.iqoqi.oeaw.ac.at/catalytic-entropy-conjecture)
