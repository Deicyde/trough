---
declaration: theorem
origin: cited
lean: SuperEdgeMagicTree.super_edge_magic_tree
statement: formalized
---

# The super edge-magic tree conjecture

> *References:*
> - H. Enomoto, A. Lladó, T. Nakamigawa and G. Ringel, *Super edge-magic graphs*, SUT J. Math.
>   **34** (1998), 105--109.
> - J. A. Gallian, *A dynamic survey of graph labeling*, Electron. J. Combin., Dynamic Survey DS6
>   (29th edition, 2026), Section 5.2.
> - [Wikipedia: Edge-magic graph](https://en.wikipedia.org/wiki/Edge-magic_graph)
>
> Let $G$ be a graph with $p$ vertices and $q$ edges. An *edge-magic total labeling* of $G$ is a
> bijection $f$ from the vertices and edges of $G$ to $\lbrace 1, 2, \dots, p + q \rbrace$ such that
> $f(u) + f(v) + f(uv)$ is the same for every edge $uv$. The labeling is *super* if the vertices
> receive the labels $1, 2, \dots, p$.
>
> Enomoto, Lladó, Nakamigawa and Ringel (1998) conjectured that every tree has a super edge-magic
> total labeling. The conjecture has been verified for small trees and is known for many families
> of trees, but it remains open in general.

*Quoted from [FormalConjectures/Wikipedia/SuperEdgeMagicTree.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SuperEdgeMagicTree.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `SuperEdgeMagicTree.super_edge_magic_tree`

Open: stated without proof.

> **The super edge-magic tree conjecture (Enomoto–Lladó–Nakamigawa–Ringel, 1998).** Every tree
> has a super edge-magic total labeling.

```lean
theorem super_edge_magic_tree {V : Type*} [Fintype V] (T : SimpleGraph V)
    [DecidableRel T.Adj] (hT : T.IsTree) : HasSuperEdgeMagicTotalLabeling T
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/SuperEdgeMagicTree.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SuperEdgeMagicTree.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/SuperEdgeMagicTree.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/SuperEdgeMagicTree.lean)
- [Wikipedia: Edge-magic graph](https://en.wikipedia.org/wiki/Edge-magic_graph)
