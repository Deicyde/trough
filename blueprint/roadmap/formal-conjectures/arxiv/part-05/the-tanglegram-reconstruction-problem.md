---
declaration: theorem
origin: cited
lean: TanglegramReconstruction.reconstruction
statement: formalized
---

# The tanglegram reconstruction problem

> Stephan Wagner and László Székely (2017) asked whether every sufficiently large tanglegram
> can be reconstructed from the multiset of subtanglegrams formed by deleting a single
> matched leaf pair. This is known when at least one of the trees is a caterpillar, by
> Theorem 1.1 of Clifton et al. The general question remains open.
>
> *References:*
> - [Clifton, Czabarka, Liu, Loeb, Okur, Székely and Wicke, *Reconstruction of caterpillar
>   tanglegrams*](https://arxiv.org/abs/2501.13670), §§1, 2 and 8 (2025).
> - [Published version](https://doi.org/10.1016/j.dam.2025.09.022) (2026).

*Quoted from [FormalConjectures/Arxiv/2501.13670/TanglegramReconstruction.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2501.13670/TanglegramReconstruction.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `TanglegramReconstruction.reconstruction`

Open: stated without proof.

> Is every sufficiently large tanglegram determined up to isomorphism by its multideck
> of induced subtanglegrams formed by deleting one matched leaf pair?
> The threshold $N \geq 2$ ensures that every card has at least one leaf.

```lean
theorem reconstruction :
    ∃ N : ℕ, 2 ≤ N ∧ ∀ n ≥ N, ∀ T U : Tanglegram (Fin n),
      T.HasSameMultideck U → T.Isomorphic U
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [92 Biology and other natural sciences](../../by-subject/part-03/92-biology-and-other-natural-sciences/README.md). Declared in [FormalConjectures/Arxiv/2501.13670/TanglegramReconstruction.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2501.13670/TanglegramReconstruction.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2501.13670/TanglegramReconstruction.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2501.13670/TanglegramReconstruction.lean)
- [Clifton, Czabarka, Liu, Loeb, Okur, Székely and Wicke, *Reconstruction of caterpillar
  tanglegrams*](https://arxiv.org/abs/2501.13670)
