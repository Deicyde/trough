---
declaration: theorem
origin: cited
lean: Arxiv.«2209.08507».steady_words_from_lists
statement: formalized
---

# Extensions and reductions of square-free words

> *Reference:* [arXiv:2209.08507](https://arxiv.org/abs/2209.08507)
> **Extensions and reductions of square-free words**
> by *Michał Dębski, Jarosław Grytczuk, Bartłomiej Pawlik*

*Quoted from [FormalConjectures/Arxiv/2209.08507/SteadySquareFreeWords.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2209.08507/SteadySquareFreeWords.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2209.08507».steady_words_from_lists`

Open: stated without proof.

> **Conjecture 1.** For every sequence of alphabets $A_0, A_1, \dots$ of size $4$ and every $n$, there
> is a steady word $w_0 w_1 \cdots w_{n-1}$ with $w_i \in A_i$ for all $i < n$.
>
> The paper proves this when every alphabet has at least $7$ letters, and also that there are
> infinitely many steady words over one fixed alphabet of size $4$. Symbols are taken from
> $\mathbb{N}$ without loss of generality, since the alphabets are arbitrary finite sets.

```lean
theorem steady_words_from_lists (A : ℕ → Finset ℕ) (hA : ∀ i, (A i).card = 4) (n : ℕ) :
    ∃ w : List ℕ, w.length = n ∧ (∀ (i : ℕ) (h : i < w.length), w[i] ∈ A i) ∧ IsSteady w
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Arxiv/2209.08507/SteadySquareFreeWords.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2209.08507/SteadySquareFreeWords.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2209.08507/SteadySquareFreeWords.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2209.08507/SteadySquareFreeWords.lean)
- [arXiv:2209.08507](https://arxiv.org/abs/2209.08507)
