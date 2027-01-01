---
declaration: theorem
origin: cited
lean: Mathoverflow470376.exists_edgeTemplate
statement: formalized
---

# Single-stone edge templates in Hex on every row

> *References:*
> - [mathoverflow/470376](https://mathoverflow.net/questions/470376), question 3,
>   asked by user [*hzy*](https://mathoverflow.net/users/527311/hzy)
> - [HexWiki: Open problems about edge templates](https://www.hexwiki.net/index.php/Open_problems_about_edge_templates)
>
> A template guarantees that a stone is connected to the edge even when the opponent moves first
> inside the template's carrier. Single-stone edge templates are known up to the 7th row; no 8th row
> template was known when the question was asked.
>
> Conventions:
> * Cells are `(row, col) : ℤ × ℤ` in axial coordinates on the half-board `row ≥ 1`; row $1$
>   touches Black's edge. The neighbours of `(r, c)` are `(r, c ± 1)`, `(r ± 1, c)`,
>   `(r + 1, c - 1)` and `(r - 1, c + 1)`.
> * The black stone is at `(N, 0)`. It is connected to the edge when a chain of adjacent black
>   cells joins it to a cell of row $1$.
> * The carrier is a duplicate-free list of empty cells in rows `≥ 1`. White moves first, and the
>   players alternate, each claiming an empty carrier cell. A White move outside the carrier only
>   gives Black a free move, so this finite game is the template condition. Carriers are finite, so
>   a minimal one exists as soon as some carrier works.

*Quoted from [FormalConjectures/Mathoverflow/470376.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/470376.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `Mathoverflow470376.exists_edgeTemplate`

Open: stated without proof.

> For arbitrarily large $N$, does an $N$-th row edge template exist? That is: for every $N \ge 1$,
> is there a finite carrier in which a single black stone on row $N$ stays connected to the edge
> even when White moves first?

```lean
theorem exists_edgeTemplate : ∀ N : ℕ, 1 ≤ N → ∃ S : List Cell, IsEdgeTemplate N S
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Mathoverflow/470376.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/470376.lean#L101).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/470376.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/470376.lean)
- [mathoverflow/470376](https://mathoverflow.net/questions/470376)
