---
declaration: theorem
origin: cited
lean: OpenQuantumProblem14.tough_error_models.variants.upper_bound, OpenQuantumProblem14.tough_error_models.variants.lower_bound_of_one_mem, OpenQuantumProblem14.tough_error_models
statement: formalized
---

# Open Quantum Problem 14: Tough error models

> ## Mathematical problem
>
> An *error model* $\mathcal{E}$ is an $e$-dimensional vector space of operators acting on an
> $n$-dimensional Hilbert space $\mathcal{H}$. A *quantum code* is a subspace
> $\mathcal{C} \subseteq \mathcal{H}$, and it *corrects* $\mathcal{E}$ if the orthogonal projection
> $P_{\mathcal{C}}$ onto $\mathcal{C}$ satisfies
>
> $$P_{\mathcal{C}} A^* B P_{\mathcal{C}} = \lambda(A, B) P_{\mathcal{C}}$$
>
> for all $A, B \in \mathcal{E}$ and suitable scalars $\lambda(A, B)$ (the Knill–Laflamme
> condition).
>
> Given $e$ and $n$, find the largest $c = c(e, n)$ such that one can assert the existence of a code
> of dimension $c$ correcting $\mathcal{E}$ without further information about $\mathcal{E}$.
>
> The problem page also asks for *tough* error models, for which this bound is (nearly) attained.
> That part is not stated formally here.
>
> ## What this file formalizes
>
> - `CorrectsErrors C E`: the code `C` corrects the error model `E`.
> - `GuaranteesCode e n c`: every $e$-dimensional error model on $\mathbb{C}^n$ is corrected by
>   some code of dimension $c$.
> - `IsMaxGuaranteedCodeDim e n c`: $c = c(e, n)$, i.e. `GuaranteesCode e n c` holds and no larger
>   value does.
> - The open problem `tough_error_models` asks for the value of $c(e, n)$ for $e \le n^2$.
>
> Choices made in the formalization:
>
> - The Hilbert space is $\mathbb{C}^n$, as `EuclideanSpace ℂ (Fin n)`. Every $n$-dimensional
>   complex Hilbert space is unitarily equivalent to it, and the correction condition is preserved
>   by unitary equivalence.
> - An error model is any complex subspace of operators of dimension $e$. It is not assumed to
>   contain the identity, as the problem does not assume it.
> - The scalar $\lambda(A, B)$ may be chosen separately for each pair $(A, B)$.
> - $A^*$ is the adjoint, written `star A`.
> - For $e > n^2$ there is no $e$-dimensional error model, so `GuaranteesCode e n c` holds for every
>   $c$ and no maximum exists. The open problem therefore assumes $e \le n^2$. In that range
>   $c(e, n)$ exists (`exists_isMaxGuaranteedCodeDim`) and lies between $1$ and $n$ when $n \ge 1$
>   (`guaranteesCode_one`, `le_of_guaranteesCode`).
>
> ## Known bounds
>
> - `guaranteesCode_one`: every error model is corrected by a code of dimension $1$, so
>   $c(e, n) \ge 1$ for $n \ge 1$.
> - `isMaxGuaranteedCodeDim_zero`: $c(0, n) = n$.
> - `tough_error_models.variants.upper_bound`: $c(e, n) \le \lceil n/e \rceil$ for
>   $1 \le e \le n^2$, the "trivial" bound of the problem page.
> - `tough_error_models.variants.lower_bound_of_one_mem`: if the error model contains the
>   identity, it is corrected by a code of dimension at least $n / (e^2(e^2 + 1))$ (Knill,
>   Laflamme and Viola, Theorem 4).
>
> The problem page states the lower bound as $c(e, n) > n / (e^2(e^2 + 1))$. Read literally for
> this problem, which does not assume the identity in $\mathcal{E}$, the strict inequality fails:
> `isMaxGuaranteedCodeDim_one_two` shows $c(1, 2) = 1 = 2 / (1 \cdot 2)$. Theorem 4 of Knill,
> Laflamme and Viola gives only the non-strict bound, even when the identity is in $\mathcal{E}$.
>
> ## References
>
> - IQOQI Vienna Open Quantum Problems, Problem 14:
>   https://oqp.iqoqi.oeaw.ac.at/tough-error-models
> - O. Krüger and R. F. Werner, *Some Open Problems in Quantum Information Theory*,
>   arXiv:quant-ph/0504166 (2005), Problem 14.
> - E. Knill, R. Laflamme and L. Viola, *Theory of Quantum Error Correction for General Noise*,
>   Phys. Rev. Lett. 84, 2525 (2000), arXiv:quant-ph/9908066.
> - E. Knill, R. Laflamme, A. Ashikhmin, H. Barnum, L. Viola and W. H. Zurek,
>   *Introduction to Quantum Error Correction*, arXiv:quant-ph/0207170 (2002).
> - Formal Conjectures issue #3420:
>   https://github.com/google-deepmind/formal-conjectures/issues/3420

*Quoted from [FormalConjectures/OpenQuantumProblems/14.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/14.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 2 test statements and 6 API statements, counted here but not shown.

## `OpenQuantumProblem14.tough_error_models.variants.upper_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000157](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000157).

> The trivial upper bound $c(e, n) \le \lceil n/e \rceil$ for $1 \le e \le n^2$: some
> $e$-dimensional error model has no correcting code of larger dimension. For $e \le n$, take the
> span of $e$ orthogonal projections of rank about $n/e$ that sum to the identity. For $e > n$, take
> an error model containing the $n$ rank-one projections onto the basis vectors.

```lean
theorem tough_error_models.variants.upper_bound (e n : ℕ) (he : 1 ≤ e) (hen : e ≤ n ^ 2) :
    ∃ E : Submodule ℂ (Op n), Module.finrank ℂ E = e ∧
      ∀ C : Submodule ℂ (Hilb n), CorrectsErrors C E →
        Module.finrank ℂ C ≤ ⌈(n : ℝ) / e⌉₊
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/14.lean, line 241](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/14.lean#L241).

## `OpenQuantumProblem14.tough_error_models.variants.lower_bound_of_one_mem`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000291](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000291).

> Knill, Laflamme and Viola, Theorem 4, for an $e$-dimensional error model containing the
> identity: the products $A^* B$ span a $*$-closed space of dimension $D \le e^2$ containing the
> identity, so some code of dimension at least $\lceil \lceil n/D \rceil / (D + 1) \rceil \ge
> n / (e^2(e^2 + 1))$ corrects the error model.

```lean
theorem tough_error_models.variants.lower_bound_of_one_mem (e n : ℕ) (E : Submodule ℂ (Op n))
    (hE : Module.finrank ℂ E = e) (h1 : (1 : Op n) ∈ E) :
    ∃ C : Submodule ℂ (Hilb n), CorrectsErrors C E ∧
      (n : ℝ) / (e ^ 2 * (e ^ 2 + 1)) ≤ Module.finrank ℂ C
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/14.lean, line 253](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/14.lean#L253).

## `OpenQuantumProblem14.tough_error_models`

Open: stated without proof.

> Open Quantum Problem 14: determine $c(e, n)$, the largest code dimension guaranteed for every
> $e$-dimensional error model on $\mathbb{C}^n$.

```lean
theorem tough_error_models (e n : ℕ) (he : e ≤ n ^ 2) :
    IsMaxGuaranteedCodeDim e n (tough_error_models.answer e n)
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/OpenQuantumProblems/14.lean, line 266](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/14.lean#L266).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/14.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OpenQuantumProblems/14.lean)
- [https://oqp.iqoqi.oeaw.ac.at/tough-error-models](https://oqp.iqoqi.oeaw.ac.at/tough-error-models)
