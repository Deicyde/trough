---
declaration: theorem
origin: cited
lean: OeisA401735.color_le_diagonal_max
statement: formalized
---

# Greedy coloring of the square grid

> Visit the points $(x,y)$ of the nonnegative integer grid in order of increasing $x+y$.
> Assign each point the least nonnegative color that avoids completing an axis-parallel
> square with four corners of the same color. Read each antidiagonal in increasing $x$.
>
> *References:*
> - [A401735](https://oeis.org/A401735)

*Quoted from [FormalConjectures/OEIS/401735.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/401735.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements and 1 API statement, counted here but not shown.

## `OeisA401735.color_le_diagonal_max`

Open: stated without proof.

> "Conjecture: T(x,y) <= max{T(k,k): 0 <= k < x} for 0 <= y < x."

```lean
theorem color_le_diagonal_max (x y : ℕ) (h : y < x) :
    color x y ≤ (Finset.range x).sup (fun k => color k k)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/OEIS/401735.lean, line 95](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/401735.lean#L95).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/401735.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/401735.lean)
- [A401735](https://oeis.org/A401735)
