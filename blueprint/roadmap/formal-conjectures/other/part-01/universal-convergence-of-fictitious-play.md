---
declaration: theorem
origin: cited
lean: FictitiousPlay.classification
statement: formalized
---

# Universal convergence of fictitious play

> [We-Solve, Econ-11](https://we-solve.github.io/problems/characterizing-universal-convergence-of-fictitious-play/)
> asks for a characterization in terms of the payoff arrays of a finite game. It specializes
> the fifth theoretical question in [Li et al.](https://arxiv.org/abs/2312.11063).

*Quoted from [FormalConjectures/Other/FictitiousPlay.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/FictitiousPlay.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `FictitiousPlay.classification`

Open: stated without proof.

> **We-Solve Econ-11.** Which payoff arrays make simultaneous fictitious play approach
> the Nash set from every initial profile under every legal choice of best responses?
> The answer should identify structural conditions on payoffs. Repeating the path
> quantifiers in the answer does not give such a characterization.

```lean
theorem classification :
    ∀ (n : ℕ+) (m : Fin n → ℕ+),
      {u : Payoff m | UniversallyConvergent u} = classification.answer n m
```

Category `research open`; AMS [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Other/FictitiousPlay.lean, line 102](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/FictitiousPlay.lean#L102).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/FictitiousPlay.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/FictitiousPlay.lean)
