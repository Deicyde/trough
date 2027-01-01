---
declaration: theorem
origin: cited
lean: Mathoverflow511759.mathoverflow_511759
statement: formalized
---

# Mathoverflow 511759: Distinct prime factors of linear recurrence sequences

> Let $(a_n)_{n \ge 1}$ be a nonzero integer linear recurrence sequence whose minimal
> characteristic polynomial $P$ has only simple roots and is non-degenerate: no ratio of two
> distinct roots is a root of unity. If $P$ has at least two distinct roots and at least one root
> of absolute value greater than $1$, it is conjectured that $\omega(|a_n|) \gg \log n$ for almost
> all $n$, where $\omega$ counts distinct prime factors.
> The characteristic polynomial is taken for the eventual behavior of the sequence, so that
> finitely many exceptional initial terms do not introduce an additional zero root.
>
> *References:*
> - [mathoverflow/511759](https://mathoverflow.net/questions/511759).
> - Asked by [*John C*](https://mathoverflow.net/users/577809/john-c).
> - Järviniemi and Teräväinen, *Composite values of shifted exponentials*,
>   Adv. Math. 429 (2023).

*Quoted from [FormalConjectures/Mathoverflow/511759.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511759.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow511759.mathoverflow_511759`

Open: stated without proof.

> For every nonzero, simple, non-degenerate integer linear recurrence sequence with at least
> two distinct characteristic roots, one of which lies outside the unit circle, there is a constant
> $C > 0$ such that $\omega(|a_n|) \ge C \log n$ for a set of indices of natural density one.

```lean
theorem mathoverflow_511759 :
    ∀ a : ℕ → ℤ, (∃ n : ℕ, 1 ≤ n ∧ a n ≠ 0) →
      (∃ E : LinearRecurrence ℤ, E.IsSolution (fun n => a (n + 1))) →
      ∀ P : ℚ[X], IsMinimalCharPoly P (fun n => a (n + 1)) →
        (∀ z : ℂ, aeval z P = 0 → aeval z (derivative P) ≠ 0) →
        (∀ z w : ℂ, aeval z P = 0 → aeval w P = 0 → z ≠ w →
          ¬ ∃ r : ℕ, 0 < r ∧ z ^ r = w ^ r) →
        (∃ z w : ℂ, aeval z P = 0 ∧ aeval w P = 0 ∧ z ≠ w) →
        (∃ z : ℂ, aeval z P = 0 ∧ 1 < ‖z‖) →
        ∃ C : ℝ, 0 < C ∧
          Set.HasDensity
            {n : ℕ | 1 ≤ n ∧
              C * Real.log (n : ℝ) ≤ (ArithmeticFunction.cardDistinctFactors (a n).natAbs : ℝ)}
            1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/511759.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511759.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/511759.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/511759.lean)
- [mathoverflow/511759](https://mathoverflow.net/questions/511759)
