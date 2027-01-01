---
declaration: theorem
origin: cited
lean: OpenQuantumProblem6.is_every_nice_error_basis_shift_and_multiply, OpenQuantumProblem6.exists_non_monomial_nice_error_basis
statement: formalized
---

# Open Quantum Problem 6: Nice error bases

> **Problem:** A *unitary error basis* on $\mathbb{C}^d$ is a family of $d^2$ unitary $d \times d$
> matrices that are pairwise orthogonal under the Hilbert–Schmidt inner product
> $\mathrm{tr}(U_i^\dagger U_j) = d\,\delta_{ij}$. A *nice error basis* (Knill [Kn96]) is a unitary
> error basis $\{U_g\}_{g \in G}$ indexed by a finite group $G$ of order $d^2$ such that $U_1 = I$
> and $U_g U_h = \omega(g, h)\, U_{gh}$ for unit-modulus phases $\omega(g, h) \in \mathbb{C}$.
>
> Is every nice error basis equivalent (as a unitary error basis, i.e., up to left and right
> unitary multiplication, unit-modulus scalar factors, and relabeling) to a *shift-and-multiply*
> basis? A shift-and-multiply basis (Werner [We01]) is built from a Latin square of permutation
> matrices and a family of complex Hadamard matrices. Every shift-and-multiply basis consists of
> *monomial* matrices (each having exactly one nonzero entry in each row and column), though the
> converse fails in general.
>
> Klappenecker and Rötteler [KR03] solved this problem negatively: there exist nice error bases
> that are not equivalent to any shift-and-multiply basis (and in fact are not even unitarily
> conjugable to monomial matrices).
>
> *References:*
> - Open Quantum Problems, Problem 6:
>   <https://oqp.iqoqi.oeaw.ac.at/nice-error-bases>
> - Solved Quantum Problems list:
>   <https://oqp.iqoqi.oeaw.ac.at/solved-quantum-problems>
> - Formal Conjectures issue #3412:
>   <https://github.com/google-deepmind/formal-conjectures/issues/3412>
> - O. Krüger and R. F. Werner,
>   *Some Open Problems in Quantum Information Theory*,
>   [arXiv:quant-ph/0504166](https://arxiv.org/abs/quant-ph/0504166) (2005).
> - [Kn96] E. Knill,
>   *Group Representations, Error Bases and Quantum Codes*,
>   [arXiv:quant-ph/9608049](https://arxiv.org/abs/quant-ph/9608049) (1996).
> - [We01] R. F. Werner,
>   *All Teleportation and Dense Coding Schemes*,
>   J. Phys. A: Math. Gen. 34, 7081 (2001),
>   [arXiv:quant-ph/0003070](https://arxiv.org/abs/quant-ph/0003070).
> - A. Klappenecker and M. Rötteler,
>   *Beyond Stabilizer Codes I: Nice Error Bases*,
>   IEEE Trans. Inform. Theory 48, 2392–2395 (2002),
>   [arXiv:quant-ph/0010082](https://arxiv.org/abs/quant-ph/0010082).
> - [KR03] A. Klappenecker and M. Rötteler,
>   *On the Monomiality of Nice Error Bases*,
>   IEEE Trans. Inform. Theory 51, 1084–1089 (2005),
>   [arXiv:quant-ph/0301078](https://arxiv.org/abs/quant-ph/0301078).

*Quoted from [FormalConjectures/OpenQuantumProblems/6.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/6.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved. It also has 6 test statements and 12 API statements, counted here but not shown.

## `OpenQuantumProblem6.is_every_nice_error_basis_shift_and_multiply`

Solved: stated here without proof.

> **Open Quantum Problem 6 (Schlingemann–Werner; solved negatively by Klappenecker–Rötteler [KR03]).**
> Is every nice error basis equivalent (as a unitary error basis) to a shift-and-multiply basis?
>
> No. Klappenecker and Rötteler [KR03] constructed nice error bases that are not UEB-equivalent to
> any shift-and-multiply basis.

```lean
theorem is_every_nice_error_basis_shift_and_multiply :
    ¬ ∀ (d : ℕ), 0 < d →
      ∀ (G : Type) [Group G] [Fintype G] [DecidableEq G]
        (U : G → Matrix.unitaryGroup (Fin d) ℂ),
        IsNiceErrorBasis U → IsShiftAndMultiplyBasis U
```

Category `research solved`; AMS [20 Group theory and generalizations](../by-subject/part-01/20-group-theory-and-generalizations/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/6.lean, line 497](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/6.lean#L497).

## `OpenQuantumProblem6.exists_non_monomial_nice_error_basis`

Solved: stated here without proof.

> **Klappenecker–Rötteler non-monomiality theorem ([KR03]).**
> There exist a positive dimension $d$, a finite index group $G$ of order $d^2$, and a nice error
> basis $U : G \to U(d)$ that is not simultaneously unitarily conjugable to monomial matrices.
> Because any nice error basis equivalent to a shift-and-multiply basis is monomial, this gives a
> strictly stronger result than the negative answer to `is_every_nice_error_basis_shift_and_multiply`.

```lean
theorem exists_non_monomial_nice_error_basis :
    ∃ (d : ℕ) (_ : 0 < d) (G : Type) (_ : Group G) (_ : Fintype G) (_ : DecidableEq G)
      (U : G → Matrix.unitaryGroup (Fin d) ℂ),
      IsNiceErrorBasis U ∧ ¬ IsMonomialBasis U
```

Category `research solved`; AMS [20 Group theory and generalizations](../by-subject/part-01/20-group-theory-and-generalizations/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/6.lean, line 512](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/6.lean#L512).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/6.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/6.lean)
- [https://oqp.iqoqi.oeaw.ac.at/nice-error-bases](https://oqp.iqoqi.oeaw.ac.at/nice-error-bases)
