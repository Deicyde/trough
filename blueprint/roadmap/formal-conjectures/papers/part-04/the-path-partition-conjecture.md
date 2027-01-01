---
declaration: theorem
origin: cited
lean: PathPartitionConjecture.path_partition_conjecture
statement: formalized
---

# The Path Partition Conjecture

> *References:*
> - J. M. Laborde, C. Payan and N. H. Xuong, *Independent sets and longest directed paths in
>   digraphs*, in *Graphs and other combinatorial topics* (Prague, 1982), Teubner-Texte Math. 59,
>   1983, 173–177.
> - M. Frick, *A survey of the path partition conjecture*, Discuss. Math. Graph Theory 33 (2013),
>   117–131.
> - J. Hodor and M. Milanič, *Longest paths in graphs can be split in half*,
>   [arXiv:2612.24047](https://arxiv.org/abs/2612.24047) (2026).
>
> The *path number* $\operatorname{pn}(G)$ of a finite graph $G$ (also called its *detour order*)
> is the largest number of vertices in a path of $G$. For positive integers $a$ and $b$, an
> $(a, b)$-partition of $G$ is a partition of $V(G)$ into two (possibly empty) sets $A$ and $B$
> such that $\operatorname{pn}(G[A]) \le a$ and $\operatorname{pn}(G[B]) \le b$.
>
> The Path Partition Conjecture, formulated by Lovász and Mihók in 1981 and first published by
> Laborde, Payan and Xuong, asserts that whenever $\operatorname{pn}(G) \le a + b$, the graph $G$
> has an $(a, b)$-partition. It is known when $\min(a, b) \le 9$, and for several graph classes
> (for instance weakly pancyclic graphs, claw-free graphs and $P_5$-free graphs). In December 2026
> Hodor and Milanič proved the balanced case: every graph with path number $q$ has an
> $(a, b)$-partition whenever $a \le b \le a + 2$ and $a + b \ge q$; in particular it has a vertex
> partition into two sets each inducing a subgraph of path number at most $\lceil q/2 \rceil$.
> The general conjecture remains open.

*Quoted from [FormalConjectures/Paper/PathPartitionConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PathPartitionConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements and 1 API statement, counted here but not shown.

## `PathPartitionConjecture.path_partition_conjecture`

Open: stated without proof.

> **The Path Partition Conjecture (Lovász–Mihók, 1981).** For every finite graph $G$ and all
> positive integers $a$ and $b$ with $\operatorname{pn}(G) \le a + b$, the graph $G$ has an
> $(a, b)$-partition.

```lean
theorem path_partition_conjecture [Fintype V] (G : SimpleGraph V) (a b : ℕ)
    (ha : 1 ≤ a) (hb : 1 ≤ b) (h : G.pathNumber ≤ a + b) : HasPathPartition G a b
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/PathPartitionConjecture.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PathPartitionConjecture.lean#L68).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/PathPartitionConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PathPartitionConjecture.lean)
- [arXiv:2612.24047](https://arxiv.org/abs/2612.24047)
