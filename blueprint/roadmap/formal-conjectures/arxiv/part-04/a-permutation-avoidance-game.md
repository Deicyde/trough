---
declaration: theorem
origin: cited
lean: Arxiv.«2603.16004».reverse_strategy_wins, Arxiv.«2603.16004».second_player_wins
statement: formalized
---

# A permutation avoidance game

> In the impartial game PAP with pattern length $k$, a position is a set $X$ of permutations of
> $\{1, \dots, n\}$. A move chooses a pattern $p$ of length $k$ contained in at least one permutation
> of $X$ and replaces $X$ by the permutations in $X$ that avoid $p$. The player who cannot move loses.
> The game starts from the set of all permutations of length $n$.
>
> The paper shows that the second player wins by replying with the reverse of the last pattern when
> $k = 3$ or $k = 4$ and $n \ge 10$, and conjectures that the second player wins for every $k \ge 3$
> once $n$ is large enough.
>
> *Reference:* [arxiv/2603.16004](https://arxiv.org/abs/2603.16004)
> **A Permutation Avoidance Game with Reverse Replies and Monotone Traps**
> by *Henning Ulfarsson*

*Quoted from [FormalConjectures/Arxiv/2603.16004/PermutationAvoidanceGame.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.16004/PermutationAvoidanceGame.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2603.16004».reverse_strategy_wins`

Open: stated without proof.

> **Conjecture 2.9.** For every pattern length $k \ge 3$ and all sufficiently large $n$, the
> reverse strategy wins for Player II in the game started from all permutations of length $n$:
> whatever pattern Player I chooses, Player II may answer with its reverse. This is stronger than the
> statement that the starting position is a $P$-position, since Player II is allowed any winning reply
> there. By Proposition 2.7, at $k = 4$ and $n = 5$ the starting position is a $P$-position but the
> reverse strategy fails.

```lean
theorem reverse_strategy_wins (k : ℕ) (hk : 3 ≤ k) :
    ∃ n₀, ∀ n ≥ n₀, ReverseStrategyWins n k Set.univ
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Arxiv/2603.16004/PermutationAvoidanceGame.lean, line 94](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.16004/PermutationAvoidanceGame.lean#L94).

## `Arxiv.«2603.16004».second_player_wins`

Open: stated without proof.

> For every pattern length $k \ge 3$, the second player wins the game started from all
> permutations of length $n$, for all sufficiently large $n$. The paper gives this as a consequence of
> Conjecture 2.9 (`reverse_strategy_wins`).

```lean
theorem second_player_wins (k : ℕ) (hk : 3 ≤ k) :
    ∃ n₀, ∀ n ≥ n₀, IsPPosition n k Set.univ
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Arxiv/2603.16004/PermutationAvoidanceGame.lean, line 102](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.16004/PermutationAvoidanceGame.lean#L102).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2603.16004/PermutationAvoidanceGame.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.16004/PermutationAvoidanceGame.lean)
- [arxiv/2603.16004](https://arxiv.org/abs/2603.16004)
