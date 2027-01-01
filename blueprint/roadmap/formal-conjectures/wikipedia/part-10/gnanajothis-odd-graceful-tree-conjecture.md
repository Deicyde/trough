---
declaration: theorem
origin: cited
lean: OddGracefulTree.gnanajothi_odd_graceful_tree
statement: formalized
---

# Gnanajothi's odd-graceful tree conjecture

> *References:*
> - R. B. Gnanajothi, *Topics in Graph Theory*, Ph.D. thesis, Madurai Kamaraj University, 1991.
> - J. A. Gallian, *A dynamic survey of graph labeling*, Electron. J. Combin., Dynamic Survey DS6
>   (29th edition, 2026), Section 3.6.
>
> A graph $G$ with $q$ edges is *odd-graceful* if there is an injection $f$ from its vertices to
> $\{0, 1, \dots, 2q - 1\}$ such that the induced edge labels $|f(u) - f(v)|$ are exactly the odd
> numbers $\{1, 3, 5, \dots, 2q - 1\}$.
>
> Gnanajothi (1991) conjectured that every tree is odd-graceful. The conjecture is known for many
> families of trees, for example caterpillars, lobsters, banana trees and trees of diameter at most
> five, but it remains open in general.

*Quoted from [FormalConjectures/Wikipedia/OddGracefulTree.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OddGracefulTree.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `OddGracefulTree.gnanajothi_odd_graceful_tree`

Open: stated without proof.

> **Gnanajothi's odd-graceful tree conjecture (1991).** Every tree is odd-graceful.

```lean
theorem gnanajothi_odd_graceful_tree {V : Type*} [Fintype V] (T : SimpleGraph V)
    [DecidableRel T.Adj] (hT : T.IsTree) : IsOddGraceful T
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/OddGracefulTree.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OddGracefulTree.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/OddGracefulTree.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OddGracefulTree.lean)
