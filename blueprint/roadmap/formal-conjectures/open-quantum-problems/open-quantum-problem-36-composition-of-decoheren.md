---
declaration: theorem
origin: cited
lean: OpenQuantumProblem36.oqp_36, OpenQuantumProblem36.oqp_36.variants.weak_decoherence
statement: formalized
---

# Open Quantum Problem 36: Composition of decoherence functionals

> A *joint measurement framework* has finitely many experiments $x = 1, \dots, m$, experiment $x$
> having a finite set of outcomes $A_x$; a *history* is a choice of outcome for every experiment,
> $\Omega = A_1 \times \dots \times A_m$. A *decoherence functional* is a matrix $D$ on
> $\mathbb{C}^\Omega$ that is Hermitian, weakly positive ($\langle A|D|A\rangle \ge 0$ for every
> event $A \subseteq \Omega$, where $|A\rangle = \sum_{a \in A} |a\rangle$), normalised
> ($\langle \Omega|D|\Omega\rangle = 1$) and decoheres on the partition of $\Omega$ by the outcome
> of each experiment $x$: $\langle A_{x,a}|D|A_{x,a'}\rangle = 0$ for $a \ne a'$, where $A_{x,a}$
> is the event that experiment $x$ gives $a$. The problem page requires decoherence on every
> partition of $\Omega$ that a feasible experiment can determine. Only the partitions by a single
> experiment's outcome are required here. This admits more candidates $D$, so the negative answer
> below is stronger. Independent systems compose by the tensor product $D_1 \otimes D_2$. Weak
> positivity is not preserved by tensor products, while strong positivity ($D \ge 0$) is.
>
> **Problem:** Find a joint measurement framework and a decoherence functional $D$ with
> $D \not\ge 0$ such that $D^{\otimes n}$ is weakly positive for every $n$.
>
> The problem page states this equivalently as: find a set of decoherence functionals, closed under
> tensor products, that contains an element that is not strongly positive. Only the tensor-power
> form is stated here.
>
> **Answer: there is none.** By the contrapositive of Dowker and Wilkes (2022, Lemma 12), read in
> matrix form for a finite system, if every tensor power of a normalised Hermitian matrix $D$ is
> weakly positive, then $D$ is positive semidefinite or all its entries are real and non-negative.
> Boës and Navascués (2017, end of Section III) observe that a decoherence functional with real
> non-negative entries is diagonal, because it decoheres on the partition by each experiment's
> outcome, so it is positive semidefinite. Together these give `oqp_36`. Neither paper states this
> answer to the problem, and the Open Quantum Problems site still lists Problem 36 as open; the
> combination is proved in Lean in the Palomar entry cited in the `formal_proof` attributes below.
>
> The same holds under the weak decoherence axiom of quantum measure theory, as Boës and Navascués
> state it (Section II, eq. (1)), where only the real part of each cross term has to vanish
> (`oqp_36.variants.weak_decoherence`). Boës and Navascués themselves adopt the strong form.
> "Every $n$" matters: a decoherence functional can compose with finitely many copies of itself
> without being strongly positive (Boës and Navascués, Lemma 2).
>
> *References:*
> - Open Quantum Problems, Problem 36:
>   <https://oqp.iqoqi.oeaw.ac.at/composition-of-decoherence-functionals>
> - Formal Conjectures issue #3453:
>   <https://github.com/google-deepmind/formal-conjectures/issues/3453>
> - P. Boës and M. Navascués,
>   *Composing decoherence functionals*,
>   Phys. Rev. A 95, 022114 (2017),
>   [arXiv:1609.09723](https://arxiv.org/abs/1609.09723).
> - F. Dowker and H. Wilkes,
>   *An argument for strong positivity of the decoherence functional in the path integral
>   approach to the foundations of quantum theory*,
>   AVS Quantum Science 4, 012601 (2022),
>   [arXiv:2011.06120](https://arxiv.org/abs/2011.06120).

*Quoted from [FormalConjectures/OpenQuantumProblems/36.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/OpenQuantumProblems/36.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved. It also has 12 test statements and 1 API statement, counted here but not shown.

## `OpenQuantumProblem36.oqp_36`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000053](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000053).

> **Open Quantum Problem 36.** Is there a joint measurement framework and a decoherence
> functional $D$ on it such that $D$ is not strongly positive ($D \not\ge 0$) while $D^{\otimes n}$
> is weakly positive for every $n$? No (Dowker and Wilkes 2022, Lemma 12, with Boës and Navascués
> 2017, Section III).

```lean
theorem oqp_36 : ¬ ∃ (m : ℕ) (d : Fin m → ℕ) (D : Matrix (History m d) (History m d) ℂ),
    IsDecoherenceFunctional D ∧ ¬ D.PosSemidef ∧ ∀ n, WeaklyPositive (tensorPow D n)
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/36.lean, line 140](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/OpenQuantumProblems/36.lean#L140).

## `OpenQuantumProblem36.oqp_36.variants.weak_decoherence`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000053](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000053).

> The same negative answer under the weak decoherence axiom of quantum measure theory, where
> only the real part of each cross term $\langle A_{x,a}|D|A_{x,a'}\rangle$ has to vanish.

```lean
theorem oqp_36.variants.weak_decoherence :
    ¬ ∃ (m : ℕ) (d : Fin m → ℕ) (D : Matrix (History m d) (History m d) ℂ),
      IsWeakDecoherenceFunctional D ∧ ¬ D.PosSemidef ∧ ∀ n, WeaklyPositive (tensorPow D n)
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/36.lean, line 148](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/OpenQuantumProblems/36.lean#L148).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/36.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/OpenQuantumProblems/36.lean)
- [https://oqp.iqoqi.oeaw.ac.at/composition-of-decoherence-functionals](https://oqp.iqoqi.oeaw.ac.at/composition-of-decoherence-functionals)
