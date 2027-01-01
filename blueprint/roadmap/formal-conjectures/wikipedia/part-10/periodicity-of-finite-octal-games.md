---
declaration: theorem
origin: cited
lean: OctalGamePeriodicity.finite_octal_game_eventually_periodic
statement: formalized
---

# Periodicity of finite octal games

> An *octal game* $d_0.d_1 d_2 d_3 \dots$ is an impartial take-and-break heap game. A move selects
> one heap and removes $k \ge 0$ tokens from it, and the octal digit $d_k$ says what may be left
> behind: the bit $1$ of $d_k$ allows leaving no heap (only when the whole heap is removed), the bit
> $2$ allows leaving one smaller heap, and the bit $4$ allows splitting the remainder into two
> nonempty heaps. For $k = 0$, only bit $4$ (splitting a heap of size at least $2$ into two strictly
> smaller nonempty heaps without removing tokens) is legal, so $d_0 \in \{0, 4\}$. The game is
> *finite* when only finitely many digits $d_k$ are nonzero.
>
> *References:*
> - R. K. Guy, *Unsolved problems in combinatorial games*, in *Games of No Chance*,
>   MSRI Publ. **29** (1996), 475–491 (Problem 2, p. 475).
>   [PDF](https://library.slmath.org/books/Book29/files/unsolved.pdf)
> - [Wikipedia: Octal game](https://en.wikipedia.org/wiki/Octal_game)
> - [MathWorld: Octal Game](https://mathworld.wolfram.com/OctalGame.html)
>
> Richard Guy asked whether the Sprague–Grundy sequence of every finite octal game is eventually
> periodic. This is known for many individual games, such as Kayles $0.77$ and Dawson's Chess
> $0.137$, but remains open in general. (The MathWorld entry notes proposed counterexamples awaiting
> independent review; the problem is retained as open pending verification.)

*Quoted from [FormalConjectures/Wikipedia/OctalGamePeriodicity.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OctalGamePeriodicity.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `OctalGamePeriodicity.finite_octal_game_eventually_periodic`

Open: stated without proof.

> **Guy's periodicity problem for finite octal games.** The Sprague–Grundy sequence of every finite
> octal game $d_0.d_1 d_2 \dots$ (with $d_0 \in \{0, 4\}$ and octal digits $d_k \le 7$) is eventually
> periodic.

```lean
theorem finite_octal_game_eventually_periodic :
    ∀ (d0 : ℕ) (code : List ℕ), (d0 = 0 ∨ d0 = 4) → (∀ d ∈ code, d ≤ 7) →
      EventuallyPeriodic (grundy d0 code)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Wikipedia/OctalGamePeriodicity.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OctalGamePeriodicity.lean#L93).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/OctalGamePeriodicity.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OctalGamePeriodicity.lean)
- [PDF](https://library.slmath.org/books/Book29/files/unsolved.pdf)
