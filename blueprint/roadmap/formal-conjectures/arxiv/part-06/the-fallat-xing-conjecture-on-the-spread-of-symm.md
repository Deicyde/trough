---
declaration: theorem
origin: cited
lean: Arxiv.«2510.15919».fallat_xing, Arxiv.«2510.15919».fallat_xing.variants.order_two
statement: formalized
---

# The Fallat–Xing conjecture on the spread of symmetric matrices

> Shaun M. Fallat and YongJun Xing, [*On the spread of certain normal matrices*, Conjecture 2.7](
> https://doi.org/10.1080/03081087.2012.703189).
>
> N. J. Calkin, R. M. Corless, L. Gonzalez-Vega, J. R. Sendra and J. Sendra
> state the rank-two conjecture in §1 and prove it for $2 \le n \le 7$ on $[a,1]$ with $-1 < a < 1$
> in §8 of [*On the maximal spread of symmetric Bohemian matrices*](https://arxiv.org/abs/2510.15919).

*Quoted from [FormalConjectures/Arxiv/2510.15919/SymmetricSpread.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2510.15919/SymmetricSpread.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 3 API statements, counted here but not shown.

## `Arxiv.«2510.15919».fallat_xing`

Open: stated without proof.

> The Fallat–Xing conjecture for a nondegenerate real interval.

```lean
theorem fallat_xing (n : ℕ) (hn : 2 ≤ n) (a b : ℝ) (hab : a < b) :
    HasRankTwoMaximizer n a b
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Arxiv/2510.15919/SymmetricSpread.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2510.15919/SymmetricSpread.lean#L49).

## `Arxiv.«2510.15919».fallat_xing.variants.order_two`

Proved here.

> The Fallat–Xing conjecture holds for every nondegenerate interval in order two.

```lean
theorem fallat_xing.variants.order_two {a b : ℝ} (hab : a < b) :
    HasRankTwoMaximizer 2 a b
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Arxiv/2510.15919/SymmetricSpread.lean, line 117](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2510.15919/SymmetricSpread.lean#L117).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2510.15919/SymmetricSpread.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2510.15919/SymmetricSpread.lean)
