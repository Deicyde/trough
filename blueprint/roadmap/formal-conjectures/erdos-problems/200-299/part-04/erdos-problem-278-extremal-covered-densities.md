---
declaration: theorem
origin: cited
lean: Erdos278.erdos_278.parts.i, Erdos278.erdos_278_min
statement: formalized
---

# Erdős Problem 278: extremal covered densities

> *Reference:* [erdosproblems.com/278](https://www.erdosproblems.com/278)
>
> Standalone Lean proof of the minimum-density result:
> <https://github.com/AItoBit/erdos278-palomar/blob/64243d09d74a91c470567346fb9f09afe1c8c508/Solution.lean>.

*Quoted from [FormalConjectures/ErdosProblems/278.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/278.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/278](https://www.erdosproblems.com/278).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos278.erdos_278.parts.i`

Open: stated without proof.

> Let $A=\{n_1\lt \cdots\lt n_r\}$ be a finite set of positive integers. What is the maximum
> density of integers covered by a suitable choice of congruences $a_i\pmod{n_i}$?

```lean
theorem erdos_278.parts.i (A : Finset ℕ) (hA : ∀ n ∈ A, 0 < n) :
    IsGreatest {δ : ℝ | ∃ a : ↥A → ℤ,
      HasNatDensity {x : ℕ | Covered (fun n : ↥A => n.val) a x} δ}
      (erdos_278.parts.i.answer A)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/278.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/278.lean#L58).

## `Erdos278.erdos_278_min`

Solved: stated here without proof.

> The natural density of a finite union of residue classes is minimized when all residues
> are equal. Its minimum is the inclusion–exclusion sum of the reciprocals of the least common
> multiples. This is the second question of Erdős Problem 278, settled by Rogers and Simpson.

```lean
theorem erdos_278_min (n : ι → ℕ) (hn : ∀ i, 0 < n i) :
    ∃ δ : (ι → ℤ) → ℝ,
      (∀ a, HasNatDensity {x : ℕ | Covered n a x} (δ a)) ∧
      (∀ a, δ 0 ≤ δ a) ∧
      (∀ c : ℤ, δ (fun _ => c) = δ 0) ∧
      δ 0 = ∑ t ∈ (Finset.univ : Finset ι).powerset.filter (·.Nonempty),
        (-1 : ℝ) ^ (t.card + 1) / ((t.lcm n : ℕ) : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/278.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/278.lean#L70).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/278.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/278.lean)
- [erdosproblems.com/278](https://www.erdosproblems.com/278)
