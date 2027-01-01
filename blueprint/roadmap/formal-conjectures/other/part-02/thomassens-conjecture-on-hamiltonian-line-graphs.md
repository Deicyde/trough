---
declaration: theorem
origin: cited
lean: ThomassenLineGraphConjecture.thomassen_line_graph_conjecture, ThomassenLineGraphConjecture.thomassen_line_graph_conjecture.variants.matthews_sumner, ThomassenLineGraphConjecture.thomassen_line_graph_conjecture.variants.seven_connected, ThomassenLineGraphConjecture.thomassen_line_graph_conjecture.variants.five_connected_minDegree_six
statement: formalized
---

# Thomassen's conjecture on Hamiltonian line graphs

> The line graph $L(G)$ of a graph $G$ has the edges of $G$ as vertices, two edges being adjacent
> when they share an endpoint. Thomassen conjectured that every $4$-connected line graph is
> Hamiltonian [Th86]. By Ryjáček's closure, it is equivalent to the Matthews–Sumner conjecture
> that every $4$-connected claw-free graph is Hamiltonian [MS84], [Ry97].
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/hamiltonian_cycles_in_line_graphs)
> * [Th86] Thomassen, C. (1986). "Reflections on graph theory." *J. Graph Theory* 10,
>   pp. 309--324.
> * [MS84] Matthews, M. M., Sumner, D. P. (1984). "Hamiltonian results in $K_{1,3}$-free graphs."
>   *J. Graph Theory* 8, pp. 139--146.
> * [Ry97] Ryjáček, Z. (1997). "On a closure concept in claw-free graphs." *J. Combin. Theory
>   Ser. B* 70, pp. 217--224.
> * [Zh91] Zhan, S. (1991). "On hamiltonian line graphs and connectivity." *Discrete Math.* 89,
>   pp. 89--95.
> * [KV12] Kaiser, T., Vrána, P. (2012). "Hamilton cycles in 5-connected line graphs." *European
>   J. Combin.* 33, pp. 924--947. [arXiv:1009.3754](https://arxiv.org/abs/1009.3754)
> * [KRV26] Kabela, A., Ryjáček, Z., Vrána, P. "Equivalent formulation of Thomassen's conjecture
>   using Tutte paths in claw-free graphs." *J. Graph Theory* (2026).
>   [arXiv:1907.08029](https://arxiv.org/abs/1907.08029)

*Quoted from [FormalConjectures/Other/ThomassenLineGraphConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ThomassenLineGraphConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 2 open and 2 solved.

## `ThomassenLineGraphConjecture.thomassen_line_graph_conjecture`

Open: stated without proof.

> **Thomassen's conjecture.** Every $4$-connected line graph is Hamiltonian [Th86]. Kabela,
> Ryjáček and Vrána give an equivalent formulation in terms of Tutte paths [KRV26].
>
> Here $G$ is a finite simple graph and `G.lineGraph` is its line graph $L(G)$, whose vertices are
> the edges of $G$.

```lean
theorem thomassen_line_graph_conjecture :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      IsKConnected G.lineGraph 4 → G.lineGraph.IsHamiltonian
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ThomassenLineGraphConjecture.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ThomassenLineGraphConjecture.lean#L59).

## `ThomassenLineGraphConjecture.thomassen_line_graph_conjecture.variants.matthews_sumner`

Open: stated without proof.

> **The Matthews–Sumner conjecture.** Every $4$-connected claw-free graph is Hamiltonian [MS84].
> A graph is claw-free when it has no induced $K_{1,3}$. This is equivalent to Thomassen's
> conjecture [Ry97].

```lean
theorem thomassen_line_graph_conjecture.variants.matthews_sumner :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      ¬ (completeBipartiteGraph (Fin 1) (Fin 3)).IsIndContained G →
      IsKConnected G 4 → G.IsHamiltonian
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ThomassenLineGraphConjecture.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ThomassenLineGraphConjecture.lean#L70).

## `ThomassenLineGraphConjecture.thomassen_line_graph_conjecture.variants.seven_connected`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000074](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000074).

> Every $7$-connected line graph is Hamiltonian [Zh91].

```lean
theorem thomassen_line_graph_conjecture.variants.seven_connected :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      IsKConnected G.lineGraph 7 → G.lineGraph.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ThomassenLineGraphConjecture.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ThomassenLineGraphConjecture.lean#L79).

## `ThomassenLineGraphConjecture.thomassen_line_graph_conjecture.variants.five_connected_minDegree_six`

Solved: stated here without proof.

> Every $5$-connected line graph of minimum degree at least $6$ is Hamiltonian [KV12].

```lean
theorem thomassen_line_graph_conjecture.variants.five_connected_minDegree_six :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      IsKConnected G.lineGraph 5 → 6 ≤ G.lineGraph.minDegree → G.lineGraph.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/ThomassenLineGraphConjecture.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ThomassenLineGraphConjecture.lean#L87).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/ThomassenLineGraphConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/ThomassenLineGraphConjecture.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/hamiltonian_cycles_in_line_graphs)
