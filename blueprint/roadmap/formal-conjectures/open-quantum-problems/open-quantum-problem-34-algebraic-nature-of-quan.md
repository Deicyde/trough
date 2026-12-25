---
declaration: theorem
origin: cited
lean: OpenQuantumProblem34.oqp_34, OpenQuantumProblem34.oqp_34.variants.two_binary_settings, OpenQuantumProblem34.oqp_34.variants.four_binary_settings, OpenQuantumProblem34.oqp_34.variants.three_settings_three_outcomes, OpenQuantumProblem34.oqp_34.variants.three_settings_three_outcomes_closure, OpenQuantumProblem34.oqp_34.variants.many_parties, OpenQuantumProblem34.oqp_34.variants.many_parties_closure, OpenQuantumProblem34.oqp_34.variants.three_settings_two_outcomes, OpenQuantumProblem34.oqp_34.variants.two_settings_three_outcomes
statement: formalized
---

# Open Quantum Problem 34: Algebraic nature of quantum nonlocality

> A Bell experiment has $n$ parties. Party $i$ chooses a setting in a finite set $X_i$ and gets an
> outcome in a finite set $A_i$. The experiment is described by its table of joint probabilities
> $p(a \mid x)$, where $x$ lists the settings and $a$ the outcomes of all the parties.
>
> * $\mathcal C_q$ (`Cq`): the tables of finite-dimensional tensor-product strategies. Party $i$
>   has a space $\mathbb C^{d_i}$ and a measurement on it for each setting, and the parties share a
>   state on the tensor product.
> * $\mathcal C_{qa}$ (`Cqa`): the closure of $\mathcal C_q$.
> * $\mathcal C_{qc}$ (`Cqc`): the tables of commuting-operator strategies. All the parties measure
>   one Hilbert space of any dimension, and operators of different parties commute.
>
> A set of tables is *semialgebraic* if, as a set of real vectors with one coordinate for each entry
> of the table, it is a finite Boolean combination of sets $\{f = 0\}$ and $\{f > 0\}$ with $f$ a
> real polynomial (`IsSemialgebraic`).
>
> **Problem:** Is $\mathcal C_{qa}$ semialgebraic in every Bell scenario?
>
> The problem page asks whether, in each scenario, finitely many polynomial inequalities
> $f_1 \ge 0, \dots, f_k \ge 0$ describe $\mathcal C_{qa}$. Such a set is semialgebraic, so a
> negative answer in the sense used here is also a negative answer to the page's form. A positive
> answer in the sense used here does not settle the page's form.
>
> **Answer: no.** For two binary settings for every party, $\mathcal C_{qa}$ is semialgebraic
> (Tsirelson for two parties, Masanes for any number). M. Gao, Z. Ji and C. Liu answered the problem
> first, in September 2026. They proved that no set between $\mathcal C_q$ and $\mathcal C_{qc}$ is
> semialgebraic for two parties with four binary settings each
> (`oqp_34.variants.four_binary_settings`, their Corollary S8). Their Corollary S16 extends the
> nonsemialgebraicity of $\mathcal C_q$, $\mathcal C_{qa}$ and $\mathcal C_{qc}$ to two parties with
> at least 4 settings and at least 2 outcomes each.
>
> The same holds with fewer settings and more outcomes. No set between $\mathcal C_q$ and
> $\mathcal C_{qc}$ is semialgebraic for two parties with 3 settings and 3 outcomes each
> (`oqp_34.variants.three_settings_three_outcomes`). The same holds for any number of parties, at
> least two, when every party has a nonempty finite set of settings and of outcomes and two of them
> have at least 3 of each (`oqp_34.variants.many_parties`). The Palomar entry cited in the
> `formal_proof` attributes proves these 3-setting statements, with the definitions of this file,
> and `oqp_34` follows from them.
>
> Strategies here use projective measurements and unit vectors. The problem page allows general
> measurements (POVMs) and density operators. These give the same closure $\mathcal C_{qa}$ by
> standard arguments: approximate a strategy on an infinite-dimensional tensor product by one on
> finite-dimensional local subspaces, then dilate the measurements (Paulsen, Severini, Stahlke,
> Todorov and Winter 2016, Section 2) and purify the state. This identification is not formalised
> here.
>
> We know of no answer for two parties with 3 settings and 2 outcomes each, or with 2 settings and 3
> outcomes each. These are stated as open variants. Gao, Ji and Liu note that their result does not
> establish the smallest scenario with a nonsemialgebraic quantum set.
>
> *References:*
> - Open Quantum Problems, Problem 34:
>   <https://oqp.iqoqi.oeaw.ac.at/the-geometry-of-quantum-nonlocality/>
> - Formal Conjectures issue #3451:
>   <https://github.com/google-deepmind/formal-conjectures/issues/3451>
> - B. S. Cirel'son,
>   *Quantum generalizations of Bell's inequality*,
>   Lett. Math. Phys. 4, 93–100 (1980).
> - Ll. Masanes,
>   *Extremal quantum correlations for N parties with two dichotomic observables per site*,
>   [arXiv:quant-ph/0512100](https://arxiv.org/abs/quant-ph/0512100) (2005).
> - N. Ozawa,
>   *About the Connes embedding conjecture: algebraic approaches*,
>   Jpn. J. Math. 8, 147–183 (2013),
>   [arXiv:1212.1700](https://arxiv.org/abs/1212.1700), Section 20.
> - V. I. Paulsen, S. Severini, D. Stahlke, I. G. Todorov and A. Winter,
>   *Estimating quantum chromatic numbers*,
>   J. Funct. Anal. 270, 2188–2222 (2016),
>   [arXiv:1407.6918](https://arxiv.org/abs/1407.6918).
> - M. Gao, Z. Ji and C. Liu,
>   *Quantum Behaviors Are Not Semialgebraic*,
>   [arXiv:2609.18865](https://arxiv.org/abs/2609.18865) (2026).
>   Lean formalizations with their own definitions:
>   <https://github.com/google-deepmind/formal-papers-2026/tree/74af66e0efa81b88015ad1a417c9749fe05e2636/arxiv/2609.18865>
>   and <https://github.com/liuchliuch/nonsemialgebraic-quantum-behaviors-lean>.

*Quoted from [FormalConjectures/OpenQuantumProblems/34.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OpenQuantumProblems/34.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 9 research or textbook statements: 2 open and 7 solved. It also has 5 test statements, counted here but not shown.

## `OpenQuantumProblem34.oqp_34`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000059&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000059&version=1).

> **Open Quantum Problem 34.** Is the closure $\mathcal C_{qa}$ of the set of quantum tables
> semialgebraic in every Bell scenario? No (Gao, Ji and Liu 2026). It is not semialgebraic for two
> parties with four binary settings each, nor for two parties with 3 settings and 3 outcomes each.

```lean
theorem oqp_34 :
    ¬ ∀ (n : ℕ) (X A : Fin n → Type) [∀ i, Fintype (X i)] [∀ i, Fintype (A i)],
      IsSemialgebraicTables (Cqa X A)
```

Category `research solved`; AMS [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/34.lean, line 197](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OpenQuantumProblems/34.lean#L197).

## `OpenQuantumProblem34.oqp_34.variants.two_binary_settings`

Solved: stated here without proof.

> For any number of parties with two binary settings each, $\mathcal C_{qa}$ is semialgebraic
> (Tsirelson 1980 for two parties, Masanes 2005 for any number). The extreme points come from
> projective measurements on a pure state of qubits, and the Tarski–Seidenberg theorem gives a
> semialgebraic description. This says nothing about the problem page's stricter form, a finite list
> of inequalities $f_i \ge 0$.

```lean
theorem oqp_34.variants.two_binary_settings (n : ℕ) :
    IsSemialgebraicTables (Cqa (fun _ : Fin n => Fin 2) (fun _ : Fin n => Fin 2))
```

Category `research solved`; AMS [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/34.lean, line 210](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OpenQuantumProblems/34.lean#L210).

## `OpenQuantumProblem34.oqp_34.variants.four_binary_settings`

Solved: stated here without proof.

> For two parties with four binary settings each, no set of tables between $\mathcal C_q$ and
> $\mathcal C_{qc}$ is semialgebraic (Gao, Ji and Liu 2026, Corollary S8). Both Lean formalizations
> cited in the module docstring prove this with their own definitions.

```lean
theorem oqp_34.variants.four_binary_settings
    (C : Set (Table (fun _ : Fin 2 => Fin 4) (fun _ : Fin 2 => Fin 2)))
    (hq : Cq _ _ ⊆ C) (hqc : C ⊆ Cqc _ _) : ¬ IsSemialgebraicTables C
```

Category `research solved`; AMS [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/34.lean, line 218](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OpenQuantumProblems/34.lean#L218).

## `OpenQuantumProblem34.oqp_34.variants.three_settings_three_outcomes`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000059&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000059&version=1).

> For two parties with 3 settings and 3 outcomes each, no set of tables between $\mathcal C_q$
> and $\mathcal C_{qc}$ is semialgebraic. The proof follows Gao, Ji and Liu, with three operators of
> spectrum $\{0, 1, 2\}$ in place of their four projections.

```lean
theorem oqp_34.variants.three_settings_three_outcomes
    (C : Set (Table (fun _ : Fin 2 => Fin 3) (fun _ : Fin 2 => Fin 3)))
    (hq : Cq _ _ ⊆ C) (hqc : C ⊆ Cqc _ _) : ¬ IsSemialgebraicTables C
```

Category `research solved`; AMS [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/34.lean, line 228](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OpenQuantumProblems/34.lean#L228).

## `OpenQuantumProblem34.oqp_34.variants.three_settings_three_outcomes_closure`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000059&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000059&version=1).

> For two parties with 3 settings and 3 outcomes each, $\mathcal C_{qa}$ is not
> semialgebraic.

```lean
theorem oqp_34.variants.three_settings_three_outcomes_closure :
    ¬ IsSemialgebraicTables (Cqa (fun _ : Fin 2 => Fin 3) (fun _ : Fin 2 => Fin 3))
```

Category `research solved`; AMS [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/34.lean, line 237](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OpenQuantumProblems/34.lean#L237).

## `OpenQuantumProblem34.oqp_34.variants.many_parties`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000059&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000059&version=1).

> Take `m + 2` parties, each with a nonempty finite set of settings and a nonempty finite set of
> outcomes. If two of them, `i` and `j`, have at least 3 settings and at least 3 outcomes each, then
> no set of tables between $\mathcal C_q$ and $\mathcal C_{qc}$ is semialgebraic.

```lean
theorem oqp_34.variants.many_parties {m : ℕ} {X A : Fin (m + 2) → Type*}
    [∀ i, Fintype (X i)] [∀ i, Fintype (A i)] [∀ i, Nonempty (X i)] [∀ i, Nonempty (A i)]
    {i j : Fin (m + 2)} (hij : i ≠ j)
    (hXi : 3 ≤ Fintype.card (X i)) (hXj : 3 ≤ Fintype.card (X j))
    (hAi : 3 ≤ Fintype.card (A i)) (hAj : 3 ≤ Fintype.card (A j))
    (C : Set (Table X A)) (hq : Cq X A ⊆ C) (hqc : C ⊆ Cqc X A) :
    ¬ IsSemialgebraicTables C
```

Category `research solved`; AMS [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/34.lean, line 246](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OpenQuantumProblems/34.lean#L246).

## `OpenQuantumProblem34.oqp_34.variants.many_parties_closure`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000059&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000059&version=1).

> In the situation of `oqp_34.variants.many_parties`, with the sets of settings and outcomes in
> `Type`, $\mathcal C_{qa}$ is not semialgebraic.

```lean
theorem oqp_34.variants.many_parties_closure {m : ℕ} {X A : Fin (m + 2) → Type}
    [∀ i, Fintype (X i)] [∀ i, Fintype (A i)] [∀ i, Nonempty (X i)] [∀ i, Nonempty (A i)]
    {i j : Fin (m + 2)} (hij : i ≠ j)
    (hXi : 3 ≤ Fintype.card (X i)) (hXj : 3 ≤ Fintype.card (X j))
    (hAi : 3 ≤ Fintype.card (A i)) (hAj : 3 ≤ Fintype.card (A j)) :
    ¬ IsSemialgebraicTables (Cqa X A)
```

Category `research solved`; AMS [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/34.lean, line 259](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OpenQuantumProblems/34.lean#L259).

## `OpenQuantumProblem34.oqp_34.variants.three_settings_two_outcomes`

Open: stated without proof.

> Is $\mathcal C_{qa}$ semialgebraic for two parties with 3 settings and 2 outcomes each?

```lean
theorem oqp_34.variants.three_settings_two_outcomes :
    IsSemialgebraicTables (Cqa (fun _ : Fin 2 => Fin 3) (fun _ : Fin 2 => Fin 2))
```

Category `research open`; AMS [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/34.lean, line 271](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OpenQuantumProblems/34.lean#L271).

## `OpenQuantumProblem34.oqp_34.variants.two_settings_three_outcomes`

Open: stated without proof.

> Is $\mathcal C_{qa}$ semialgebraic for two parties with 2 settings and 3 outcomes each?

```lean
theorem oqp_34.variants.two_settings_three_outcomes :
    IsSemialgebraicTables (Cqa (fun _ : Fin 2 => Fin 2) (fun _ : Fin 2 => Fin 3))
```

Category `research open`; AMS [14 Algebraic geometry](../by-subject/part-01/14-algebraic-geometry/README.md), [46 Functional analysis](../by-subject/part-02/46-functional-analysis/README.md), [81 Quantum theory](../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/OpenQuantumProblems/34.lean, line 277](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OpenQuantumProblems/34.lean#L277).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OpenQuantumProblems/34.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/OpenQuantumProblems/34.lean)
- [https://oqp.iqoqi.oeaw.ac.at/the-geometry-of-quantum-nonlocality/](https://oqp.iqoqi.oeaw.ac.at/the-geometry-of-quantum-nonlocality/)
