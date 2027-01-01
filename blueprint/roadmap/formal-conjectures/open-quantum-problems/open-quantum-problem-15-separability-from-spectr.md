---
declaration: theorem
origin: cited
lean: OpenQuantumProblem15.IsDensityMatrix.isAbsolutelySeparable_smul_one, OpenQuantumProblem15.separability_from_spectrum, OpenQuantumProblem15.separability_from_spectrum.variants.purity, OpenQuantumProblem15.separability_from_spectrum.variants.two_qubit, OpenQuantumProblem15.separability_from_spectrum.variants.verstraete_audenaert_de_moor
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

*Quoted from [FormalConjectures/OpenQuantumProblems/15.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/15.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 1 open, 3 solved and 1 textbook result. It also has 2 test statements and 4 API statements, counted here but not shown.

## `OpenQuantumProblem15.IsDensityMatrix.isAbsolutelySeparable_smul_one`

Textbook result, proved here.

> A scalar density matrix is absolutely separable.

```lean
theorem IsDensityMatrix.isAbsolutelySeparable_smul_one {c : ℝ}
    (hρ : IsDensityMatrix (c • (1 : Matrix (n × m) (n × m) ℂ))) :
    IsAbsolutelySeparable (c • (1 : Matrix (n × m) (n × m) ℂ))
```

Category `textbook`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/15.lean, line 171](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/15.lean#L171).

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

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/15.lean, line 191](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/15.lean#L191).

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

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/15.lean, line 203](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/15.lean#L203).

## `OpenQuantumProblem15.separability_from_spectrum.variants.two_qubit`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000036](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000036).

> Positive resolution of **Open Quantum Problem 15** on $\mathbb{C}^2 \otimes \mathbb{C}^2$
> ([VADD01, Theorem 1]; [Jo13, Theorem 1] for $M = 2$): every two-qubit density matrix that is
> absolutely PPT is absolutely separable.

```lean
theorem separability_from_spectrum.variants.two_qubit
    (ρ : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ) (hρ : IsDensityMatrix ρ)
    (h : IsAbsolutelyPPT ρ) : IsAbsolutelySeparable ρ
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/15.lean, line 215](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/15.lean#L215).

## `OpenQuantumProblem15.separability_from_spectrum.variants.verstraete_audenaert_de_moor`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000036](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000036).

> Verstraete, Audenaert, De Bie and De Moor [VADD01, Theorem 1]: a two-qubit density matrix $\rho$
> with ordered spectrum $\mu_1 \ge \mu_2 \ge \mu_3 \ge \mu_4 \ge 0$ ($\sum_i \mu_i = 1$) is
> absolutely separable if and only if $\mu_1 \le \mu_3 + 2\sqrt{\mu_2 \mu_4}$.

```lean
theorem separability_from_spectrum.variants.verstraete_audenaert_de_moor
    (ρ : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ)
    (μ₁ μ₂ μ₃ μ₄ : ℝ)
    (h4 : 0 ≤ μ₄) (h34 : μ₄ ≤ μ₃) (h23 : μ₃ ≤ μ₂) (h12 : μ₂ ≤ μ₁)
    (htr : μ₁ + μ₂ + μ₃ + μ₄ = 1)
    (hspec : ∃ V ∈ Matrix.unitaryGroup (Fin 2 × Fin 2) ℂ,
      ρ = V * Matrix.diagonal (fun p : Fin 2 × Fin 2 =>
        ((if p = (0, 0) then μ₁ else if p = (0, 1) then μ₂
          else if p = (1, 0) then μ₃ else μ₄ : ℝ) : ℂ)) * star V) :
    IsAbsolutelySeparable ρ ↔ μ₁ ≤ μ₃ + 2 * Real.sqrt (μ₂ * μ₄)
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/15.lean, line 227](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/15.lean#L227).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/15.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/15.lean)
- [https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)
