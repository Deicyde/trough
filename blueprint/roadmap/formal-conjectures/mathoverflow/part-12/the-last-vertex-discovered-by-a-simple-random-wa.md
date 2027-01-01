---
declaration: theorem
origin: cited
lean: Mathoverflow519774.other_collision
statement: formalized
---

# The last vertex discovered by a simple random walk

> *References:*
> - [Philip Weiss, MathOverflow 519774](https://mathoverflow.net/questions/519774)

*Quoted from [FormalConjectures/Mathoverflow/519774.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519774.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow519774.other_collision`

Open: stated without proof.

> Is there a nonisomorphic pair other than a cycle and a complete graph
> with equal finishing matrices after a simultaneous relabelling?

```lean
theorem other_collision :
    ∃ n : ℕ, 2 ≤ n ∧ ∃ G H : SimpleGraph (Fin n), G.Connected ∧ H.Connected ∧
      ¬ Nonempty (G ≃g H) ∧
      ¬ (Nonempty (G ≃g cycleGraph n) ∧ H = ⊤) ∧
      ¬ (Nonempty (H ≃g cycleGraph n) ∧ G = ⊤) ∧
      ∃ σ : Equiv.Perm (Fin n), ∀ x y, finishing G x y = finishing H (σ x) (σ y)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Mathoverflow/519774.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519774.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519774.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519774.lean)
- [Philip Weiss, MathOverflow 519774](https://mathoverflow.net/questions/519774)
