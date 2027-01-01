---
declaration: theorem
origin: cited
lean: Arxiv.«2612.29990».nontrivial_equivalence
statement: formalized
---

# Nontrivial cycle-Wilf equivalence

> Sergi Elizalde, Jeremy Quail and Puck Rombach,
> *Cycle-avoidance in permutations*.
>
> *References:*
> - [arXiv:2612.29990v1, Question 7.1](https://arxiv.org/pdf/2612.29990v1#page=32)

*Quoted from [FormalConjectures/Arxiv/2612.29990/CycleWilf.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.29990/CycleWilf.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Arxiv.«2612.29990».nontrivial_equivalence`

Open: stated without proof.

> Question 7.1. Are there cycle-Wilf equivalent patterns unrelated by inverse
> and reverse-complement symmetries? Reverse-complement is conjugation by the order reversal.
> Equal avoidance counts force equal pattern lengths by the first index where
> the avoidance count is smaller than the factorial.

```lean
theorem nontrivial_equivalence :
    ∃ k : ℕ, 0 < k ∧ ∃ σ τ : Equiv.Perm (Fin k),
      (∀ n : ℕ, {π : Equiv.Perm (Fin n) | ¬ CycleContains π σ}.ncard =
        {π : Equiv.Perm (Fin n) | ¬ CycleContains π τ}.ncard) ∧
      τ ≠ σ ∧ τ ≠ σ⁻¹ ∧ τ ≠ Fin.revPerm * σ * Fin.revPerm ∧
      τ ≠ Fin.revPerm * σ⁻¹ * Fin.revPerm
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2612.29990/CycleWilf.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.29990/CycleWilf.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.29990/CycleWilf.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.29990/CycleWilf.lean)
- [arXiv:2612.29990v1, Question 7.1](https://arxiv.org/pdf/2612.29990v1#page=32)
