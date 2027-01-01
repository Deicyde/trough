---
declaration: theorem
origin: cited
lean: Arxiv.«2609.30302».couples_are_forever_eventually_periodic
statement: formalized
---

# Couples-are-Forever

> Conway's game Couples-are-Forever starts with one heap of $n$ coins. A move selects a heap with more
> than two coins and breaks it into two nonempty heaps. The player who cannot move loses. It is open
> whether the sequence of nimbers (Grundy values) of this game is periodic. The first player loses
> for only 14 values of $n$ up to 50 million.
>
> *Reference:* [arxiv/2609.30302](https://arxiv.org/abs/2609.30302)
> **Hull Games of Induced Path Convexities in Graphs**
> by *Eurinardo Costa, Leon Almeida, Rudini Sampaio*

*Quoted from [FormalConjectures/Arxiv/2609.30302/CouplesAreForever.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2609.30302/CouplesAreForever.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2609.30302».couples_are_forever_eventually_periodic`

Open: stated without proof.

> The nimber sequence of Couples-are-Forever is eventually periodic.

```lean
theorem couples_are_forever_eventually_periodic :
    ∃ p, 0 < p ∧ ∃ N, ∀ n ≥ N, grundy (n + p) = grundy n
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Arxiv/2609.30302/CouplesAreForever.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2609.30302/CouplesAreForever.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2609.30302/CouplesAreForever.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2609.30302/CouplesAreForever.lean)
- [arxiv/2609.30302](https://arxiv.org/abs/2609.30302)
