---
declaration: theorem
origin: cited
lean: SylverCoinage.isWinningOpening_sixteen, SylverCoinage.exists_three_smooth_winning_opening
statement: formalized
---

# Sylver coinage

> Sylver coinage is a two-player misère impartial game invented by John H. Conway [Gu76, BCG82].
> Players take turns naming positive integers that cannot be written as a sum of nonnegative
> integer multiples of previously named integers; the player forced to name $1$ loses.
>
> Because every strictly ascending chain of additive submonoids of $\mathbb{N}$ stabilizes, every
> play of Sylver coinage terminates in finitely many moves. By Hutchings's theorem [BCG82], every
> prime $p \ge 5$ is a winning opening move, whereas every composite number that is not $3$-smooth
> (not of the form $2^i 3^j$) is a losing opening move (the second player wins by replying with a
> prime factor $\ge 5$). The small $3$-smooth numbers $1, 2, 3, 4, 6, 8, 9, 12$ are all known to be
> losing openings, and by Dickson's lemma at most finitely many $3$-smooth numbers can be winning
> openings, yet it remains open whether any $3$-smooth number wins [BCG82, Si02].
>
> In 2017, Conway offered a \$1,000 prize for determining the outcome of the smallest open case,
> the opening move $16$ [Co17].
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Sylver_coinage)
> - [Gu76] Guy, R. K., *Twenty questions concerning Conway's Sylver Coinage*.
>   Amer. Math. Monthly 83 (8) (1976), 634–637.
> - [BCG82] Berlekamp, E. R., Conway, J. H., and Guy, R. K., *Winning Ways for Your Mathematical
>   Plays, Vol. II: Games in Particular*, Chapter 18: *The Emperor and His Money*.
>   Academic Press (1982), 575–606.
> - [Si02] Sicherman, G., *Theory and practice of Sylver coinage*. Integers 2 (2002), G2.
> - [Co17] Conway, J. H., *Five \$1,000 Problems (Update 2017)*. OEIS (2017).

*Quoted from [FormalConjectures/Wikipedia/SylverCoinage.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/SylverCoinage.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 4 test statements and 1 API statement, counted here but not shown.

## `SylverCoinage.isWinningOpening_sixteen`

Open: stated without proof.

> **Conway's \$1,000 Sylver coinage problem (2017).**
>
> Is $16$ a winning opening move in Sylver coinage? It is the smallest open case among the
> $3$-smooth numbers ($1, 2, 3, 4, 6, 8, 9, 12$ are all known to be losing openings) [Co17].

```lean
theorem isWinningOpening_sixteen : IsWinningOpening 16
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Wikipedia/SylverCoinage.lean, line 162](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/SylverCoinage.lean#L162).

## `SylverCoinage.exists_three_smooth_winning_opening`

Open: stated without proof.

> Does there exist any $3$-smooth number $2^i 3^j$ that is a winning opening move in Sylver coinage
> [BCG82, Si02]?

```lean
theorem exists_three_smooth_winning_opening :
    ∃ i j : ℕ, IsWinningOpening (2 ^ i * 3 ^ j)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Wikipedia/SylverCoinage.lean, line 170](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/SylverCoinage.lean#L170).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/SylverCoinage.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Wikipedia/SylverCoinage.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Sylver_coinage)
