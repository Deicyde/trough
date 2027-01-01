---
declaration: theorem
origin: cited
lean: Arxiv.«2604.23188».fici_saarela_abelian_squares
statement: formalized
---

# Abelian squares in binary words

> An abelian square is a word $xy$ where $y$ is a permutation of $x$. Fici and Saarela conjectured
> that every binary word of length $n$ contains at least $\lfloor n / 4\rfloor$ distinct abelian
> squares as factors.
>
> *Reference:* [arxiv/2604.23188](https://arxiv.org/abs/2604.23188)
> **Binary words containing few abelian squares**
> by *Szilárd Zsolt Fazekas, Adam Mammoliti, Robert Mercaş, Jamie Simpson*

*Quoted from [FormalConjectures/Arxiv/2604.23188/AbelianSquares.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2604.23188/AbelianSquares.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2604.23188».fici_saarela_abelian_squares`

Open: stated without proof.

> **Fici–Saarela conjecture**: a binary word of length $n$ contains at least
> $\lfloor n / 4\rfloor$ distinct abelian squares.

```lean
theorem fici_saarela_abelian_squares (w : List Bool) :
    ((w.length / 4 : ℕ) : ℕ∞) ≤ (abelianSquareFactors w).encard
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Arxiv/2604.23188/AbelianSquares.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2604.23188/AbelianSquares.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2604.23188/AbelianSquares.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2604.23188/AbelianSquares.lean)
- [arxiv/2604.23188](https://arxiv.org/abs/2604.23188)
