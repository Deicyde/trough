---
declaration: theorem
origin: cited
lean: OpenQuantumProblem30.oqp_30, OpenQuantumProblem30.oqp_30.variants.dim_ge_three, OpenQuantumProblem30.oqp_30.variants.qubit_exact, OpenQuantumProblem30.oqp_30.variants.exact_fails_dim_three
statement: formalized
---

# Open Quantum Problem 30: Asymptotic Version of Birkhoff's Theorem

> By Birkhoff's theorem, every doubly stochastic matrix is a convex combination of permutation
> matrices. In quantum information theory, the analogue of a doubly stochastic matrix is a *doubly
> stochastic quantum channel* (a unital, completely positive, trace-preserving linear map
> $T : M_d(\mathbb{C}) \to M_d(\mathbb{C})$), and the analogues of permutation matrices are the
> unitarily implemented channels $\operatorname{Ad}_U(X) = U X U^\dagger$ for unitary
> $U \in U(d)$. A convex combination of unitary channels is called a *mixed-unitary* (or
> *random-unitary* / *Birkhoff*) channel.
>
> Landau and Streater (1993) showed that every doubly stochastic qubit channel ($d = 2$) is
> mixed-unitary (`oqp_30.variants.qubit_exact`), whereas the direct quantum analogue of Birkhoff's
> theorem fails already in dimension $d = 3$ (`oqp_30.variants.exact_fails_dim_three`).
>
> **Problem:** For a doubly stochastic channel $T$ on $M_d(\mathbb{C})$, let its *Birkhoff defect*
> be the completely bounded norm distance to the convex hull of unitary channels,
>
> $$d_B(T) := \inf \bigl\{\|T - R\|_{\mathrm{cb}} : R \text{ mixed-unitary}\bigr\},$$
>
> where each matrix algebra carries its $C^*$-algebra ($\ell^2$ operator) norm. Does
> $d_B(T^{\otimes n}) \to 0$ as $n \to \infty$ for every doubly stochastic quantum channel $T$?
>
> **Answer: no.** Haagerup and Musat (2011, Section 6) disproved the conjecture by introducing
> *factorizable* maps as an intermediate class between mixed-unitary and doubly stochastic channels.
> They constructed non-factorizable doubly stochastic channels on $M_d(\mathbb{C})$ for every
> $d \ge 3$ (`oqp_30.variants.dim_ge_three`) and proved that the cb-norm distance to the factorizable
> maps does not decrease under tensor powers, keeping $d_B(T^{\otimes n})$ bounded away from zero.
> Haagerup and Musat (2015) further showed that even factorizable doubly stochastic channels, such
> as a Schur multiplier on $M_6(\mathbb{C})$, can fail to be asymptotically mixed-unitary.
>
> ## References
>
> - [Open Quantum Problem 30](https://oqp.iqoqi.oeaw.ac.at/asymptotic-version-of-birkhoffs-theorem),
>   [Solved Quantum Problems](https://oqp.iqoqi.oeaw.ac.at/solved-quantum-problems), and
>   [Formal Conjectures issue #3447](https://github.com/google-deepmind/formal-conjectures/issues/3447).
> - U. Haagerup and M. Musat, *Factorization and dilation problems for completely positive maps on
>   von Neumann algebras*, Commun. Math. Phys. 303, 555–594 (2011),
>   [arXiv:1009.0778](https://arxiv.org/abs/1009.0778).
> - U. Haagerup and M. Musat, *An asymptotic property of factorizable completely positive maps and
>   the Connes embedding problem*, Commun. Math. Phys. 338, 721–752 (2015),
>   [arXiv:1408.6476](https://arxiv.org/abs/1408.6476).
> - L. J. Landau and R. F. Streater, *On Birkhoff's theorem for doubly stochastic completely
>   positive maps of matrix algebras*, Linear Algebra Appl. 193, 107–127 (1993).
> - M. Gregoratti and R. F. Werner, *Quantum lost and found*, J. Mod. Opt. 50, 915–933 (2003),
>   [arXiv:quant-ph/0209025](https://arxiv.org/abs/quant-ph/0209025).
> - J. A. Smolin, F. Verstraete and A. Winter, *Entanglement of assistance and multipartite state
>   distillation*, Phys. Rev. A 72, 052317 (2005),
>   [arXiv:quant-ph/0505038](https://arxiv.org/abs/quant-ph/0505038).
> - A. Winter, *On environment-assisted capacities of quantum channels* (2005),
>   [arXiv:quant-ph/0507045](https://arxiv.org/abs/quant-ph/0507045).

*Quoted from [FormalConjectures/OpenQuantumProblems/30.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/30.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 4 solved. It also has 9 test statements and 13 API statements, counted here but not shown.

## `OpenQuantumProblem30.oqp_30`

Solved: stated here without proof.

> **Open Quantum Problem 30 (Asymptotic Version of Birkhoff's Theorem).**
> Does every doubly stochastic quantum channel $T$ on $M_d(\mathbb{C})$ satisfy
> $d_B(T^{\otimes n}) \to 0$ as $n \to \infty$?
>
> No. Haagerup and Musat (2011) disproved the conjecture by constructing non-factorizable doubly
> stochastic channels on $M_d(\mathbb{C})$ for every $d \ge 3$ whose tensor powers stay bounded away
> from the convex hull of unitary channels in cb-norm.

```lean
theorem oqp_30 :
    ¬ ∀ (d : ℕ) [NeZero d] (T : Channel (Fin d)),
      IsDoublyStochastic T → AsymptoticallyMixedUnitary T
```

Category `research solved`; AMS [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/30.lean, line 485](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/30.lean#L485).

## `OpenQuantumProblem30.oqp_30.variants.dim_ge_three`

Solved: stated here without proof.

> Haagerup and Musat (2011) proved that for every dimension $d \ge 3$, there exists a doubly
> stochastic quantum channel on $M_d(\mathbb{C})$ that is not asymptotically mixed-unitary.

```lean
theorem oqp_30.variants.dim_ge_three (d : ℕ) (hd : 3 ≤ d) :
    ∃ T : Channel (Fin d), IsDoublyStochastic T ∧ ¬ AsymptoticallyMixedUnitary T
```

Category `research solved`; AMS [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/30.lean, line 495](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/30.lean#L495).

## `OpenQuantumProblem30.oqp_30.variants.qubit_exact`

Solved: stated here without proof.

> Landau and Streater (1993) proved that in dimension $d = 2$, every doubly stochastic qubit channel
> is already a convex combination of unitary channels.

```lean
theorem oqp_30.variants.qubit_exact (T : Channel (Fin 2)) (hT : IsDoublyStochastic T) :
    IsMixedUnitary T
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/30.lean, line 504](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/30.lean#L504).

## `OpenQuantumProblem30.oqp_30.variants.exact_fails_dim_three`

Solved: stated here without proof.

> Landau and Streater (1993) showed that the direct (single-copy) quantum Birkhoff theorem fails in
> dimension $d = 3$: there exists a doubly stochastic channel on $M_3(\mathbb{C})$ that is not
> mixed-unitary.

```lean
theorem oqp_30.variants.exact_fails_dim_three :
    ∃ T : Channel (Fin 3), IsDoublyStochastic T ∧ ¬ IsMixedUnitary T
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/30.lean, line 514](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/30.lean#L514).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/30.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/30.lean)
- [Open Quantum Problem 30](https://oqp.iqoqi.oeaw.ac.at/asymptotic-version-of-birkhoffs-theorem)
