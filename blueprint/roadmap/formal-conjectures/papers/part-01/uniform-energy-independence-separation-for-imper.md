---
declaration: theorem
origin: cited
lean: Gebendorfer.EnergyIndependence.uniform_gap
statement: formalized
---

# Uniform energy–independence separation for imperfect graphs

> *References:*
> - [J. J. Gebendorfer, Uniform energy–independence separation for imperfect graphs, 21 September 2026, Theorem 1.1; manuscript archive](https://github.com/user-attachments/files/33357639/Energy_Independence_Intake_R1_2026-10-12.zip)
> - [H. Kumar, S. Pragada, underlying energy inequality, Theorem 1.2](https://arxiv.org/abs/2607.19817v1)
> - [S. A. Mojallal, equality classification, Theorem 1.3](https://arxiv.org/abs/2608.04367v1)
>
> This is Gebendorfer's proposed uniform strengthening. The inequality and equality
> classification in the other references are credited dependencies. The domain
> includes disconnected graphs; positivity for each graph is weaker than this claim.

*Quoted from [FormalConjectures/Paper/EnergyIndependence.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/EnergyIndependence.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Gebendorfer.EnergyIndependence.uniform_gap`

Open: stated without proof.

> There is one absolute positive real gap for all finite simple imperfect
> graphs, independent of their orders. Energy is the sum of absolute adjacency
> eigenvalues, not a sum of squares; the defect is computed over the reals.

```lean
theorem uniform_gap : ∃ ε : ℝ, 0 < ε ∧
    ∀ (n : ℕ) (G : SimpleGraph (Fin n)) [DecidableRel G.Adj],
      IsImperfect G → ε ≤ energy G / 2 - n + G.indepNum
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [90 Operations research, mathematical programming](../../by-subject/part-03/90-operations-research-mathematical-programming/README.md). Declared in [FormalConjectures/Paper/EnergyIndependence.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/EnergyIndependence.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/EnergyIndependence.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/EnergyIndependence.lean)
- [J. J. Gebendorfer, Uniform energy–independence separation for imperfect graphs, 21 September 2026, Theorem 1.1; manuscript archive](https://github.com/user-attachments/files/33357639/Energy_Independence_Intake_R1_2026-10-12.zip)
