---
declaration: theorem
origin: cited
lean: OpenQuantumProblem15.IsDensityMatrix.isAbsolutelySeparable_smul_one, OpenQuantumProblem15.separability_from_spectrum, OpenQuantumProblem15.separability_from_spectrum.variants.purity
statement: formalized
---

# Open Quantum Problem 15: Separability from spectrum

> **Problem:** For which spectra $\lambda$ is every state $\rho$ on $\mathbb{C}^N \otimes \mathbb{C}^M$
> with spectrum $\lambda$ separable?
>
> A state $\rho$ is *absolutely separable*, or *separable from spectrum*, if $U \rho U^\dagger$ is
> separable for every unitary $U$ [KZ01]. This depends only on the spectrum of $\rho$, so the problem
> asks for a characterization of the absolutely separable spectra.
>
> A separable state has a positive partial transpose (PPT). A state $\rho$ is *absolutely PPT* if
> $U \rho U^\dagger$ is PPT for every unitary $U$. Hildebrand [Hi07] characterized the absolutely PPT
> spectra by linear matrix inequalities. The problem page names the open question whether absolute
> separability is equivalent to absolute PPT [AJR15]. We state this question as
> `separability_from_spectrum`. The converse implication holds: see
> `IsAbsolutelySeparable.isAbsolutelyPPT`.
>
> Known cases:
> - Johnston [Jo13, Theorem 1] answered the question positively on $\mathbb{C}^2 \otimes
>   \mathbb{C}^M$. There a state with eigenvalues $\lambda_1 \ge \dots \ge \lambda_{2M} \ge 0$ is
>   absolutely separable if and only if
>   $\lambda_1 \le \lambda_{2M-1} + 2\sqrt{\lambda_{2M-2}\lambda_{2M}}$. For $M = 2$ this is the
>   two-qubit criterion of Verstraete, Audenaert, De Bie and De Moor [VADD01, Theorem 1].
> - Gurvits and Barnum [GB02, Corollary 3] showed that every state on
>   $\mathbb{C}^N \otimes \mathbb{C}^M$ with purity $\operatorname{tr} \rho^2 \le 1/(NM - 1)$ is
>   separable. The purity is unitarily invariant, so such a state is absolutely separable. We
>   state this as `separability_from_spectrum.variants.purity`.
>
> *References:*
> - Open Quantum Problems, Problem 15:
>   <https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum>
> - Formal Conjectures issue #3421:
>   <https://github.com/google-deepmind/formal-conjectures/issues/3421>
> - [KZ01] M. Kuś and K. Życzkowski, *Geometry of entangled states*,
>   Phys. Rev. A 63, 032307 (2001), [arXiv:quant-ph/0006068](https://arxiv.org/abs/quant-ph/0006068).
> - [VADD01] F. Verstraete, K. Audenaert, T. De Bie and B. De Moor,
>   *Maximally entangled mixed states of two qubits*, Phys. Rev. A 64, 012316 (2001),
>   [arXiv:quant-ph/0011110](https://arxiv.org/abs/quant-ph/0011110).
> - [GB02] L. Gurvits and H. Barnum,
>   *Largest separable balls around the maximally mixed bipartite quantum state*,
>   Phys. Rev. A 66, 062311 (2002), [arXiv:quant-ph/0204159](https://arxiv.org/abs/quant-ph/0204159).
> - [Hi07] R. Hildebrand, *Positive partial transpose from spectra*, Phys. Rev. A 76, 052325 (2007),
>   [arXiv:quant-ph/0502170](https://arxiv.org/abs/quant-ph/0502170).
> - [Jo13] N. Johnston, *Separability from spectrum for qubit-qudit states*,
>   Phys. Rev. A 88, 062330 (2013), [arXiv:1309.2006](https://arxiv.org/abs/1309.2006).
> - [AJR15] S. Arunachalam, N. Johnston and V. Russo,
>   *Is absolute separability determined by the partial transpose?*,
>   Quantum Inf. Comput. 15, 0694–0720 (2015), [arXiv:1405.5853](https://arxiv.org/abs/1405.5853).

*Quoted from [FormalConjectures/OpenQuantumProblems/15.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/15.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open, 1 solved and 1 textbook result. It also has 2 test statements and 4 API statements, counted here but not shown.

## `OpenQuantumProblem15.IsDensityMatrix.isAbsolutelySeparable_smul_one`

Textbook result, proved here.

> A scalar density matrix is absolutely separable.

```lean
theorem IsDensityMatrix.isAbsolutelySeparable_smul_one {c : ℝ}
    (hρ : IsDensityMatrix (c • (1 : Matrix (n × m) (n × m) ℂ))) :
    IsAbsolutelySeparable (c • (1 : Matrix (n × m) (n × m) ℂ))
```

Category `textbook`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/15.lean, line 176](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/15.lean#L176).

## `OpenQuantumProblem15.separability_from_spectrum`

Open: stated without proof.

> **Open Quantum Problem 15, absolute PPT versus absolute separability.** Is every absolutely PPT
> state on $\mathbb{C}^N \otimes \mathbb{C}^M$ absolutely separable?
>
> A positive answer would reduce the characterization of absolutely separable spectra to Hildebrand's
> characterization of absolutely PPT spectra [Hi07]. See [AJR15].

```lean
theorem separability_from_spectrum :
    ∀ (N M : ℕ) (ρ : Matrix (Fin N × Fin M) (Fin N × Fin M) ℂ), IsDensityMatrix ρ →
      IsAbsolutelyPPT ρ → IsAbsolutelySeparable ρ
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/15.lean, line 196](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/15.lean#L196).

## `OpenQuantumProblem15.separability_from_spectrum.variants.purity`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000017&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000017&version=1).

> Gurvits and Barnum [GB02, Corollary 3]: a state on $\mathbb{C}^N \otimes \mathbb{C}^M$ with purity
> $\operatorname{tr} \rho^2 \le 1/(NM - 1)$ is separable. The purity is unitarily invariant, so such a
> state is absolutely separable.

```lean
theorem separability_from_spectrum.variants.purity (N M : ℕ)
    (ρ : Matrix (Fin N × Fin M) (Fin N × Fin M) ℂ) (hρ : IsDensityMatrix ρ)
    (h : (ρ * ρ).trace.re ≤ 1 / ((N : ℝ) * M - 1)) : IsAbsolutelySeparable ρ
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/15.lean, line 208](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/15.lean#L208).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/15.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OpenQuantumProblems/15.lean)
- [https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)
