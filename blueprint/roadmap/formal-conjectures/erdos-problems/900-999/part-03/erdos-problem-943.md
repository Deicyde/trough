---
declaration: theorem
origin: cited
lean: Erdos943.erdos_943, Erdos943.erdos_943.variants.upper_bound_seven_eighteenths
statement: formalized
---

# Erdős Problem 943

> *Reference:* [erdosproblems.com/943](https://www.erdosproblems.com/943)

*Quoted from [FormalConjectures/ErdosProblems/943.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/943.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/943](https://www.erdosproblems.com/943).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos943.erdos_943`

Open: stated without proof.

> Let $A$ be the set of powerful numbers. Is is true that $1_A\ast 1_A(n)=n^{o(1)}$ for every $n$?

```lean
theorem erdos_943 :
    ∃ (o : ℕ → ℝ), o =o[atTop] (1 : ℕ → ℝ) ∧ ∀ᶠ n in atTop, (sumRep {n | Powerful n} n) ≤ (n : ℝ)^(o n)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/943.lean, line 36](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/943.lean#L36).

## `Erdos943.erdos_943.variants.upper_bound_seven_eighteenths`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000064](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000064).

> For every $\varepsilon > 0$, $1_A\ast 1_A(n) \ll n^{7/18+\varepsilon}$.
>
> There are $\ll n^{1/2}$ powerful numbers up to $n$, so $1_A\ast 1_A(n) \ll n^{1/2}$ trivially.

```lean
theorem erdos_943.variants.upper_bound_seven_eighteenths :
    ∀ ε > (0 : ℝ), (fun n : ℕ ↦ (sumRep {n | Powerful n} n : ℝ)) =O[atTop]
      fun n : ℕ ↦ (n : ℝ) ^ ((7 : ℝ) / 18 + ε)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/943.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/943.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/943.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/943.lean)
- [erdosproblems.com/943](https://www.erdosproblems.com/943)
