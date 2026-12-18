---
declaration: theorem
origin: cited
lean: Erdos335.erdos_335, Erdos335.AckelsbergRichterTheorem14
statement: formalized
---

# Erdős Problem 335

> Definitions and statements for the density-equality question, with a countable-null
> circle construction and periodic examples. These examples do not characterize all pairs.
>
> Source: T. F. Bloom, *Erdős Problem #335*, https://www.erdosproblems.com/335
> originally [ErGr80, p. 51].
>
> Conventions, following the paper the problem page cites
> (E. Ackelsberg, F. K. Richter, *An inverse theorem for sumsets of sets of positive density
> in the integers*, arXiv:2604.12864v1, 14 Apr 2026):
>
> * `ℕ = {1, 2, 3, …}`. We use Lean's `ℕ` (which contains `0`) and require explicitly that
>   the sets do not contain `0` (`A ⊆ Set.Ioi 0`). This matters: if `0 ∈ A` then `B ⊆ A + B`.
> * `d(A) = lim_{N → ∞} |A ∩ [N]| / N` with `[N] = {1, …, N}`, and "`A` has density `δ`" means
>   that this limit **exists** and equals `δ`.  In `d(A + B) = d(A) + d(B)` the density of
>   `A + B` is likewise required to exist.

*Quoted from [FormalConjectures/ErdosProblems/335.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/335.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/335](https://www.erdosproblems.com/335).

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 2 test statements and 17 API statements, counted here but not shown.

## `Erdos335.erdos_335`

Open: stated without proof.

> Let $d(A)$ denote the density of $A \subseteq \mathbb{N}$. Characterise those
> $A, B \subseteq \mathbb{N}$ with positive density such that $d(A + B) = d(A) + d(B)$.

```lean
theorem erdos_335 :
    {(A, B) : Set ℕ × Set ℕ | IsErdos335Pair A B} = erdos_335.answer
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/ErdosProblems/335.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/335.lean#L71).

## `Erdos335.AckelsbergRichterTheorem14`

Solved: stated here without proof.

> Ackelsberg–Richter, Theorem 1.4 (arXiv:2604.12864v1): if $d(A)>0$,
> $d(A)+d(B)<1$, $B$ meets every residue class, and $d_{\mathbf{N}}(A+B)=d(A)+d(B)$,
> then $A,B$ admit either a parallel Bohr-interval decomposition or a decomposition
> with density-zero differences along $\mathbf{N}$.

```lean
theorem AckelsbergRichterTheorem14 :
  ∀ (A B : Set ℕ) (dA dB : ℝ) (Ns : ℕ → ℕ),
    A ⊆ Set.Ioi 0 → B ⊆ Set.Ioi 0 → HasDensity A dA → HasDensity B dB →
    0 < dA → dA + dB < 1 → MeetsEveryResidueClass B →
    Tendsto Ns atTop atTop → HasDensityAlong Ns (A + B) (dA + dB) →
    ∃ h : ℕ, 0 < h ∧ ∃ (A0 B0 B1 : Set ℕ) (a0 b0 : ℕ),
      A0 ⊆ multiples h ∧ B0 ⊆ multiples h ∧ a0 < h ∧ b0 < h ∧
      B1 ⊆ Set.Ioi 0 \ multiples h ∧
      A = (fun x => x - a0) '' A0 ∧ B = (fun x => x - b0) '' (B0 ∪ B1) ∧
      ((HasDensity ((Set.Ioi 0 \ multiples h) \ B1) 0 ∧
          ∃ θ : ℝ, Irrational θ ∧ ∃ I J : Set Circle1, IsClosedArc I ∧ IsClosedArc J ∧
            A0 ⊆ bohrPreimage h θ I ∧ B0 ⊆ bohrPreimage h θ J ∧
            HasDensity (bohrPreimage h θ I \ A0) 0 ∧ HasDensity (bohrPreimage h θ J \ B0) 0) ∨
        (HasDensityAlong Ns ((Set.Ioi 0 \ multiples h) \ B1) 0 ∧ HasDensityAlong Ns B0 0 ∧
          ∀ t ∈ multiples h, HasDensityAlong Ns (symmDiff A (shiftDown A t)) 0 ∧
            HasDensityAlong Ns (symmDiff B (shiftDown B t)) 0))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [28 Measure and integration](../../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/ErdosProblems/335.lean, line 125](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/335.lean#L125).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/335.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/335.lean)
- [erdosproblems.com/335](https://www.erdosproblems.com/335)
