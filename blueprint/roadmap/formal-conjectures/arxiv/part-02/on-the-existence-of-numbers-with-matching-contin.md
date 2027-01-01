---
declaration: theorem
origin: cited
lean: Arxiv.«2108.03664».trott_numbers_disjoint
statement: formalized
---

# On the existence of numbers with matching continued fraction and decimal expansions

> *Reference:* [arXiv:2108.03664](https://arxiv.org/abs/2108.03664)
> **On the existence of numbers with matching continued fraction and decimal expansions**
> by *Pieter Allaart, Stephen Jackson, Taylor Jones, David Lambert*

*Quoted from [FormalConjectures/Arxiv/2108.03664/TrottNumbers.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2108.03664/TrottNumbers.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2108.03664».trott_numbers_disjoint`

Open: stated without proof.

> **Conjecture** (Allaart, Jackson, Jones, Lambert). The sets of Trott numbers in different bases are
> disjoint: no number has matching continued fraction and base-$b$ expansions for two different
> bases $b \ne b'$. The authors prove this under several sufficient conditions on $b$ and $b'$.

```lean
theorem trott_numbers_disjoint (b b' : ℕ) (hb : 2 ≤ b) (hb' : 2 ≤ b') (hne : b ≠ b') :
    trottNumbers b ∩ trottNumbers b' = ∅
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2108.03664/TrottNumbers.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2108.03664/TrottNumbers.lean#L69).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2108.03664/TrottNumbers.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2108.03664/TrottNumbers.lean)
- [arXiv:2108.03664](https://arxiv.org/abs/2108.03664)
