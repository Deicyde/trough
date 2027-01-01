---
declaration: theorem
origin: cited
lean: Chomp.rect_winning, Chomp.square_winning_move, Chomp.two_by_n_winning_move, Chomp.not_unique_winning_move_8_10, Chomp.three_row_unique_winning_move, Chomp.gale_3d_chomp
statement: formalized
---

# Chomp

> Chomp is an impartial combinatorial game introduced by David Gale in 1974 (independently of Fred
> Schuh's 1952 divisor game). Played on an $m \times n$ grid with a poisoned corner at $(0, 0)$, players
> alternate choosing a remaining square $(r, c)$ and removing all squares $(x, y)$ with $r \le x$ and
> $c \le y$; the player forced to take $(0, 0)$ loses.
>
> * **Existence of winning strategies.** By Gale's strategy-stealing argument, the first player wins on
>   every finite rectangle strictly larger than $1 \times 1$, though the proof is non-constructive.
>   Explicit winning opening moves are elementary for $n \times n$ and $2 \times n$ boards.
> * **Uniqueness of winning opening moves.** Gale observed that winning opening moves appear unique
>   on $3 \times n$ boards and asked whether uniqueness holds in general. Ken Thompson and M. Beeler
>   found the counterexample $8 \times 10$, and Erez Sheiner (2026) gave a preprint proof of the
>   three-row case for all $n \ge 1$.
> * **Infinite 3D Chomp.** Gale offered a 200 USD prize for determining whether Chomp played on the
>   infinite poset $\mathbb{N}^3$ under coordinatewise order is a first-player win.
>
> *References:*
>
> * [The game of Chomp](https://www.win.tue.nl/~aeb/games/chomp.html), A. E. Brouwer
> * [Wikipedia: Chomp](https://en.wikipedia.org/wiki/Chomp)
> * D. Gale, *A curious Nim-type game*, Amer. Math. Monthly 81 (1974), 876–879
> * D. Gale, *Mathematical Entertainments*, Math. Intelligencer 15(3) (1993), 59–60; 18(3) (1996), 26
> * E. R. Berlekamp, J. H. Conway, R. K. Guy, *Winning Ways*, Academic Press (1982), 598–601
> * [Unique Winning Opening Move in Three-Row Chomp](https://arxiv.org/abs/2605.23837), E. Sheiner (2026)

*Quoted from [FormalConjectures/Paper/Chomp.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/Chomp.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 2 open, 2 solved and 2 textbook results. It also has 4 test statements and 1 API statement, counted here but not shown.

## `Chomp.rect_winning`

Solved: stated here without proof.

> **Gale's Theorem**: in finite $m \times n$ Chomp with $(m, n) \ne (1, 1)$, the first player has
> a winning strategy.

```lean
theorem rect_winning (m n : ℕ) (hm : 1 ≤ m) (hn : 1 ≤ n) (hne : (m, n) ≠ (1, 1)) :
    Winning (rect m n)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/Chomp.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/Chomp.lean#L96).

## `Chomp.square_winning_move`

Textbook result, stated without proof.

> For any $n \times n$ Chomp board with $n \ge 2$, removing $(1, 1)$ (leaving an L-shaped board
> of two equal arms) is a winning opening move.

```lean
theorem square_winning_move (n : ℕ) (hn : 2 ≤ n) :
    ¬ Winning (chomp (rect n n) (1, 1))
```

Category `textbook`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/Chomp.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/Chomp.lean#L103).

## `Chomp.two_by_n_winning_move`

Textbook result, stated without proof.

> For any $2 \times n$ Chomp board with $n \ge 2$, removing $(1, n - 1)$ (leaving two rows of
> lengths $n$ and $n - 1$) is a winning opening move.

```lean
theorem two_by_n_winning_move (n : ℕ) (hn : 2 ≤ n) :
    ¬ Winning (chomp (rect 2 n) (1, n - 1))
```

Category `textbook`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/Chomp.lean, line 110](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/Chomp.lean#L110).

## `Chomp.not_unique_winning_move_8_10`

Solved: stated here without proof.

> Thompson and Beeler's counterexample to Gale's general uniqueness question: on the
> $8 \times 10$ Chomp board, the winning opening move is not unique.

```lean
theorem not_unique_winning_move_8_10 :
    ¬ ∃! sq : ℕ × ℕ, sq ∈ rect 8 10 ∧ sq ≠ (0, 0) ∧ ¬ Winning (chomp (rect 8 10) sq)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/Chomp.lean, line 117](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/Chomp.lean#L117).

## `Chomp.three_row_unique_winning_move`

Open: stated without proof.

> Every $3 \times n$ Chomp rectangle ($n \ge 1$) has a unique winning opening move (observed by
> Gale in 1974; a preprint proof is given in [Sheiner, 2026](https://arxiv.org/abs/2605.23837)).

```lean
theorem three_row_unique_winning_move (n : ℕ) (hn : 1 ≤ n) :
    ∃! sq : ℕ × ℕ, sq ∈ rect 3 n ∧ sq ≠ (0, 0) ∧ ¬ Winning (chomp (rect 3 n) sq)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/Chomp.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/Chomp.lean#L124).

## `Chomp.gale_3d_chomp`

Open: stated without proof.

> Is infinite 3D Chomp on $\mathbb{N}^3$ (with coordinatewise order and poison at $(0, 0, 0)$) a
> first-player win? David Gale offered a 200 USD prize for answering this question.

```lean
theorem gale_3d_chomp : Winning3D ∅
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Paper/Chomp.lean, line 171](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/Chomp.lean#L171).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/Chomp.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/Chomp.lean)
- [The game of Chomp](https://www.win.tue.nl/~aeb/games/chomp.html)
