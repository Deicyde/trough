---
declaration: theorem
origin: cited
lean: OpenQuantumProblem40.refined_bmv.parts.upper, OpenQuantumProblem40.refined_bmv.parts.lower, OpenQuantumProblem40.refined_bmv.variants.golden_thompson
statement: formalized
---

# Open Quantum Problem 40: Refinement of the Bessis–Moussa–Villani conjecture

> For positive semidefinite matrices $A, B$ and $n, m \ge 0$, let $\binom{n+m}{n} p_{nm}(A, B)$ be
> the coefficient of $t^n s^m$ in $\operatorname{tr}(tA + sB)^{n+m}$. Equivalently, $p_{nm}(A, B)$ is
> the average of $\operatorname{tr} W$ over all words $W$ with $n$ letters $A$ and $m$ letters $B$.
> The problem, due to D. Hägele, asks to show
>
> $$\operatorname{tr}(A^n B^m) \ge p_{nm}(A, B) \ge \operatorname{tr} \exp(n \log A + m \log B).$$
>
> The upper bound is false: Cha and Lee [CL26] give $3 \times 3$ counterexamples for all
> $n, m \ge 5$. The lower bound is open. For $n = m = 1$ it is the Golden–Thompson inequality
> [Go65, Th65], stated as `refined_bmv.variants.golden_thompson`.
>
> Lieb and Seiringer [LS04] showed that the Bessis–Moussa–Villani conjecture [BMV75] is equivalent
> to $p_{nm}(A, B) \ge 0$ for all positive semidefinite $A, B$. Stahl [St13] proved it.
>
> *References:*
> - Open Quantum Problems, Problem 40:
>   <https://oqp.iqoqi.oeaw.ac.at/refinement-of-the-bessis-moussa-villani-conjecture>
> - Formal Conjectures issue #3457:
>   <https://github.com/google-deepmind/formal-conjectures/issues/3457>
> - [BMV75] D. Bessis, P. Moussa and M. Villani, *Monotonic converging variational approximations to
>   the functional integrals in quantum statistical mechanics*, J. Math. Phys. 16, 2318–2325 (1975),
>   [DOI](https://doi.org/10.1063/1.522463).
> - [CL26] H. Cha and J. Lee, *One-parameter counterexamples to the refined Bessis-Moussa-Villani
>   conjecture*, [arXiv:2603.19927](https://arxiv.org/abs/2603.19927) (2026).
> - [Go65] S. Golden, *Lower bounds for the Helmholtz function*, Phys. Rev. 137, B1127–B1128 (1965),
>   [DOI](https://doi.org/10.1103/PhysRev.137.B1127).
> - [LS04] E. H. Lieb and R. Seiringer, *Equivalent forms of the Bessis–Moussa–Villani conjecture*,
>   J. Stat. Phys. 115, 185–190 (2004),
>   [DOI](https://doi.org/10.1023/B:JOSS.0000019811.15510.27).
> - [St13] H. R. Stahl, *Proof of the BMV conjecture*, Acta Math. 211, 255–290 (2013),
>   [DOI](https://doi.org/10.1007/s11511-013-0104-z).
> - [Th65] C. J. Thompson, *Inequality with applications in statistical mechanics*,
>   J. Math. Phys. 6, 1812–1813 (1965), [DOI](https://doi.org/10.1063/1.1704727).

*Quoted from [FormalConjectures/OpenQuantumProblems/40.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/OpenQuantumProblems/40.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 1 open and 2 solved. It also has 2 test statements, counted here but not shown.

## `OpenQuantumProblem40.refined_bmv.parts.upper`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000009&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000009&version=1).

> **Open Quantum Problem 40, upper bound.** Is $\operatorname{tr}(A^n B^m) \ge p_{nm}(A, B)$ for all
> positive semidefinite $A, B$ and $n, m \ge 0$?
>
> No. Cha and Lee [CL26, Corollary 2] give $3 \times 3$ positive semidefinite matrices $A_x, B_x$ with
> $p_{nm}(A_x, B_x) / \operatorname{tr}(A_x^n B_x^m) \to \infty$ as $x \to 0$, for all $n, m \ge 5$.
> Both sides are real, so we compare real parts.

```lean
theorem refined_bmv.parts.upper :
    ¬ ∀ (d : ℕ) (A B : Matrix (Fin d) (Fin d) ℂ), A.PosSemidef → B.PosSemidef → ∀ n m : ℕ,
      (wordTraceAverage A B n m).re ≤ (A ^ n * B ^ m).trace.re
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/40.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/OpenQuantumProblems/40.lean#L103).

## `OpenQuantumProblem40.refined_bmv.parts.lower`

Open: stated without proof.

> **Open Quantum Problem 40, lower bound.** Is
> $p_{nm}(A, B) \ge \operatorname{tr} \exp(n \log A + m \log B)$ for all positive definite $A, B$
> and $n, m \ge 0$?
>
> The problem page states the conjecture for positive semidefinite matrices. We take $A, B$ positive
> definite, so that $\log A$ and $\log B$ are defined. Both sides are real, so we compare real parts.

```lean
theorem refined_bmv.parts.lower :
    ∀ (d : ℕ) (A B : Matrix (Fin d) (Fin d) ℂ), A.PosDef → B.PosDef → ∀ n m : ℕ,
      (cfc Real.exp ((n : ℝ) • cfc Real.log A + (m : ℝ) • cfc Real.log B)).trace.re ≤
        (wordTraceAverage A B n m).re
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/40.lean, line 117](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/OpenQuantumProblems/40.lean#L117).

## `OpenQuantumProblem40.refined_bmv.variants.golden_thompson`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000018&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000018&version=1).

> The case $n = m = 1$ of the lower bound is the Golden–Thompson inequality
> $\operatorname{tr} \exp(\log A + \log B) \le \operatorname{tr}(AB)$ [Go65, Th65].

```lean
theorem refined_bmv.variants.golden_thompson :
    ∀ (d : ℕ) (A B : Matrix (Fin d) (Fin d) ℂ), A.PosDef → B.PosDef →
      (cfc Real.exp (cfc Real.log A + cfc Real.log B)).trace.re ≤ (A * B).trace.re
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../by-subject/part-02/47-operator-theory/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/40.lean, line 129](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/OpenQuantumProblems/40.lean#L129).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/40.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/OpenQuantumProblems/40.lean)
- [https://oqp.iqoqi.oeaw.ac.at/refinement-of-the-bessis-moussa-villani-conjecture](https://oqp.iqoqi.oeaw.ac.at/refinement-of-the-bessis-moussa-villani-conjecture)
