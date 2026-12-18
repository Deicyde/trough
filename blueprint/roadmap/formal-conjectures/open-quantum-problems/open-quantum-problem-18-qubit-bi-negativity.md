---
declaration: theorem
origin: cited
lean: OpenQuantumProblem18.qubit_binegativity
statement: formalized
---

# Open Quantum Problem 18: Qubit bi-negativity

> **Problem:** Prove that $\lvert \sigma^{T_2} \rvert^{T_2} \succeq 0$ for every two-qubit state
> $\sigma$. Here $T_2$ is the partial transpose on the second qubit and $\lvert X \rvert$ is the
> operator absolute value. The operator $\lvert \sigma^{T_2} \rvert^{T_2}$ is the *bi-negativity* of
> $\sigma$.
>
> Audenaert, De Moor, Vollbrecht and Werner [ADVW02] introduced the problem. Ishizaka [Is04] solved
> it: the bi-negativity of every two-qubit state is positive semidefinite.
>
> *References:*
> - Open Quantum Problems, Problem 18: <https://oqp.iqoqi.oeaw.ac.at/qubit-bi-negativity>
> - Formal Conjectures issue #3433:
>   <https://github.com/google-deepmind/formal-conjectures/issues/3433>
> - [ADVW02] K. Audenaert, B. De Moor, K. G. H. Vollbrecht and R. F. Werner,
>   *Asymptotic relative entropy of entanglement for orthogonally invariant states*,
>   Phys. Rev. A 66, 032310 (2002), [arXiv:quant-ph/0204143](https://arxiv.org/abs/quant-ph/0204143).
> - [Is04] S. Ishizaka, *Binegativity and geometry of entangled states in two qubits*,
>   Phys. Rev. A 69, 020301(R) (2004), [arXiv:quant-ph/0308056](https://arxiv.org/abs/quant-ph/0308056).

*Quoted from [FormalConjectures/OpenQuantumProblems/18.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/18.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 2 test statements, counted here but not shown.

## `OpenQuantumProblem18.qubit_binegativity`

Solved: stated here without proof.

> **Open Quantum Problem 18.** For every two-qubit state $\sigma$, the bi-negativity
> $\lvert \sigma^{T_2} \rvert^{T_2}$ is positive semidefinite. This was proved by Ishizaka [Is04].
>
> The absolute value $\lvert X \rvert$ of the Hermitian matrix $X = \sigma^{T_2}$ is given by the
> functional calculus for $x \mapsto \lvert x \rvert$. It equals $\sqrt{X^\dagger X}$.

```lean
theorem qubit_binegativity :
    ∀ σ : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ, IsDensityMatrix σ →
      (partialTranspose (cfc (fun x : ℝ => |x|) (partialTranspose σ))).PosSemidef
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/18.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/18.lean#L82).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/18.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/18.lean)
- [https://oqp.iqoqi.oeaw.ac.at/qubit-bi-negativity](https://oqp.iqoqi.oeaw.ac.at/qubit-bi-negativity)
