---
declaration: theorem
origin: cited
lean: Arxiv.«2611.13660».bollobas_thomason
statement: formalized
---

# Judicious partitions of uniform hypergraphs

> For a hypergraph $H$ and a set $X$ of vertices, let $d_H(X)$ be the number of edges of $H$ that
> meet $X$. Bollobás and Thomason conjectured that every $r$-uniform hypergraph with $m$ edges has a
> partition of its vertex set into $r$ classes $V_1, \dots, V_r$ with $d_H(V_i) \ge r m / (2 r - 1)$
> for every $i$. The case $r = 2$ follows from the local optimality of a maximum cut, and Haslegrave
> proved the case $r = 3$. The paper below proves the weaker bound $(11 - \sqrt{13}) m / 18$ for every
> $r \ge 2$.
>
> *Reference:* [arxiv/2611.13660](https://arxiv.org/abs/2611.13660)
> **Judicious r-partitions of r-uniform hypergraphs**

*Quoted from [FormalConjectures/Arxiv/2611.13660/JudiciousPartitions.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.13660/JudiciousPartitions.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2611.13660».bollobas_thomason`

Open: stated without proof.

> The conjecture of Bollobás and Thomason: every $r$-uniform hypergraph with $m$ edges has a
> partition of its vertices into $r$ classes such that each class meets at least $r m / (2 r - 1)$
> edges. Here the partition is given by a map `f : V → Fin r`, and class $i$ meets the edge $e$ if
> $f(v) = i$ for some $v \in e$.

```lean
theorem bollobas_thomason {V : Type} [Fintype V] [DecidableEq V] (r : ℕ) (hr : 2 ≤ r)
    (E : Finset (Finset V)) (hE : ∀ e ∈ E, e.card = r) :
    ∃ f : V → Fin r, ∀ i : Fin r,
      (r : ℝ) / (2 * r - 1) * E.card ≤ (E.filter fun e => ∃ v ∈ e, f v = i).card
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2611.13660/JudiciousPartitions.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.13660/JudiciousPartitions.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2611.13660/JudiciousPartitions.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.13660/JudiciousPartitions.lean)
- [arxiv/2611.13660](https://arxiv.org/abs/2611.13660)
