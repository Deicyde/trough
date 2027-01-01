---
declaration: theorem
origin: cited
lean: CombinatorialGamesTicTacToeTheory.mathoverflow_471302_conjecture_1, CombinatorialGamesTicTacToeTheory.open_problem_4_1
statement: formalized
---

# Unrestricted five-in-a-row

> Beck's Open Problem 4.1 asks whether unrestricted five-in-a-row on the infinite board
> $\mathbb{Z}^2$ is a first player win.
>
> Black moves first on the empty board. The players alternate placing one stone on an
> unoccupied point, there are no forbidden moves, and the first player to hold five consecutive
> stones horizontally, vertically or diagonally wins.
>
> Beck's question is about the empty board and names the winner: it asks whether the *first*
> player wins. Conjecture 1 of [mathoverflow/471302] is broader in two ways. It starts from an
> arbitrary legal nonterminal opening rather than the empty board, and it asserts only that
> *one* of the two players has a winning strategy, so the winner need not be Black. It is a
> no-draw statement, and it remains open.
>
> *References:*
> - [Be08] József Beck, *Combinatorial Games: Tic-Tac-Toe Theory*, Encyclopedia of Mathematics
>   and its Applications 114, Cambridge University Press, 2008, Open Problem 4.1, p. 60.
> - [mathoverflow/471302](https://mathoverflow.net/questions/471302), Conjecture 1: from a
>   finite opening one of the players has a winning strategy.
> - [IGL] The `Gomoku.blackWins` result of
>   [xingmengqaq/infinite-gomoku-lean](https://github.com/xingmengqaq/infinite-gomoku-lean/blob/8f1d07bffca4e459ff1206c8a9101833c1453a67/lean/Gomoku.lean#L12-L18),
>   a Lean development of the same rules which reports a first player win on the empty board.

*Quoted from [FormalConjectures/Books/CombinatorialGamesTicTacToeTheory/OpenProblem4_1.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Books/CombinatorialGamesTicTacToeTheory/OpenProblem4_1.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 5 test statements, counted here but not shown.

## `CombinatorialGamesTicTacToeTheory.mathoverflow_471302_conjecture_1`

Open: stated without proof.

> **Conjecture 1 of [mathoverflow/471302]**: from a finite opening one of the players has a
> winning strategy. The winner need not be the player to move, and the opening need not be the
> empty board, so it covers more openings than Beck's Open Problem 4.1 below while leaving
> open which player wins. It rules out a draw from every legal nonterminal opening.

```lean
theorem mathoverflow_471302_conjecture_1 (P : Position) (hP : IsLegalOpening P) :
    MoverWins P ∨ MoverLoses P
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Books/CombinatorialGamesTicTacToeTheory/OpenProblem4_1.lean, line 131](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Books/CombinatorialGamesTicTacToeTheory/OpenProblem4_1.lean#L131).

## `CombinatorialGamesTicTacToeTheory.open_problem_4_1`

Open: stated without proof.

> **Beck's Open Problem 4.1** [Be08]: is unrestricted five-in-a-row a first player win?
> Black moves first on the empty board, so this asks for a win for the player to move from the
> empty position. [IGL] is a Lean development of the same rules that reports a first player
> win, but it is unrefereed and the 240 native Boolean certificate checks its README reports
> have not been replayed here, so the problem is recorded as open.

```lean
theorem open_problem_4_1 : MoverWins (∅, ∅)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Books/CombinatorialGamesTicTacToeTheory/OpenProblem4_1.lean, line 141](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Books/CombinatorialGamesTicTacToeTheory/OpenProblem4_1.lean#L141).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Books/CombinatorialGamesTicTacToeTheory/OpenProblem4_1.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Books/CombinatorialGamesTicTacToeTheory/OpenProblem4_1.lean)
- [mathoverflow/471302](https://mathoverflow.net/questions/471302)
